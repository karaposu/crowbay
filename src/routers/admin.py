# filepath: src/routers/admin.py

"""The Operator's Seat — read-only admin dashboard endpoints (operator-gated).

State-of-the-World (overview + users) and the Worklist for the already-built
operator actions (proof verdicts + attribute extractions). All reads; no money
moves here. The payment-release queue is deferred (the release-gate decision).
"""

from fastapi import APIRouter, Depends, Query, Response
from sqlalchemy.orm import Session

from db.deps import get_db
from db.models import User
from routers.deps import get_current_user
from schemas.admin import (
    ExtractionQueueRow,
    ProofRow,
    ReleaseQueueRow,
    SystemOverview,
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
