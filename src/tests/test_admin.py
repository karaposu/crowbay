# filepath: src/tests/test_admin.py

"""The Operator's Seat — read-only admin dashboard (State-of-the-World + Worklist)."""

from decimal import Decimal

import pytest
from fastapi import HTTPException

from config import settings
from db.base import utcnow
from db.models import JumpStatus, User
from db.models.proof import POSTGRES_BYTEA, Proof
from db.models.verification import (
    ProofType,
    UserProof,
    UserProofBlob,
    UserVerification,
    VerificationData,
    VerificationProofRequirement,
    VerificationType,
)
from schemas.task import TaskCreate
from services import admin, blobstore, ledger, verdict
from services import tasks as task_service

# --- helpers -----------------------------------------------------------------

def _user(db, email):
    u = User(email=email, password_hash="x")
    db.add(u)
    db.flush()
    return u


def _taskcreate(you_earn=10.0, num_jumpers=1, total_budget=None):
    if total_budget is None:
        total_budget = you_earn * num_jumpers
    return TaskCreate(
        desc="record the thing", total_budget=total_budget,
        you_earn=you_earn, num_jumpers=num_jumpers,
    )


def _submitted_jump(db, owner, jumper, *, you_earn=10.0, num_jumpers=1):
    task = task_service.launch_task(
        db, owner, _taskcreate(you_earn=you_earn, num_jumpers=num_jumpers)
    )
    jump = task_service.jump_on_task(db, task, jumper)
    jump.status = JumpStatus.SUBMITTED.value
    jump.submitted_at = utcnow()
    db.flush()
    return task, jump


@pytest.fixture()
def points(monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "points")
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0")


@pytest.fixture()
def operator(db_session, monkeypatch):
    op = _user(db_session, "op@example.com")
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op.id])
    return op


# --- State-of-the-World: money positions -------------------------------------

