# filepath: src/tests/test_verification_verify.py

"""Proof Uploading R3 — the operator's manual extraction write-service.

An operator's typed attributes become VerificationData + flipped UserVerifications;
matching can then read them (the loop closes — this is what makes matching real);
the write is operator-gated; reject marks proofs rejected.
"""

import pytest
from fastapi import HTTPException

from config import settings
from db.models import User
from db.models.verification import ProofType, UserProof, VerificationData
from db.seed import seed
from services import matching
from services import verification as verification_service


@pytest.fixture()
def seeded(db_session):
    """Seed the proof + verification types (R3 looks them up by name)."""
    seed(db_session)
    db_session.flush()


def _user(db_session, email):
    u = User(email=email)
    db_session.add(u)
    db_session.flush()
    return u


def _uploaded_proof(db_session, user) -> UserProof:
    pt = db_session.query(ProofType).filter_by(proof_name="government_id_photo").one()
    proof = UserProof(
        user_id=user.id,
        proof_type_id=pt.id,
        status="uploaded",
        file_hash="deadbeef",
        locator="loc1",
        storage_backend="encrypted_user_proof",
    )
    db_session.add(proof)
    db_session.flush()
    return proof


def test_verify_writes_attributes_flips_verifications_and_matching_reads_it(
    db_session, seeded, monkeypatch
):
    operator = _user(db_session, "op@x.com")
    subject = _user(db_session, "sub@x.com")
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [operator.id])

    granted = verification_service.verify_user(
        db_session,
        operator,
        subject,
        attributes={
            "birth_date": "1999-05-01",
            "gender": "Female",  # mixed case → stored lowercased
            "location_country": "Germany",
            "full_name": "Jane Doe",  # identity fact → under basic_identity
        },
        identity_confirmed=True,
    )
    assert set(granted) == {
        "age_verification",
        "gender_verification",
        "location_verification",
        "basic_identity",
    }

    gender = (
        db_session.query(VerificationData)
        .filter_by(user_id=subject.id, field_name="gender", is_current=True)
        .one()
    )
    assert gender.field_value == "female"  # normalized like the dev template

    # the loop closes: matching now reads what R3 wrote
    ok, unmet = matching.user_matches(
        db_session, {"basic_filters": {"gender": "female"}}, subject.id
    )
    assert ok is True and unmet == []
    no_match, _ = matching.user_matches(
        db_session, {"basic_filters": {"gender": "male"}}, subject.id
    )
    assert no_match is False


def test_verify_supersedes_prior_value(db_session, seeded, monkeypatch):
    operator = _user(db_session, "op2@x.com")
    subject = _user(db_session, "sub2@x.com")
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [operator.id])

    verification_service.verify_user(db_session, operator, subject, attributes={"gender": "male"})
    verification_service.verify_user(db_session, operator, subject, attributes={"gender": "female"})

    current = (
        db_session.query(VerificationData)
        .filter_by(user_id=subject.id, field_name="gender", is_current=True)
        .all()
    )
    assert len(current) == 1
    assert current[0].field_value == "female"


def test_verify_requires_operator(db_session, seeded, monkeypatch):
    notop = _user(db_session, "notop@x.com")
    subject = _user(db_session, "sub3@x.com")
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [])  # nobody is an operator

    with pytest.raises(HTTPException) as exc:
        verification_service.verify_user(
            db_session, notop, subject, attributes={"gender": "female"}
        )
    assert exc.value.status_code == 403


def test_verify_consumes_uploaded_proofs(db_session, seeded, monkeypatch):
    operator = _user(db_session, "op4@x.com")
    subject = _user(db_session, "sub4@x.com")
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [operator.id])
    proof = _uploaded_proof(db_session, subject)

    verification_service.verify_user(
        db_session, operator, subject, attributes={"gender": "female"}, identity_confirmed=True
    )
    updated = db_session.get(UserProof, proof.id)
    assert updated.status == "verified"
    assert updated.processed_at is not None


def test_reject_marks_proofs_rejected(db_session, seeded, monkeypatch):
    operator = _user(db_session, "op5@x.com")
    subject = _user(db_session, "sub5@x.com")
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [operator.id])
    proof = _uploaded_proof(db_session, subject)

    count = verification_service.reject_proofs(db_session, operator, subject, reason="blurry ID")
    assert count == 1
    updated = db_session.get(UserProof, proof.id)
    assert updated.status == "rejected"
    assert updated.rejection_reason == "blurry ID"


