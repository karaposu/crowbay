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
from datetime import timedelta

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from config import settings
from db.base import utcnow
from db.models import User
from db.models.verification import (
    ProofType,
    UserProof,
    UserVerification,
    VerificationData,
    VerificationHistory,
    VerificationProofUsage,
    VerificationType,
)
from services import blobstore
from services.attributes import FIELD_BIRTH_DATE, FIELD_CITY, FIELD_COUNTRY, FIELD_GENDER
from services.gateway_files import read_from_shared_volume

_DEFAULT_MAX_MB = 50  # fallback cap when a proof type omits max_mb

# R3 (the operator's manual extraction write): a demographic attribute grants its
# verification; identity facts (full_name, nationality) live under basic_identity.
_FIELD_VERIFICATION = {
    FIELD_BIRTH_DATE: "age_verification",
    FIELD_GENDER: "gender_verification",
    FIELD_COUNTRY: "location_verification",
    FIELD_CITY: "location_verification",
}
_BASIC_IDENTITY = "basic_identity"

# The reverse of _FIELD_VERIFICATION: which demographic attribute keys an operator
# fills to grant a given verification. The dashboard extraction editor reads this to
# show the right keys per verification. basic_identity is granted by the operator's
# identity-confirm (a face-match attestation), not by a demographic key.
_VERIFICATION_FIELDS: dict[str, list[str]] = {}
for _field, _vname in _FIELD_VERIFICATION.items():
    _VERIFICATION_FIELDS.setdefault(_vname, []).append(_field)


def attribute_keys_for(verification_name: str) -> list[str]:
    """The demographic attribute key(s) an operator fills to grant this verification
    (e.g. age_verification -> ['birth_date']). Empty for basic_identity (granted via
    the identity-confirm attestation, not a key)."""
    return sorted(_VERIFICATION_FIELDS.get(verification_name, []))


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


# --- R3: the operator's manual extraction write ------------------------------


def _require_operator(operator: User) -> None:
    if operator.id not in settings.OPERATOR_USER_IDS:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Not an operator")


def _ensure_verified(db: Session, user: User, verification_name: str) -> UserVerification | None:
    """Get-or-create a VERIFIED UserVerification for (user, verification type).
    Returns None when the verification type isn't seeded (skipped gracefully)."""
    vtype = db.query(VerificationType).filter_by(verification_name=verification_name).first()
    if vtype is None:
        return None
    now = utcnow()
    uv = (
        db.query(UserVerification)
        .filter_by(user_id=user.id, verification_type_id=vtype.id)
        .first()
    )
    if uv is None:
        uv = UserVerification(user_id=user.id, verification_type_id=vtype.id)
        db.add(uv)
    uv.status = "verified"
    uv.completed_at = now
    if vtype.expires_after_days:
        uv.expires_at = now + timedelta(days=vtype.expires_after_days)
    db.flush()
    return uv


def _write_attribute(
    db: Session, user: User, field: str, value: str, source: UserVerification
) -> None:
    """Supersede the field's current value, then write the new one — mirrors
    services.attributes.grant_verified_attributes (lowercased) so matching reads it."""
    db.query(VerificationData).filter(
        VerificationData.user_id == user.id,
        VerificationData.field_name == field,
        VerificationData.is_current.is_(True),
    ).update({"is_current": False})
    db.add(
        VerificationData(
            user_id=user.id,
            field_name=field,
            field_value=str(value).strip().lower(),
            verification_source_id=source.id,
            confidence_score=None,  # a human verified it — confident (NULL passes matching)
            is_current=True,
        )
    )