def test_overview_money_positions_satisfy_the_double_entry_identity(db_session, points, operator):
    owner = _user(db_session, "own@example.com")
    jumper = _user(db_session, "jmp@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))  # deposit 100
    # 3-jumper task → hold 30; one jump completes → payout 10 (commission 0).
    task = task_service.launch_task(db_session, owner, _taskcreate(you_earn=10.0, num_jumpers=3))
    jump = task_service.jump_on_task(db_session, task, jumper)
    jump.status = JumpStatus.SUBMITTED.value
    jump.submitted_at = utcnow()
    db_session.flush()
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")

    ov = admin.system_overview(db_session)
    pos = next(w for w in ov.wallets if w.coin == ledger.POINTS)
    assert pos.deposited == Decimal(100)
    assert pos.withdrawn == Decimal(0)
    assert pos.escrow_held == Decimal(20)  # held 30 − drawn 10
    assert pos.platform_reserve == Decimal(0)
    assert pos.user_balances == Decimal(80)  # owner 70 + jumper 10
    # the double-entry identity: balances + escrow + revenue == deposited − withdrawn.
    assert pos.user_balances + pos.escrow_held + pos.platform_reserve == Decimal(100)
    # solvency (commission 0): assets == liabilities → reserve 0, solvent.
    assert pos.solvency.assets == Decimal(100)  # deposited − withdrawn
    assert pos.solvency.liabilities == Decimal(100)  # balances 80 + escrow 20
    assert pos.solvency.reserve == Decimal(0)
    assert pos.solvency.solvent is True


def test_overview_solvency_reserve_is_the_commission_buffer(
    db_session, points, operator, monkeypatch
):
    """With commission, the reserve = accumulated commission and liabilities
    EXCLUDE it — the platform's cut is its buffer, not money owed to users."""
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0.1")  # 10% off-the-top
    owner = _user(db_session, "owns@example.com")
    jumper = _user(db_session, "jmps@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, you_earn=10.0, num_jumpers=1)
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")  # payout 10, commission 1

    pos = next(w for w in admin.system_overview(db_session).wallets if w.coin == ledger.POINTS)
    assert pos.platform_reserve == Decimal(1)
    assert pos.user_balances == Decimal(99)  # owner 90 + jumper 9 (10 − 1 commission)
    assert pos.escrow_held == Decimal(0)  # the whole 10 hold was drawn by the payout
    assert pos.solvency.assets == Decimal(100)
    assert pos.solvency.liabilities == Decimal(99)  # owed to users — NOT the commission
    assert pos.solvency.reserve == pos.platform_reserve == Decimal(1)
    assert pos.solvency.solvent is True


def test_overview_busyness_counts(db_session, points, operator):
    owner = _user(db_session, "own2@example.com")
    j1 = _user(db_session, "j1@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    # one task with a SUBMITTED jump awaiting a verdict.
    _submitted_jump(db_session, owner, j1, num_jumpers=1)

    ov = admin.system_overview(db_session)
    assert ov.busyness.pending_verdicts == 1
    assert ov.busyness.full_tasks == 1  # 1-jumper task with its slot taken → FULL
    assert ov.busyness.pending_extractions == 0


# --- State-of-the-World: users -----------------------------------------------

def test_list_users_aggregates(db_session, points, operator):
    owner = _user(db_session, "own3@example.com")
    jumper = _user(db_session, "jmp3@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, you_earn=10.0, num_jumpers=1)
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")

    rows, total = admin.list_users(db_session)
    by_id = {r.id: r for r in rows}
    # jumper: earned 10, balance 10, 1 task done, 0 launched.
    assert by_id[jumper.id].earned == Decimal(10)
    assert by_id[jumper.id].balance == Decimal(10)
    assert by_id[jumper.id].tasks_done == 1
    assert by_id[jumper.id].tasks_launched == 0
    # owner: earned 0, balance 90 (100 − 10 paid out of the hold), 0 done, 1 launched.
    assert by_id[owner.id].earned == Decimal(0)
    assert by_id[owner.id].balance == Decimal(90)
    assert by_id[owner.id].tasks_launched == 1
    assert by_id[owner.id].role is None  # a member — the role display rides the rows
    assert total >= 3  # owner + jumper + operator


# --- Worklist ----------------------------------------------------------------

def test_verdict_worklist_lists_submitted_jumps(db_session, points, operator):
    owner = _user(db_session, "own4@example.com")
    jumper = _user(db_session, "jmp4@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, num_jumpers=1)

    rows, total = admin.verdict_worklist(db_session)
    assert total == 1
    assert rows[0].jump_id == jump.id
    assert rows[0].task_id == task.id
    assert rows[0].task_desc == task.desc
    # after a verdict, it leaves the queue.
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")
    _, total_after = admin.verdict_worklist(db_session)
    assert total_after == 0


def test_extraction_worklist_groups_uploaded_proofs_by_user(db_session, points, operator):
    user = _user(db_session, "kyc@example.com")
    pt = ProofType(
        proof_name="government_id_photo", proof_category="document",
        description="x", file_requirements={}, extraction_capabilities={},
    )
    db_session.add(pt)
    db_session.flush()
    for _ in range(2):  # two uploaded proofs for one user
        db_session.add(UserProof(
            user_id=user.id, proof_type_id=pt.id, status="uploaded",
            file_hash="deadbeef", uploaded_at=utcnow(),
        ))
    db_session.flush()

    rows, total = admin.extraction_worklist(db_session)
    assert total == 1  # one USER (not two proofs)
    assert rows[0].user_id == user.id
    assert rows[0].pending_proofs == 2
    assert rows[0].email == "kyc@example.com"


# --- Worklist: the evidence to act on (recording + extraction detail) --------

def _proof_for(db, jump, task, *, data=b"REC", mime="video/mp4"):
    locator = blobstore.write(db, data, backend=POSTGRES_BYTEA)
    proof = Proof(
        jump_id=jump.id, task_id=task.id, storage_backend=POSTGRES_BYTEA,
        locator=locator, content_hash="x", byte_size=len(data), mime_type=mime,
        captured_at=utcnow(),
    )
    db.add(proof)
    db.flush()
    return proof


def test_verdict_worklist_surfaces_the_recording(db_session, points, operator):
    owner = _user(db_session, "ow5@example.com")
    jumper = _user(db_session, "jp5@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, num_jumpers=1)
    _proof_for(db_session, jump, task, data=b"RECORDING", mime="video/mp4")

    rows, _ = admin.verdict_worklist(db_session)
    row = next(r for r in rows if r.jump_id == jump.id)
    assert row.proof_id is not None
    assert row.proof_mime_type == "video/mp4"
    assert row.proof_byte_size == len(b"RECORDING")


def test_verdict_worklist_proof_is_none_without_a_recording(db_session, points, operator):
    owner = _user(db_session, "ow6@example.com")
    jumper = _user(db_session, "jp6@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    _, jump = _submitted_jump(db_session, owner, jumper, num_jumpers=1)  # no proof row

    rows, _ = admin.verdict_worklist(db_session)
    row = next(r for r in rows if r.jump_id == jump.id)
    assert row.proof_id is None
    assert row.proof_byte_size is None


def test_verdict_recording_streams_bytes_to_operator(client, register, db_session, monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "points")
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0")
    op_h, _ = register("recop@example.com")
    op = db_session.query(User).filter_by(email="recop@example.com").one()
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op.id])
    owner = _user(db_session, "recown@example.com")
    jumper = _user(db_session, "recjmp@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, num_jumpers=1)
    _proof_for(db_session, jump, task, data=b"VIDEOBYTES", mime="video/mp4")
    db_session.commit()

    url = f"/admin/worklist/verdicts/{jump.id}/recording"
    nonop_h, _ = register("recnonop@example.com")
    assert client.get(url, headers=nonop_h).status_code == 403  # not an operator
    r = client.get(url, headers=op_h)
    assert r.status_code == 200, r.text
    assert r.content == b"VIDEOBYTES"
    assert r.headers["content-type"].startswith("video/mp4")
    missing = client.get("/admin/worklist/verdicts/999999/recording", headers=op_h)
    assert missing.status_code == 404  # a jump with no recording


def test_extraction_detail_lists_uploaded_proofs(db_session, points, operator):
    user = _user(db_session, "kyc2@example.com")
    pt = ProofType(
        proof_name="passport", proof_category="document",
        description="x", file_requirements={}, extraction_capabilities={},
    )
    db_session.add(pt)
    db_session.flush()
    db_session.add(UserProof(
        user_id=user.id, proof_type_id=pt.id, status="uploaded",
        file_hash="abc", uploaded_at=utcnow(),
    ))
    db_session.add(UserProof(  # already verified → not pending, must be excluded
        user_id=user.id, proof_type_id=pt.id, status="verified",
        file_hash="def", uploaded_at=utcnow(),
    ))
    db_session.flush()

    proofs = admin.extraction_proofs(db_session, user.id)
    assert len(proofs) == 1  # only the uploaded one
    assert proofs[0].proof_type == "passport"
    assert proofs[0].status == "uploaded"
    assert proofs[0].file_hash == "abc"


# --- Read-views: Tasks (list + detail) ---------------------------------------

def test_list_tasks_lists_newest_first_with_jumps_count(db_session, points, operator):
    owner = _user(db_session, "tlown@example.com")
    jumper = _user(db_session, "tljmp@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = task_service.launch_task(db_session, owner, _taskcreate(num_jumpers=2))
    task_service.jump_on_task(db_session, task, jumper)  # one of two slots filled

    rows, total = admin.list_tasks(db_session)
    assert total == 1
    row = rows[0]
    assert row.id == task.id
    assert row.owner_id == owner.id
    assert row.owner_email == "tlown@example.com"
    assert row.num_jumpers == 2
    assert row.jumps_count == 1  # one jump taken so far


def test_task_detail_includes_jumps_and_settlements(db_session, points, operator):
    owner = _user(db_session, "tdown@example.com")
    jumper = _user(db_session, "tdjmp@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, num_jumpers=1)
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")  # auto_release → settles

    detail = admin.task_detail(db_session, task.id)
    assert detail.id == task.id
    assert detail.owner_id == owner.id
    assert len(detail.jumps) == 1
    assert detail.jumps[0].jump_id == jump.id
    assert detail.jumps[0].status == JumpStatus.VERIFIED.value
    # the verified jump settled (auto_release default) → one payout settlement row.
    assert len(detail.settlements) == 1
    assert detail.settlements[0].jump_id == jump.id
    assert detail.settlements[0].outcome == "payout"


def test_task_detail_404_for_missing_task(db_session, points, operator):
    with pytest.raises(HTTPException) as ei:
        admin.task_detail(db_session, 999999)
    assert ei.value.status_code == 404


# --- Read-views: user-detail -------------------------------------------------

def test_user_detail_mirrors_list_aggregates_with_children(db_session, points, operator):
    owner = _user(db_session, "udown@example.com")
    jumper = _user(db_session, "udjmp@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, you_earn=10.0, num_jumpers=1)
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")

    # the jumper detail mirrors list_users' per-user aggregates, with children.
    d = admin.user_detail(db_session, jumper.id)
    assert d.id == jumper.id
    assert d.role is None  # a member, not staff
    assert d.earned == Decimal(10)
    assert d.balance == Decimal(10)
    assert d.tasks_done == 1
    assert d.tasks_launched == 0
    assert len(d.jumps) == 1 and d.jumps[0].jump_id == jump.id
    assert d.jumps[0].task_desc == task.desc
    assert any(p.payment_type == "payout" for p in d.payments)  # the payout landed

    # the owner detail: launched 1, the deposit + escrow rows present.
    od = admin.user_detail(db_session, owner.id)
    assert od.tasks_launched == 1
    assert od.balance == Decimal(90)
    assert od.payments  # has ledger rows


def test_user_detail_404_for_missing_user(db_session, points, operator):
    with pytest.raises(HTTPException) as ei:
        admin.user_detail(db_session, 999999)
    assert ei.value.status_code == 404


def test_user_detail_excludes_the_system_account(db_session, points, operator):
    sys_u = User(email="sys@example.com", password_hash="x", is_system=True)
    db_session.add(sys_u)
    db_session.flush()
    with pytest.raises(HTTPException) as ei:
        admin.user_detail(db_session, sys_u.id)
    assert ei.value.status_code == 404  # the platform account is not a member


def test_user_detail_surfaces_staff_role(db_session, points, operator):
    staff = _user(db_session, "staff@example.com")
    staff.role = "operator"
    db_session.flush()
    assert admin.user_detail(db_session, staff.id).role == "operator"


def test_user_detail_verifications_are_metadata_only(db_session, points, operator):
    u = _user(db_session, "vfy@example.com")
    vt = VerificationType(verification_name="age_verification", tier=1, description="x")
    db_session.add(vt)
    db_session.flush()
    uv = UserVerification(
        user_id=u.id, verification_type_id=vt.id, status="verified", completed_at=utcnow()
    )
    db_session.add(uv)
    db_session.flush()
    db_session.add(VerificationData(
        user_id=u.id, field_name="birth_date", field_value="1990-01-01",
        verification_source_id=uv.id, is_current=True,
    ))
    db_session.flush()

    d = admin.user_detail(db_session, u.id)
    assert len(d.verifications) == 1
    assert d.verifications[0].verification_name == "age_verification"
    assert d.verifications[0].status == "verified"
    assert len(d.attributes) == 1
    assert d.attributes[0].field_name == "birth_date"
    assert d.attributes[0].field_value == "1990-01-01"
    # the schema carries NO proof-bytes field — metadata only (data-minimization).
    assert not hasattr(d, "proof_bytes") and not hasattr(d, "data")


def test_read_view_apis_require_operator(client, register, db_session, monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "points")
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0")
    op_h, _ = register("rvop@example.com")
    nonop_h, _ = register("rvnonop@example.com")
    op = db_session.query(User).filter_by(email="rvop@example.com").one()
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op.id])
    owner = _user(db_session, "rvown@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = task_service.launch_task(db_session, owner, _taskcreate())
    db_session.commit()

    # tasks list: gated, then populated.
    assert client.get("/admin/tasks", headers=nonop_h).status_code == 403
    r = client.get("/admin/tasks", headers=op_h)
    assert r.status_code == 200, r.text
    assert r.json()["total"] >= 1

    # task detail: gated, then the task.
    assert client.get(f"/admin/tasks/{task.id}", headers=nonop_h).status_code == 403
    rd = client.get(f"/admin/tasks/{task.id}", headers=op_h)
    assert rd.status_code == 200, rd.text
    assert rd.json()["id"] == task.id

    # user detail: gated, then the user.
    assert client.get(f"/admin/users/{owner.id}", headers=nonop_h).status_code == 403
    ru = client.get(f"/admin/users/{owner.id}", headers=op_h)
    assert ru.status_code == 200, ru.text
    assert ru.json()["id"] == owner.id

    # 404s for missing ids.
    assert client.get("/admin/tasks/999999", headers=op_h).status_code == 404
    assert client.get("/admin/users/999999", headers=op_h).status_code == 404


# --- Operator verification / extraction (R3 byte-serving + R4 projection) -----

def _proof_type(db, name="government_id_photo", category="document"):
    pt = ProofType(
        proof_name=name, proof_category=category,
        description="x", file_requirements={}, extraction_capabilities={},
    )
    db.add(pt)
    db.flush()
    return pt


def _verification_type(db, name="age_verification", tier=1):
    vt = VerificationType(verification_name=name, tier=tier, description="x")
    db.add(vt)
    db.flush()
    return vt


def _uploaded_proof(db, user, proof_type, *, data=b"PROOFBYTES"):
    locator = blobstore.store_proof_bytes(db, data)  # encrypted at rest
    p = UserProof(
        user_id=user.id, proof_type_id=proof_type.id, status="uploaded",
        storage_backend=blobstore.ENCRYPTED_USER_PROOF, locator=locator,
        file_hash="abc", uploaded_at=utcnow(),
    )
    db.add(p)
    db.flush()
    return p


def test_proof_bytes_decrypts_on_serve_and_stays_encrypted_at_rest(db_session, points, operator):
    user = _user(db_session, "kycb@example.com")
    pt = _proof_type(db_session)
    proof = _uploaded_proof(db_session, user, pt, data=b"SECRET-ID-BYTES")

    data, mime = admin.proof_bytes_for(db_session, operator, user.id, proof.id)
    assert data == b"SECRET-ID-BYTES"  # decrypted on serve
    assert mime == "image/jpeg"  # document category → image
    # at rest the bytes are Fernet ciphertext, never the plaintext.
    blob = db_session.get(UserProofBlob, proof.locator)
    assert blob.data != b"SECRET-ID-BYTES"


def test_proof_bytes_404_for_another_users_proof(db_session, points, operator):
    u1 = _user(db_session, "kyc1@example.com")
    u2 = _user(db_session, "kyc2b@example.com")
    pt = _proof_type(db_session)
    proof = _uploaded_proof(db_session, u1, pt)
    with pytest.raises(HTTPException) as ei:
        admin.proof_bytes_for(db_session, operator, u2.id, proof.id)  # wrong owner
    assert ei.value.status_code == 404


def test_extraction_view_folds_proofs_into_verification_cards(db_session, points, operator):
    user = _user(db_session, "kycv@example.com")
    id_pt = _proof_type(db_session, "government_id_photo", "document")
    age_vt = _verification_type(db_session, "age_verification", tier=1)
    db_session.add(VerificationProofRequirement(
        verification_type_id=age_vt.id, proof_type_id=id_pt.id, is_mandatory=True,
    ))
    _uploaded_proof(db_session, user, id_pt)
    db_session.flush()

    view = admin.extraction_view(db_session, user.id)
    assert len(view.proofs) == 1
    assert view.proofs[0].proof_category == "document"
    # the ID proof satisfies age_verification, whose attribute key is birth_date.
    card = next(c for c in view.cards if c.verification_name == "age_verification")
    assert card.attribute_keys == ["birth_date"]
    assert len(card.satisfying_proof_ids) == 1
    assert card.status == "pending"
    assert "birth_date" in view.attribute_keys


def test_extraction_view_404_for_system_account(db_session, points, operator):
    sys_u = User(email="sysx@example.com", password_hash="x", is_system=True)
    db_session.add(sys_u)
    db_session.flush()
    with pytest.raises(HTTPException) as ei:
        admin.extraction_view(db_session, sys_u.id)
    assert ei.value.status_code == 404


def test_extraction_apis_require_operator(client, register, db_session, monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "points")
    op_h, _ = register("exop@example.com")
    nonop_h, _ = register("exnonop@example.com")
    op = db_session.query(User).filter_by(email="exop@example.com").one()
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op.id])
    user = _user(db_session, "exkyc@example.com")
    pt = _proof_type(db_session)
    proof = _uploaded_proof(db_session, user, pt, data=b"VIDBYTES")
    db_session.commit()

    # extraction view: gated, then the workspace.
    assert client.get(f"/admin/users/{user.id}/extraction", headers=nonop_h).status_code == 403
    r = client.get(f"/admin/users/{user.id}/extraction", headers=op_h)
    assert r.status_code == 200, r.text
    assert r.json()["user_id"] == user.id

    # proof bytes: gated, then the decrypted stream.
    url = f"/admin/users/{user.id}/proofs/{proof.id}/bytes"
    assert client.get(url, headers=nonop_h).status_code == 403
    rb = client.get(url, headers=op_h)
    assert rb.status_code == 200, rb.text
    assert rb.content == b"VIDBYTES"


def test_extraction_view_keeps_flagged_proofs_visible(db_session, points, operator):
    user = _user(db_session, "kycf@example.com")
    id_pt = _proof_type(db_session, "government_id_photo", "document")
    age_vt = _verification_type(db_session, "age_verification", tier=1)
    db_session.add(VerificationProofRequirement(
        verification_type_id=age_vt.id, proof_type_id=id_pt.id, is_mandatory=True,
    ))
    proof = _uploaded_proof(db_session, user, id_pt)
    proof.status = "flagged"  # held for a second review (non-terminal)
    db_session.flush()

    view = admin.extraction_view(db_session, user.id)
    assert len(view.proofs) == 1  # flagged proofs stay visible, not lost
    assert view.proofs[0].status == "flagged"
    # still satisfies the age card (pending review).
    assert any(c.verification_name == "age_verification" for c in view.cards)


def _extraction_user_with_age_card(db_session):
    user = _user(db_session, f"kycbond{id(db_session)}@example.com")
    id_pt = _proof_type(db_session, "government_id_photo", "document")
    age_vt = _verification_type(db_session, "age_verification", tier=1)
    db_session.add(VerificationProofRequirement(
        verification_type_id=age_vt.id, proof_type_id=id_pt.id, is_mandatory=True,
    ))
    _uploaded_proof(db_session, user, id_pt)
    db_session.flush()
    return user


def test_extraction_view_derives_task_bond_from_filters(db_session, points, operator):
    from db.models import Task
    # an OPEN task whose basic filters require an age (→ birth_date → age_verification).
    owner = _user(db_session, "tbown@example.com")
    task = Task(owner_id=owner.id, desc="must be 18+", status="open",
                filters={"basic_filters": {"age_range": {"min": 18}}})
    db_session.add(task)
    db_session.flush()

    user = _extraction_user_with_age_card(db_session)
    view = admin.extraction_view(db_session, user.id)
    age_card = next(c for c in view.cards if c.verification_name == "age_verification")
    assert task.id in age_card.required_by_tasks  # the derived (inverted-matching) bond


def test_extraction_bond_omits_unmappable_advanced_filters(db_session, points, operator):
    from db.models import Task
    owner = _user(db_session, "tbown2@example.com")
    # advanced-only filters aren't parsed → no bond (the omit-where-unmappable bound).
    task = Task(owner_id=owner.id, desc="advanced only", status="open",
                filters={"advanced_filters": {"k": "deferred"}})
    db_session.add(task)
    db_session.flush()

    user = _extraction_user_with_age_card(db_session)
    view = admin.extraction_view(db_session, user.id)
    age_card = next(c for c in view.cards if c.verification_name == "age_verification")
    assert age_card.required_by_tasks == []  # advanced filters → no derived bond


# --- the operator gate (service + API) ---------------------------------------

def test_admin_reads_require_operator(db_session, points):
    nonop = _user(db_session, "nonop@example.com")  # not in OPERATOR_USER_IDS (default [])
    with pytest.raises(HTTPException) as ei:
        admin.require_operator(nonop)
    assert ei.value.status_code == 403


def test_admin_overview_api_gate(client, register, db_session, monkeypatch):
    op_h, _ = register("apiop@example.com")
    nonop_h, _ = register("apinonop@example.com")
    op = db_session.query(User).filter_by(email="apiop@example.com").one()
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op.id])

    assert client.get("/admin/overview", headers=nonop_h).status_code == 403
    r = client.get("/admin/overview", headers=op_h)
    assert r.status_code == 200, r.text
    assert "wallets" in r.json() and "busyness" in r.json()
