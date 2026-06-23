# filepath: src/routers/tasks.py

from decimal import Decimal

from fastapi import APIRouter, Depends, File, HTTPException, Query, Request, UploadFile, status
from sqlalchemy.orm import Session

from config import settings
from db.deps import get_db
from db.models import User
from db.models.settlement import SettlementOutcome
from routers.deps import get_current_user
from schemas.common import Page
from schemas.task import (
    AudiencePreviewRequest,
    AudiencePreviewResponse,
    JumpRead,
    ParticipationRead,
    ProofSubmitRequest,
    TaskCreate,
    TaskRead,
    VerdictIn,
)
from services import audit, commission, notifications
from services import proofs as proof_service
from services import tasks as task_service
from services import verdict as verdict_service

router = APIRouter(prefix="/tasks", tags=["tasks"])


def _request_id(request: Request) -> str | None:
    return getattr(request.state, "request_id", None)


@router.post("", response_model=TaskRead, status_code=201)
def launch_task(
    body: TaskCreate,
    request: Request,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> TaskRead:
    task = task_service.launch_task(db, user, body)
    audit.record(
        db,
        "task.launched",
        actor_id=user.id,
        target_type="task",
        target_id=task.id,
        payload={"total_budget": task.total_budget, "num_jumpers": task.num_jumpers},
        request_id=_request_id(request),
    )
    notifications.fan_out_task_matched(db, task)  # matching C7
    return task


@router.get("", response_model=Page[TaskRead])
def browse_tasks(
    status: str | None = Query(default=None),
    category: str | None = Query(default=None),
    min_you_earn: float | None = Query(default=None, ge=0),
    page: int = Query(default=1, ge=1),
    size: int = Query(default=20, ge=1, le=100),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Page[TaskRead]:
    items, total = task_service.browse_tasks(
        db,
        viewer_id=user.id,
        status_filter=status,
        category=category,
        min_you_earn=min_you_earn,
        page=page,
        size=size,
    )
    return Page(
        items=[TaskRead.model_validate(t) for t in items],
        total=total,
        page=page,
        size=size,
    )


@router.post("/audience-preview", response_model=AudiencePreviewResponse)
def audience_preview(
    body: AudiencePreviewRequest,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> AudiencePreviewResponse:
    """How many verified Jumpers match these filters — shown to the Launcher
    before funding. Exact counts only above the privacy floor."""
    from services import matching

    filters = body.filters.model_dump(exclude_unset=True) if body.filters else None
    count, warnings = matching.audience_count(db, filters, exclude_user_id=user.id)
    if count < settings.AUDIENCE_PRIVACY_FLOOR:
        return AudiencePreviewResponse(
            eligible_count=None,
            display=f"fewer than {settings.AUDIENCE_PRIVACY_FLOOR}",
            warnings=warnings,
        )
    return AudiencePreviewResponse(eligible_count=count, display=str(count), warnings=warnings)


@router.get("/my", response_model=list[TaskRead])
def my_tasks(
    user: User = Depends(get_current_user), db: Session = Depends(get_db)
) -> list[TaskRead]:
    return task_service.my_tasks(db, user.id)


@router.get("/participated", response_model=list[ParticipationRead])
def participated_tasks(
    user: User = Depends(get_current_user), db: Session = Depends(get_db)
) -> list[ParticipationRead]:
    jumps = task_service.participated(db, user.id)
    return [
        ParticipationRead(jump=JumpRead.model_validate(j), task=TaskRead.model_validate(j.task))
        for j in jumps
    ]


@router.get("/{task_id}", response_model=TaskRead)
def get_task(
    task_id: int,
    _: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> TaskRead:
    return task_service.get_task(db, task_id)


@router.post("/{task_id}/jump", response_model=JumpRead, status_code=201)
def jump_on_task(
    task_id: int,
    request: Request,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> JumpRead:
    task = task_service.get_task(db, task_id)
    jump = task_service.jump_on_task(db, task, user)
    audit.record(
        db,
        "task.jumped",
        actor_id=user.id,
        target_type="jump",
        target_id=jump.id,
        payload={"task_id": task.id, "status": jump.status},
        request_id=_request_id(request),
    )
    if jump.status == "pending":
        notifications.notify_jump_pending(db, task, jump)
    if task.status == "full":
        notifications.notify_task_full(db, task)
    return jump


@router.get("/{task_id}/jumps", response_model=list[JumpRead])
def list_task_jumps(
    task_id: int,
    status: str | None = Query(default=None),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> list[JumpRead]:
    task = task_service.get_task(db, task_id)
    return task_service.list_jumps(db, task, user, status_filter=status)


@router.post("/{task_id}/jumps/{jump_id}/reject", response_model=JumpRead)
def reject_jump(
    task_id: int,
    jump_id: int,
    request: Request,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> JumpRead:
    task = task_service.get_task(db, task_id)
    jump = task_service.reject_jump(db, task, user, jump_id)
    audit.record(
        db,
        "task.jump_rejected",
        actor_id=user.id,
        target_type="jump",
        target_id=jump.id,
        payload={"task_id": task.id},
        request_id=_request_id(request),
    )
    notifications.notify_jump_decision(db, task, jump, approved=False)
    return jump


@router.post("/{task_id}/jumps/{jump_id}/approve", response_model=JumpRead)
def approve_jump(
    task_id: int,
    jump_id: int,
    request: Request,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> JumpRead:
    task = task_service.get_task(db, task_id)
    jump = task_service.approve_jump(db, task, user, jump_id)
    audit.record(
        db,
        "task.jump_approved",
        actor_id=user.id,
        target_type="jump",
        target_id=jump.id,
        payload={"task_id": task.id},
        request_id=_request_id(request),
    )
    notifications.notify_jump_decision(db, task, jump, approved=True)
    if task.status == "full":
        notifications.notify_task_full(db, task)
    return jump


@router.post("/{task_id}/jumps/{jump_id}/verdict", response_model=JumpRead)
def rule_jump_verdict(
    task_id: int,
    jump_id: int,
    body: VerdictIn,
    request: Request,
    operator: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> JumpRead:
    """Operator-gated stub verdict: rule a submitted jump and settle it exactly
    once — VERIFIED pays the Jumper (net of commission), REJECTED refunds the
    Launcher. The verdict authority is the operator at launch; the AI criterion
    swaps in here later without touching the settlement engine."""
    task = task_service.get_task(db, task_id)
    jump, settled = verdict_service.rule_jump(db, operator, task, jump_id, body.outcome)
    audit.record(
        db,
        "task.jump_verdict",
        actor_id=operator.id,
        target_type="jump",
        target_id=jump.id,
        payload={
            "task_id": task.id,
            "verdict": body.outcome,
            "outcome": settled.outcome if settled else "held",
        },
        request_id=_request_id(request),
    )
    if settled is None:
        # VERIFIED but held (auto_release=False) — approved, payout pending release.
        notifications.notify_jump_approved_pending(db, task, jump)
    elif settled.outcome == SettlementOutcome.PAYOUT:
        share = Decimal(str(task.you_earn))
        net = share - commission.commission_for(share, task.commission_rate or 0)
        notifications.notify_jump_paid(db, task, jump, net)
    else:
        notifications.notify_proof_rejected(db, task, jump)
    return jump


@router.post("/{task_id}/jumps/{jump_id}/release", response_model=JumpRead)
def release_jump_payment(
    task_id: int,
    jump_id: int,
    request: Request,
    operator: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> JumpRead:
    """Operator-gated: release a HELD payout — settle a VERIFIED jump whose task held
    the payment (auto_release=False) and pay the Jumper. Idempotent per jump."""
    task = task_service.get_task(db, task_id)
    jump, settled = verdict_service.release_jump(db, operator, task, jump_id)
    audit.record(
        db,
        "task.jump_released",
        actor_id=operator.id,
        target_type="jump",
        target_id=jump.id,
        payload={"task_id": task.id},
        request_id=_request_id(request),
    )
    share = Decimal(str(task.you_earn))
    net = share - commission.commission_for(share, task.commission_rate or 0)
    notifications.notify_jump_paid(db, task, jump, net)
    return jump


@router.post("/{task_id}/forfeit", response_model=JumpRead)
def forfeit(
    task_id: int,
    request: Request,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> JumpRead:
    task = task_service.get_task(db, task_id)
    jump = task_service.forfeit_jump(db, task, user)
    audit.record(
        db,
        "task.forfeited",
        actor_id=user.id,
        target_type="jump",
        target_id=jump.id,
        payload={"task_id": task.id},
        request_id=_request_id(request),
    )
    return jump


@router.post("/{task_id}/submit-proof", response_model=JumpRead)
def submit_proof(
    task_id: int,
    body: ProofSubmitRequest,
    request: Request,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> JumpRead:
    task = task_service.get_task(db, task_id)
    jump = proof_service.submit_proof(
        db, task, user, file_path=body.file_path, mime_type=body.mime_type
    )
    audit.record(
        db,
        "task.proof_submitted",
        actor_id=user.id,
        target_type="jump",
        target_id=jump.id,
        payload={"task_id": task.id, "status": jump.status},
        request_id=_request_id(request),
    )
    return jump


@router.post("/{task_id}/submit-proof/upload", response_model=JumpRead)
def submit_proof_upload(
    task_id: int,
    request: Request,
    file: UploadFile = File(...),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> JumpRead:
    """NATIVE proof ingest (launchable-MVP first-pilot path): the bot downloaded
    the recording (bounded by the Telegram cap) and uploaded the BYTES here — no
    self-hosted gateway / shared volume. The size is re-checked server-side. The
    gateway path-reference endpoint above stays for large files when the gateway
    is configured."""
    task = task_service.get_task(db, task_id)
    data = file.file.read()  # sync read off the SpooledTemporaryFile (sync endpoint)
    jump = proof_service.submit_proof_bytes(
        db, task, user, data=data, mime_type=file.content_type
    )
    audit.record(
        db,
        "task.proof_submitted",
        actor_id=user.id,
        target_type="jump",
        target_id=jump.id,
        payload={"task_id": task.id, "status": jump.status, "via": "native"},
        request_id=_request_id(request),
    )
    return jump


@router.post("/{task_id}/cancel", response_model=TaskRead)
def cancel_task(
    task_id: int,
    request: Request,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> TaskRead:
    """Launcher cancels their task — refunds the undrawn escrow remainder (the
    completeness settlement) and marks it cancelled."""
    task = task_service.get_task(db, task_id)
    task = task_service.cancel_task(db, user, task)
    audit.record(
        db,
        "task.cancelled",
        actor_id=user.id,
        target_type="task",
        target_id=task.id,
        payload={"status": task.status},
        request_id=_request_id(request),
    )
    return task


@router.post("/sweep-expired")
def sweep_expired(
    request: Request,
    operator: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    """Operator-gated: close out tasks past their submission deadline, refunding
    undrawn shares. The manual trigger for the completeness sweep until a periodic
    worker runs it."""
    if operator.id not in settings.OPERATOR_USER_IDS:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Operator access required")
    closed = task_service.sweep_expired_tasks(db)
    audit.record(
        db,
        "task.sweep_expired",
        actor_id=operator.id,
        target_type="task",
        target_id=0,
        payload={"closed": len(closed)},
        request_id=_request_id(request),
    )
    return {"closed": len(closed)}
