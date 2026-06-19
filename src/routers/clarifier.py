# filepath: src/routers/clarifier.py

"""Task-draft lifecycle endpoints (BOM §6).

The clarifier's HTTP surface: create a draft (runs the consumer + composes the
card), read/resolve/revise it, and approve → which funnels into the existing
launch path. POST /tasks is untouched; clients choose the draft flow only when
the capability flag is on.
"""

from fastapi import APIRouter, Depends, Header, Request
from sqlalchemy.orm import Session

from config import settings
from db.deps import get_db
from db.models import TaskDraft, User
from routers.deps import get_current_user
from schemas.draft import CapabilityRead, DraftRead, HoldResolution, ResolutionCreate
from schemas.task import TaskCreate, TaskRead
from services import clarifier_drafts as drafts
from services import matching
from services.clarifier import build_live_card

router = APIRouter(prefix="/tasks/drafts", tags=["clarifier"])


def _request_id(request: Request) -> str | None:
    return getattr(request.state, "request_id", None)


def _preview_line(db: Session, owner_id: int, payload: dict) -> str | None:
    """The audience-preview line for the card (privacy-floored) — computed at
    response time because it's live (catalog §5: the card's last info line)."""
    filters = payload.get("filters")
    count, _ = matching.audience_count(db, filters, exclude_user_id=owner_id)
    if count < settings.AUDIENCE_PRIVACY_FLOOR:
        return f"👥 Matching right now: fewer than {settings.AUDIENCE_PRIVACY_FLOOR}"
    return f"👥 Matching right now: {count}"


def _to_read(db: Session, draft: TaskDraft) -> DraftRead:
    run = draft.runs[-1] if draft.runs else None
    card = None
    if run is not None:
        # Rebuild the card LIVE from the run + recorded answers — never the
        # stale persisted blob — so a tap visibly folds in (✓) and the CTA
        # unlocks. Both clients re-fetch + redraw this, so they stay identical.
        preview = _preview_line(db, draft.owner_id, draft.payload or {})
        card = build_live_card(run, preview_line=preview)
    return DraftRead(
        id=draft.id,
        status=draft.status,
        archetype=card.archetype if card else None,
        card=card,
        capability=settings.CLARIFIER_BACKEND != "off",
        blocking_remaining=drafts.blocking_remaining(draft),
        task_id=draft.task_id,
    )


@router.get("/capability", response_model=CapabilityRead)
def capability() -> CapabilityRead:
    """Clients call this to decide: use the draft flow, or POST /tasks directly."""
    return CapabilityRead(
        clarifier_enabled=settings.CLARIFIER_BACKEND != "off",
        backend=settings.CLARIFIER_BACKEND,
    )


@router.post("", response_model=DraftRead, status_code=201)
def create_draft(
    body: TaskCreate,
    request: Request,
    idempotency_key: str | None = Header(default=None, alias="Idempotency-Key"),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> DraftRead:
    draft = drafts.create_draft(db, user, body, idempotency_key=idempotency_key,
                                request_id=_request_id(request))
    return _to_read(db, draft)


@router.get("/{draft_id}", response_model=DraftRead)
def get_draft(
    draft_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> DraftRead:
    return _to_read(db, drafts._owned(db, user, draft_id))


@router.post("/{draft_id}/resolutions", response_model=DraftRead)
def add_resolution(
    draft_id: int,
    body: ResolutionCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> DraftRead:
    draft = drafts.add_resolution(db, user, draft_id, body.entry_code, body.kind, body.value)
    return _to_read(db, draft)


@router.post("/{draft_id}/revise", response_model=DraftRead)
def revise(
    draft_id: int,
    body: TaskCreate,
    request: Request,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> DraftRead:
    draft = drafts.revise(db, user, draft_id, body, request_id=_request_id(request))
    return _to_read(db, draft)


@router.post("/{draft_id}/approve", response_model=TaskRead, status_code=201)
def approve(
    draft_id: int,
    request: Request,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> TaskRead:
    task = drafts.approve(db, user, draft_id, request_id=_request_id(request))
    return TaskRead.model_validate(task)


@router.post("/{draft_id}/abandon", response_model=DraftRead)
def abandon(
    draft_id: int,
    request: Request,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> DraftRead:
    return _to_read(db, drafts.abandon(db, user, draft_id, request_id=_request_id(request)))


@router.post("/{draft_id}/hold-resolution", response_model=DraftRead)
def hold_resolution(
    draft_id: int,
    body: HoldResolution,
    request: Request,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> DraftRead:
    """Operator-gated (OPERATOR_USER_IDS) resolution of a held draft."""
    draft = drafts.hold_resolution(db, user, draft_id, body.decision,
                                   note=body.note, request_id=_request_id(request))
    return _to_read(db, draft)