def test_flag_parks_proofs_then_unflag_returns_them(db_session, seeded, monkeypatch):
    operator = _user(db_session, "op6@x.com")
    subject = _user(db_session, "sub6@x.com")
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [operator.id])
    proof = _uploaded_proof(db_session, subject)

    n = verification_service.flag_proofs(
        db_session, operator, subject, reason="needs a second look"
    )
    assert n == 1
    flagged = db_session.get(UserProof, proof.id)
    assert flagged.status == "flagged"
    assert flagged.rejection_reason == "needs a second look"  # the disposition note

    # flag is NON-TERMINAL — unflag returns the proof to the active queue, clean.
    m = verification_service.unflag_proofs(db_session, operator, subject)
    assert m == 1
    back = db_session.get(UserProof, proof.id)
    assert back.status == "uploaded"
    assert back.rejection_reason is None
    assert back.processed_at is None


def test_flag_is_non_terminal_verify_does_not_consume_flagged(db_session, seeded, monkeypatch):
    # Carefulness: a flagged proof is HELD, not silently consumed by save/reject
    # (verify_user / reject_proofs only touch 'uploaded'). It resolves only after unflag.
    operator = _user(db_session, "op7@x.com")
    subject = _user(db_session, "sub7@x.com")
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [operator.id])
    proof = _uploaded_proof(db_session, subject)
    verification_service.flag_proofs(db_session, operator, subject, reason="hold")

    verification_service.verify_user(
        db_session, operator, subject, attributes={"gender": "female"}, identity_confirmed=True
    )
    still = db_session.get(UserProof, proof.id)
    assert still.status == "flagged"  # untouched by verify while held


def test_flag_requires_operator(db_session, seeded, monkeypatch):
    notop = _user(db_session, "notop2@x.com")
    subject = _user(db_session, "sub8@x.com")
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [])
    with pytest.raises(HTTPException) as exc:
        verification_service.flag_proofs(db_session, notop, subject, reason="x")
    assert exc.value.status_code == 403


def test_operator_flag_unflag_endpoints_e2e(client, register, db_session, monkeypatch):
    # All db_session setup is committed BEFORE any API call (SQLite single-writer:
    # interleaving db_session writes with the API connection deadlocks). After commit
    # we touch only the API — ids included (op via /users/me, sub captured pre-commit).
    seed(db_session)
    subject = _user(db_session, "flagsub@x.com")
    pt = db_session.query(ProofType).filter_by(proof_name="government_id_photo").one()
    db_session.add(UserProof(
        user_id=subject.id, proof_type_id=pt.id, status="uploaded",
        file_hash="x", locator="loc-e2e", storage_backend="encrypted_user_proof",
    ))
    sub_id = subject.id
    db_session.commit()

    op_h, _ = register("flagop@x.com")
    op_id = client.get("/users/me", headers=op_h).json()["id"]
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op_id])

    r = client.post(f"/verification/{sub_id}/flag", json={"reason": "blurry, escalate"}, headers=op_h)
    assert r.status_code == 200, r.text
    assert "Flagged 1" in r.json()["msg"]

    u = client.post(f"/verification/{sub_id}/unflag", headers=op_h)
    assert u.status_code == 200, u.text
    assert "Returned 1" in u.json()["msg"]


def test_operator_verify_endpoint_e2e(client, register, db_session, monkeypatch):
    """The operator endpoint over HTTP: gate (403), unknown subject (404), and a
    successful verify. The API uses a separate connection, so the seed is committed."""
    seed(db_session)
    db_session.commit()

    op_h, _ = register("operator@x.com")
    op_id = client.get("/users/me", headers=op_h).json()["id"]
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op_id])
    sub_h, _ = register("subject@x.com")
    sub_id = client.get("/users/me", headers=sub_h).json()["id"]

    # a non-operator is refused
    refused = client.post(
        f"/verification/{sub_id}/verify",
        json={"attributes": {"gender": "female"}},
        headers=sub_h,
    )
    assert refused.status_code == 403

    # an unknown subject is a 404
    missing = client.post(
        "/verification/999999/verify",
        json={"attributes": {"gender": "female"}},
        headers=op_h,
    )
    assert missing.status_code == 404

    # the operator verifies the subject
    ok = client.post(
        f"/verification/{sub_id}/verify",
        json={"attributes": {"gender": "female"}, "identity_confirmed": True},
        headers=op_h,
    )
    assert ok.status_code == 200, ok.text
    assert "gender_verification" in ok.json()["msg"]
