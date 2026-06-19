# filepath: src/services/clarifier_drafts.py

"""Task-draft lifecycle (BOM §6) — the service behind the draft endpoints.

The seam: a draft is created from a TaskCreate, the clarifier runs (§4) and
composes a card (§5), the Launcher resolves/revises, and APPROVAL funnels into
the EXISTING task_service.launch_task — so POST /tasks, fan-out ordering, and
audit all stay exactly as they were. Transitions are enforced here, never on
the client.

Status machine (db/models/clarifier.py):
  clarifying → awaiting_approval | held | declined  (set by the engine's archetype)
  held → (operator) → awaiting_approval | declined
  awaiting_approval → (approve) → launched
  any pre-launch → (cancel) → abandoned
"""

from fastapi import HTTPException
from fastapi import status as http
from sqlalchemy.orm import Session

from config import settings
from db.models import DraftStatus, Task, TaskDraft, User
from schemas.clarifier import build_task_create
from schemas.task import TaskCreate
from services import audit, notifications
from services import tasks as task_service
from services.clarifier import (
    build_live_card,
    effective_slots,
    run_clarifier,
    unresolved_blocking,
)
from services.notifications import notify

_RESOLVABLE = {DraftStatus.CLARIFYING.value, DraftStatus.AWAITING_APPROVAL.value}
_REVISABLE = _RESOLVABLE | {DraftStatus.DECLINED.value, DraftStatus.HELD.value}


def _owned(db: Session, owner: User, draft_id: int) -> TaskDraft:
    d = db.get(TaskDraft, draft_id)
    if d is None or d.owner_id != owner.id:
        raise HTTPException(http.HTTP_404_NOT_FOUND, "Draft not found")
    return d


def _latest_run(draft: TaskDraft):
    return draft.runs[-1] if draft.runs else None


def blocking_remaining(draft: TaskDraft) -> list[str]:
    """Entry codes still blocking the CTA — the ONE blocking predicate, shared
    with the card's own cta-lock (services.clarifier.unresolved_blocking, which
    reads the live-rebuilt card's items). Empty ⇒ the CTA may unlock."""
    run = _latest_run(draft)
    if run is None:
        return []
    return unresolved_blocking(run)


# --- lifecycle ---------------------------------------------------------------


def create_draft(
    db: Session, owner: User, task: TaskCreate, *,
    idempotency_key: str | None = None, request_id: str | None = None,
) -> TaskDraft:
    """Create + run. Idempotency key dedupes double-taps (Telegram)."""
    if idempotency_key:
        prior = (
            db.query(TaskDraft)
            .filter_by(idempotency_key=idempotency_key, owner_id=owner.id)
            .first()
        )
        if prior is not None:
            return prior

    draft = TaskDraft(
        owner_id=owner.id,
        payload=task.model_dump(mode="json"),
        idempotency_key=idempotency_key,
    )
    db.add(draft)
    db.flush()

    run_clarifier(db, draft, request_id=request_id)  # sets status + persists run/card
    audit.record(db, "draft.created", actor_id=owner.id,
                 target_type="task_draft", target_id=draft.id, request_id=request_id)

    if draft.status == DraftStatus.HELD.value:
        _notify_operators(db, draft)
        audit.record(db, "draft.held", actor_id=owner.id,
                     target_type="task_draft", target_id=draft.id, request_id=request_id)
    elif draft.status == DraftStatus.DECLINED.value:
        audit.record(db, "draft.declined", actor_id=owner.id,
                     target_type="task_draft", target_id=draft.id, request_id=request_id)
    return draft


def revise(
    db: Session, owner: User, draft_id: int, task: TaskCreate, *,
    request_id: str | None = None,
) -> TaskDraft:
    """New text/fields → a fresh run (cached if identical). Resolutions on the
    new run start empty; codes the revision cleared no longer block."""
    d = _owned(db, owner, draft_id)
    if d.status not in _REVISABLE:
        raise HTTPException(http.HTTP_409_CONFLICT, f"Cannot revise a {d.status} draft")
    d.payload = task.model_dump(mode="json")
    d.status = DraftStatus.CLARIFYING.value
    db.flush()
    run_clarifier(db, d, request_id=request_id)
    return d


