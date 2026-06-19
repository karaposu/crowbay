# filepath: src/services/verification.py

"""KYC verification proof ingest (Proof Uploading R2, backend half).

App-level: a user uploads identity proofs (an ID photo + a selfie video). The bot
forwards a file REFERENCE (the gateway's shared-volume path); the backend reads
the bytes, stores them ENCRYPTED (services.blobstore → UserProofBlob), and writes
a UserProof row (status=uploaded). The operator later reviews + manually extracts
the attributes (R3/R4). Consent to identity-data processing is required before any
proof is accepted.
"""

import hashlib

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from db.base import utcnow
from db.models import User
from db.models.verification import ProofType, UserProof
from services import blobstore
from services.gateway_files import read_from_shared_volume

_DEFAULT_MAX_MB = 50  # fallback cap when a proof type omits max_mb


def record_consent(db: Session, user: User) -> None:
    """Record the user's consent to KYC / identity-data processing (idempotent —
    the first acceptance stamps the time)."""
    if user.kyc_consent_at is None:
        user.kyc_consent_at = utcnow()
        db.flush()


def ingest_proof(
    db: Session,
    user: User,
    *,
    proof_type_name: str,
    file_path: str,
    mime_type: str | None = None,
) -> UserProof:
    """Read the uploaded proof bytes from the shared volume, store them encrypted,
    and write a UserProof (status=uploaded). Requires prior consent."""
    if user.kyc_consent_at is None:
        raise HTTPException(
            status.HTTP_403_FORBIDDEN,
            "Consent to identity verification is required before uploading proofs.",
        )
    proof_type = db.query(ProofType).filter(ProofType.proof_name == proof_type_name).first()
    if proof_type is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"Unknown proof type: {proof_type_name}")

    max_mb = (proof_type.file_requirements or {}).get("max_mb", _DEFAULT_MAX_MB)
    data = read_from_shared_volume(file_path, max_bytes=max_mb * 1024 * 1024, what="proof")

    locator = blobstore.store_proof_bytes(db, data)  # encrypted at rest (R1)
    proof = UserProof(
        user_id=user.id,
        proof_type_id=proof_type.id,
        status="uploaded",
        storage_backend=blobstore.ENCRYPTED_USER_PROOF,
        locator=locator,
        file_hash=hashlib.sha256(data).hexdigest(),
        uploaded_at=utcnow(),
    )
    db.add(proof)
    db.flush()
    return proof
