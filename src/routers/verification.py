# filepath: src/routers/verification.py

from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session

from db.deps import get_db
from db.models import User
from routers.deps import get_current_user
from schemas.auth import Msg
from schemas.verification import FlagIn, ProofUploadIn, RejectIn, VerifyIn
from services import audit
from services import verification as verification_service

router = APIRouter(prefix="/verification", tags=["verification"])


@router.post("/consent", response_model=Msg)
def accept_consent(
    request: Request,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    """Record the user's consent to identity-data processing (required before any
    proof upload)."""
    verification_service.record_consent(db, user)
    audit.record(
        db,
        "verification.consent_accepted",
        actor_id=user.id,
        target_type="user",
        target_id=user.id,
        request_id=getattr(request.state, "request_id", None),
    )
    return {"msg": "Consent recorded"}


@router.post("/proofs", response_model=Msg)
def upload_proof(
    body: ProofUploadIn,
    request: Request,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    """Ingest an uploaded identity proof: the bot forwards the gateway file path,
    the backend stores the bytes encrypted and writes a UserProof."""
    proof = verification_service.ingest_proof(
        db,
        user,
        proof_type_name=body.proof_type,
        file_path=body.file_path,
        mime_type=body.mime_type,
    )
    audit.record(
        db,
        "verification.proof_uploaded",
        actor_id=user.id,
        target_type="user_proof",
        target_id=proof.id,
        payload={"proof_type": body.proof_type},
        request_id=getattr(request.state, "request_id", None),
    )
    return {"msg": "Proof received"}


# --- operator review (R3 write-service; ships before the S3 cockpit UI) -------


def _subject(db: Session, user_id: int) -> User:
    subject = db.get(User, user_id)
    if subject is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "User not found")
    return subject


@router.post("/{user_id}/verify", response_model=Msg)
def operator_verify(
    user_id: int,
    body: VerifyIn,
    request: Request,
    operator: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    """Operator-gated (OPERATOR_USER_IDS): persist a manual extraction — write the
    verified attributes and flip the verifications they satisfy."""
    subject = _subject(db, user_id)
    granted = verification_service.verify_user(
        db, operator, subject,
        attributes=body.attributes, identity_confirmed=body.identity_confirmed,
    )
    audit.record(
        db,
        "verification.verified",
        actor_id=operator.id,
        target_type="user",
        target_id=user_id,
        payload={"granted": granted},
        request_id=getattr(request.state, "request_id", None),
    )
    return {"msg": f"Verified: {', '.join(granted) or 'nothing'}"}


@router.post("/{user_id}/reject", response_model=Msg)
def operator_reject(
    user_id: int,
    body: RejectIn,
    request: Request,
    operator: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    """Operator-gated: reject a user's pending proofs (invalid / fraudulent)."""
    subject = _subject(db, user_id)
    count = verification_service.reject_proofs(db, operator, subject, reason=body.reason)
    audit.record(
        db,
        "verification.rejected",
        actor_id=operator.id,
        target_type="user",
        target_id=user_id,
        payload={"reason": body.reason, "count": count},
        request_id=getattr(request.state, "request_id", None),
    )
    return {"msg": f"Rejected {count} proof(s)"}


@router.post("/{user_id}/flag", response_model=Msg)
def operator_flag(
    user_id: int,
    body: FlagIn,
    request: Request,
    operator: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    """Operator-gated: FLAG a user's pending proofs for a second review — a
    non-terminal hold (escalate, don't decide). Reversible via /unflag."""
    subject = _subject(db, user_id)
    count = verification_service.flag_proofs(db, operator, subject, reason=body.reason)
    audit.record(
        db,
        "verification.flagged",
        actor_id=operator.id,
        target_type="user",
        target_id=user_id,
        payload={"reason": body.reason, "count": count},
        request_id=getattr(request.state, "request_id", None),
    )
    return {"msg": f"Flagged {count} proof(s) for review"}


@router.post("/{user_id}/unflag", response_model=Msg)
def operator_unflag(
    user_id: int,
    request: Request,
    operator: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    """Operator-gated: return a user's flagged proofs to the active extraction queue
    (the resurface half of flag)."""
    subject = _subject(db, user_id)
    count = verification_service.unflag_proofs(db, operator, subject)
    audit.record(
        db,
        "verification.unflagged",
        actor_id=operator.id,
        target_type="user",
        target_id=user_id,
        payload={"count": count},
        request_id=getattr(request.state, "request_id", None),
    )
    return {"msg": f"Returned {count} proof(s) to the queue"}
