# filepath: src/routers/admin.py

"""The Operator's Seat — read-only admin dashboard endpoints (operator-gated).

State-of-the-World (overview + users) and the Worklist for the already-built
operator actions (proof verdicts + attribute extractions). All reads; no money
moves here. The payment-release queue is deferred (the release-gate decision).
"""

from fastapi import APIRouter, Depends, Query, Request, Response
from sqlalchemy.orm import Session

from db.deps import get_db
from db.models import User
from routers.deps import get_current_user
from schemas.admin import (
    ExtractionQueueRow,
    ExtractionView,
    ProofRow,
    ReleaseQueueRow,
    SystemOverview,
    TaskDetail,
    TaskRow,
    UserDetail,
    UserRow,
    VerdictQueueRow,
)
from schemas.common import Page
from services import admin

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/overview", response_model=SystemOverview)
def overview(
    user: User = Depends(get_current_user), db: Session = Depends(get_db)
) -> SystemOverview:
    """System money-positions (per coin) + busyness — the situation board."""
    admin.require_operator(user)
    return admin.system_overview(db)


@router.get("/users", response_model=Page[UserRow])
def users(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=20, ge=1, le=100),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Page[UserRow]:
    """Users with derived aggregates: balance, net earned, tasks done / launched."""
    admin.require_operator(user)
    items, total = admin.list_users(db, page=page, size=size)
    return Page(items=items, total=total, page=page, size=size)


@router.get("/users/{user_id}", response_model=UserDetail)
def user_detail(
    user_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> UserDetail:
    """Per-user drill-down: the list aggregates + the staff role + the user's jumps,
    ledger rows, and verifications (metadata only — the encrypted KYC bytes aren't
    served). 404 if the user doesn't exist or is the reserved system account."""
    admin.require_operator(user)
    return admin.user_detail(db, user_id)


@router.get("/users/{user_id}/extraction", response_model=ExtractionView)
def user_extraction(
    user_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ExtractionView:
    """The operator's extraction workspace for a user: their uploaded proofs + the
    per-verification cards (satisfiable verifications + the attribute keys to fill).
    The proof BYTES come from the gated byte endpoint below."""
    admin.require_operator(user)
    return admin.extraction_view(db, user_id)


@router.get("/users/{user_id}/proofs/{proof_id}/bytes")
def user_proof_bytes(
    user_id: int,
    proof_id: int,
    request: Request,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Response:
    """Stream a KYC proof's decrypted bytes for operator review — the gated + AUDITED
    byte path (the data-minimization boundary; bytes stay encrypted at rest). 404 if
    the proof isn't this user's."""
    admin.require_operator(user)
    data, mime = admin.proof_bytes_for(
        db, user, user_id, proof_id,
        request_id=getattr(request.state, "request_id", None),
    )
    return Response(content=data, media_type=mime)


@router.get("/tasks", response_model=Page[TaskRow])
def tasks(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=20, ge=1, le=100),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Page[TaskRow]:
    """Tasks newest-first with a derived jumps-count (slots filled)."""
    admin.require_operator(user)
    items, total = admin.list_tasks(db, page=page, size=size)
    return Page(items=items, total=total, page=page, size=size)


@router.get("/tasks/{task_id}", response_model=TaskDetail)
def task_detail(
    task_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> TaskDetail:
    """Per-task drill-down: the task + its jumps + its settlements. 404 if missing."""
    admin.require_operator(user)
    return admin.task_detail(db, task_id)


@router.get("/worklist/verdicts", response_model=Page[VerdictQueueRow])
def verdict_worklist(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=20, ge=1, le=100),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Page[VerdictQueueRow]:
    """The proof-verdict queue: jumps awaiting a verdict (SUBMITTED), oldest first."""
    admin.require_operator(user)
    items, total = admin.verdict_worklist(db, page=page, size=size)
    return Page(items=items, total=total, page=page, size=size)


@router.get("/worklist/releases", response_model=Page[ReleaseQueueRow])
def release_worklist(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=20, ge=1, le=100),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Page[ReleaseQueueRow]:
    """The payment-release queue: VERIFIED jumps whose payout is held (auto_release
    off), awaiting an operator release. Oldest first."""
    admin.require_operator(user)
    items, total = admin.release_worklist(db, page=page, size=size)
    return Page(items=items, total=total, page=page, size=size)


@router.get("/worklist/verdicts/{jump_id}/recording")
def verdict_recording(
    jump_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Response:
    """Stream a queued jump's proof recording so the operator can review it before
    ruling. 404 if the jump has no recording."""
    admin.require_operator(user)
    data, mime = admin.recording_for(db, jump_id)
    return Response(content=data, media_type=mime)


@router.get("/worklist/extractions", response_model=Page[ExtractionQueueRow])
def extraction_worklist(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=20, ge=1, le=100),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Page[ExtractionQueueRow]:
    """The attribute-extraction queue: users with uploaded proofs, oldest first."""
    admin.require_operator(user)
    items, total = admin.extraction_worklist(db, page=page, size=size)
    return Page(items=items, total=total, page=page, size=size)


@router.get("/worklist/extractions/{user_id}", response_model=list[ProofRow])
def extraction_detail(
    user_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> list[ProofRow]:
    """Drill-down: the uploaded identity proofs awaiting extraction for one user
    (metadata only — the encrypted bytes aren't served here)."""
    admin.require_operator(user)
    return admin.extraction_proofs(db, user_id)
