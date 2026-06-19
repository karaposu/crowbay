# filepath: src/routers/verification.py

from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from db.deps import get_db
from db.models import User
from routers.deps import get_current_user
from schemas.auth import Msg
from schemas.verification import ProofUploadIn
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
