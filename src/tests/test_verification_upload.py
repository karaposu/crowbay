# filepath: src/tests/test_verification_upload.py

"""Proof Uploading R2 (backend ingest): consent → upload an identity proof → the
backend reads the bytes from the shared volume, stores them ENCRYPTED, and writes
a UserProof. A temp dir stands in for the gateway's shared volume (no Telegram).
"""

import hashlib

import pytest

from config import settings
from services import blobstore


@pytest.fixture()
def gateway_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "TG_BOT_API_FILE_DIR", str(tmp_path))
    return tmp_path


@pytest.fixture()
def proof_type(db_session):
    """Seed the government_id_photo proof type (≤10MB) the upload validates against."""
    from db.models.verification import ProofType

    pt = ProofType(
        proof_name="government_id_photo",
        proof_category="document",
        description="ID photo",
        file_requirements={"formats": ["jpg", "png"], "max_mb": 10},
        extraction_capabilities=["birth_date", "gender", "nationality"],
    )
    db_session.add(pt)
    db_session.commit()
    return pt


def test_consent_then_upload_stores_encrypted_userproof(
    client, register, db_session, gateway_dir, proof_type
):
    headers, _ = register("kyc@example.com")
    assert client.post("/verification/consent", headers=headers).status_code == 200

    payload = b"fake-government-id-photo" * 50
    img = gateway_dir / "id.jpg"
    img.write_bytes(payload)
    r = client.post(
        "/verification/proofs",
        headers=headers,
        json={
            "proof_type": "government_id_photo",
            "file_path": str(img),
            "mime_type": "image/jpeg",
        },
    )
    assert r.status_code == 200, r.text

    from db.models.verification import UserProof, UserProofBlob

    proof = db_session.query(UserProof).one()
    assert proof.status == "uploaded"
    assert proof.storage_backend == "encrypted_user_proof"
    assert proof.locator is not None
    assert proof.file_hash == hashlib.sha256(payload).hexdigest()

    # at rest the bytes are ciphertext; the blob layer decrypts back to plaintext
    blob = db_session.get(UserProofBlob, proof.locator)
    assert bytes(blob.data) != payload
    assert blobstore.read_proof_bytes(db_session, proof.locator) == payload


def test_consent_is_recorded(client, register, db_session):
    headers, pair = register("consent@example.com")
    client.post("/verification/consent", headers=headers)
    from db.models import User

    user = db_session.query(User).filter(User.email == "consent@example.com").one()
    assert user.kyc_consent_at is not None


def test_upload_without_consent_is_403(client, register, gateway_dir, proof_type):
    headers, _ = register("noconsent@example.com")
    img = gateway_dir / "id.jpg"
    img.write_bytes(b"x" * 64)
    r = client.post(
        "/verification/proofs",
        headers=headers,
        json={"proof_type": "government_id_photo", "file_path": str(img)},
    )
    assert r.status_code == 403


def test_unknown_proof_type_404(client, register, gateway_dir):
    headers, _ = register("unknown@example.com")
    client.post("/verification/consent", headers=headers)
    img = gateway_dir / "x.jpg"
    img.write_bytes(b"x")
    r = client.post(
        "/verification/proofs",
        headers=headers,
        json={"proof_type": "not_a_real_proof", "file_path": str(img)},
    )
    assert r.status_code == 404


def test_oversize_proof_413(client, register, gateway_dir, proof_type):
    headers, _ = register("big@example.com")
    client.post("/verification/consent", headers=headers)
    big = gateway_dir / "huge.jpg"
    big.write_bytes(b"x" * (11 * 1024 * 1024))  # > the 10MB ID limit
    r = client.post(
        "/verification/proofs",
        headers=headers,
        json={"proof_type": "government_id_photo", "file_path": str(big)},
    )
    assert r.status_code == 413


def test_path_traversal_400(client, register, gateway_dir, tmp_path, proof_type):
    headers, _ = register("trav@example.com")
    client.post("/verification/consent", headers=headers)
    outside = tmp_path.parent / "escape.jpg"  # a sibling of the gateway dir
    outside.write_bytes(b"nope")
    r = client.post(
        "/verification/proofs",
        headers=headers,
        json={"proof_type": "government_id_photo", "file_path": str(outside)},
    )
    assert r.status_code == 400