def add_resolution(
    db: Session, owner: User, draft_id: int, entry_code: str, kind: str,
    value: dict | list | str | None,
) -> TaskDraft:
    """Record the Launcher's choice for a card item (chip tap / typed answer /
    stet / override) on the latest run's detection record (catalog §2.6)."""
    d = _owned(db, owner, draft_id)
    if d.status not in _RESOLVABLE:
        raise HTTPException(http.HTTP_409_CONFLICT, f"Cannot resolve a {d.status} draft")
    run = _latest_run(d)
    rec = next((r for r in (run.detections if run else []) if r.code == entry_code), None)
    if rec is None:
        raise HTTPException(http.HTTP_404_NOT_FOUND, f"No detection {entry_code} on this draft")
    if kind == "typed-answer" and not (isinstance(value, str) and value.strip()):
        # an empty typed answer must not half-resolve: it would drop the question
        # and unlock the CTA while the slot stays empty (data-fidelity guard).
        raise HTTPException(http.HTTP_422_UNPROCESSABLE_ENTITY,
                            "A typed answer can't be empty — type something or cancel.")
    if kind == "revert":  # drop the folded answer → the question re-appears
        rec.resolution = None
        rec.resolution_value = None
    else:  # single-valued per slot: a re-tap overwrites (idempotent)
        rec.resolution = kind
        rec.resolution_value = value
    db.flush()
    return d


def approve(
    db: Session, owner: User, draft_id: int, *, request_id: str | None = None,
) -> Task:
    """The consensus snapshot → the existing launch path. Funnels into
    task_service.launch_task; copies the normalized slots onto the task
    (catalog §6 output contract); fan-out fires exactly as the direct path."""
    d = _owned(db, owner, draft_id)
    if d.status != DraftStatus.AWAITING_APPROVAL.value:
        raise HTTPException(http.HTTP_409_CONFLICT,
                            f"Draft is {d.status}, not awaiting approval")
    remaining = blocking_remaining(d)
    if remaining:
        raise HTTPException(http.HTTP_409_CONFLICT,
                            f"Resolve the open questions first: {', '.join(remaining)}")

    run = _latest_run(d)
    task = task_service.launch_task(db, owner, build_task_create(d.payload))
    if run is not None:
        # Copy the EFFECTIVE slots (AI's + the Launcher's folded answers) — NOT
        # the raw run.normalized_slots — so the launched task carries what the
        # Launcher approved (kills the evil twin). Re-persist the folded card as
        # the consent snapshot (catalog §5.4 — reproducible from run+answers).
        task.normalized_slots = effective_slots(run).normalized().model_dump()
        task.clarifier_run_id = run.id
        run.card_payload = build_live_card(run).model_dump()
    d.status = DraftStatus.LAUNCHED.value
    d.task_id = task.id
    db.flush()

    audit.record(db, "draft.approved", actor_id=owner.id,
                 target_type="task_draft", target_id=d.id, request_id=request_id)
    audit.record(db, "task.launched", actor_id=owner.id, target_type="task",
                 target_id=task.id,
                 payload={"via": "clarifier_draft", "draft_id": d.id},
                 request_id=request_id)
    notifications.fan_out_task_matched(db, task)  # matching C7 — same as direct
    return task


def abandon(db: Session, owner: User, draft_id: int, *, request_id: str | None = None) -> TaskDraft:
    d = _owned(db, owner, draft_id)
    if d.status == DraftStatus.LAUNCHED.value:
        raise HTTPException(http.HTTP_409_CONFLICT, "Already launched")
    d.status = DraftStatus.ABANDONED.value
    db.flush()
    audit.record(db, "draft.abandoned", actor_id=owner.id,
                 target_type="task_draft", target_id=d.id, request_id=request_id)
    return d


def hold_resolution(
    db: Session, operator: User, draft_id: int, decision: str, *,
    note: str | None = None, request_id: str | None = None,
) -> TaskDraft:
    """Operator-gated: resolve a held (CJ-K3-uncertain) draft. The operator
    list is config (OPERATOR_USER_IDS) — the minimal gate until a real roles
    component exists (BOM §0)."""
    if operator.id not in settings.OPERATOR_USER_IDS:
        raise HTTPException(http.HTTP_403_FORBIDDEN, "Not an operator")
    d = db.get(TaskDraft, draft_id)
    if d is None:
        raise HTTPException(http.HTTP_404_NOT_FOUND, "Draft not found")
    if d.status != DraftStatus.HELD.value:
        raise HTTPException(http.HTTP_409_CONFLICT, f"Draft is {d.status}, not held")

    d.status = (DraftStatus.AWAITING_APPROVAL.value if decision == "approve"
                else DraftStatus.DECLINED.value)
    db.flush()
    audit.record(db, f"draft.hold_{decision}", actor_id=operator.id,
                 target_type="task_draft", target_id=d.id,
                 payload={"note": note}, request_id=request_id)
    owner = db.get(User, d.owner_id)
    if owner is not None:
        notify(db, owner, "clarifier.hold_resolved",
               f"Your task draft #{d.id} was reviewed: {decision}.",
               dedupe_key=f"hold_resolved:{d.id}")
    return d


def _notify_operators(db: Session, draft: TaskDraft) -> None:
    for uid in settings.OPERATOR_USER_IDS:
        operator = db.get(User, uid)
        if operator is not None:
            notify(db, operator, "clarifier.hold",
                   f"Task draft #{draft.id} needs a quick policy review.",
                   dedupe_key=f"hold:{draft.id}:{uid}")