def verify_user(
    db: Session,
    operator: User,
    user: User,
    *,
    attributes: dict[str, str],
    identity_confirmed: bool = False,
) -> list[str]:
    """R3 — persist an operator's manual extraction. Writes the verified attributes
    (VerificationData), derives + flips the UserVerifications they satisfy
    (demographics → their verification; identity facts → basic_identity from the
    operator's manual face-match confirm), links the user's uploaded proofs, and
    records history. Returns the verification names marked verified. Operator-gated.

    The raw proof bytes are RETAINED (encrypted) — deletion is a later retention
    sweep gated on the legal retention determination, not done here.
    """
    _require_operator(operator)

    granted: dict[str, UserVerification] = {}
    for field in attributes:
        vname = _FIELD_VERIFICATION.get(field)
        if vname and vname not in granted:
            uv = _ensure_verified(db, user, vname)
            if uv is not None:
                granted[vname] = uv
    if identity_confirmed:
        uv = _ensure_verified(db, user, _BASIC_IDENTITY)
        if uv is not None:
            granted[_BASIC_IDENTITY] = uv

    # write each attribute under its source verification; an attribute whose home
    # verification wasn't granted (e.g. a name with no identity confirm) is skipped
    for field, value in attributes.items():
        source = granted.get(_FIELD_VERIFICATION.get(field) or _BASIC_IDENTITY)
        if source is not None:
            _write_attribute(db, user, field, value, source)

    _consume_proofs(db, user, list(granted.values()), operator)
    db.flush()
    return sorted(granted)


def _consume_proofs(
    db: Session, user: User, verifications: list[UserVerification], operator: User
) -> None:
    """Link the user's uploaded proofs to the granted verifications, mark them
    verified, and audit (one history row per verification)."""
    proofs = (
        db.query(UserProof)
        .filter(UserProof.user_id == user.id, UserProof.status == "uploaded")
        .all()
    )
    now = utcnow()
    for proof in proofs:
        proof.status = "verified"
        proof.processed_at = now
        for uv in verifications:
            db.add(VerificationProofUsage(user_verification_id=uv.id, user_proof_id=proof.id))
    for uv in verifications:
        db.add(
            VerificationHistory(
                user_verification_id=uv.id,
                action="approved",
                actor_id=str(operator.id),
                actor_type="operator",
            )
        )


def reject_proofs(db: Session, operator: User, user: User, *, reason: str) -> int:
    """R3 — reject a user's pending proofs (invalid / fraudulent). Marks them
    rejected with a reason; no attributes are written. Operator-gated."""
    _require_operator(operator)
    proofs = (
        db.query(UserProof)
        .filter(UserProof.user_id == user.id, UserProof.status == "uploaded")
        .all()
    )
    now = utcnow()
    for proof in proofs:
        proof.status = "rejected"
        proof.rejection_reason = reason
        proof.processed_at = now
    db.flush()
    return len(proofs)


def flag_proofs(db: Session, operator: User, user: User, *, reason: str) -> int:
    """Flag a user's pending proofs for a SECOND review — a NON-TERMINAL hold
    (escalate, don't decide). Marks them 'flagged' with the operator's note; writes
    no attributes and rejects nothing. A flagged proof leaves the active extraction
    queue but stays visible on the user's extraction view; unflag_proofs returns it.
    Operator-gated. (Mirrors reject_proofs — only the status differs, and it's
    reversible. `rejection_reason` doubles as the disposition note.)"""
    _require_operator(operator)
    proofs = (
        db.query(UserProof)
        .filter(UserProof.user_id == user.id, UserProof.status == "uploaded")
        .all()
    )
    now = utcnow()
    for proof in proofs:
        proof.status = "flagged"
        proof.rejection_reason = reason  # the disposition note (flag reason)
        proof.processed_at = now
    db.flush()
    return len(proofs)


def unflag_proofs(db: Session, operator: User, user: User) -> int:
    """Return a user's flagged proofs to the active extraction queue (the resurface
    half of flag — flag is non-terminal). Clears the flag note. Operator-gated."""
    _require_operator(operator)
    proofs = (
        db.query(UserProof)
        .filter(UserProof.user_id == user.id, UserProof.status == "flagged")
        .all()
    )
    for proof in proofs:
        proof.status = "uploaded"
        proof.rejection_reason = None
        proof.processed_at = None
    db.flush()
    return len(proofs)
