# filepath: src/services/verdict.py

"""The verdict trigger — rule a submitted jump, then settle it exactly once.

The operator (the stub authority at launch; swappable to the AI criterion later)
rules a SUBMITTED jump VERIFIED or REJECTED. The verdict maps to a settlement
outcome — VERIFIED → payout (the Jumper earns), REJECTED → refund (the Launcher
gets the share back) — and services.settlement moves the money exactly once.

This module is the seam between "did they do the task" (the verdict) and "move the
money" (the engine): it owns the verdict→outcome mapping the engine deliberately
doesn't, plus the jump-status transition. Never commits (the request boundary owns
the commit).
"""

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from config import settings
from db.base import utcnow
from db.models import Jump, JumpStatus, Task, User
from db.models.settlement import Settlement, SettlementOutcome
from services import ledger, settlement

# verdict -> (jump terminal status, settlement outcome)
_VERDICT_MAP = {
    "verified": (JumpStatus.VERIFIED.value, SettlementOutcome.PAYOUT),
    "rejected": (JumpStatus.REJECTED.value, SettlementOutcome.REFUND),
}


def rule_jump(
    db: Session,
    operator: User,
    task: Task,
    jump_id: int,
    verdict: str,
    *,
    coin: str = ledger.POINTS,
) -> tuple[Jump, Settlement | None]:
    """Operator-gated. Rule a SUBMITTED jump, then flip it to its terminal status.

    Settlement timing depends on the task's release-wiring (G1, ``Task.auto_release``):
    - REJECTED → always refund the Launcher now (a refund is never held).
    - VERIFIED + auto_release → pay the Jumper now (the default).
    - VERIFIED + NOT auto_release → flip to VERIFIED but HOLD the payout in escrow;
      the operator releases it later via ``release_jump``. Returns ``settled = None``.

    When it settles, it settles FIRST so a refused settlement (e.g. over-release)
    leaves the jump SUBMITTED and re-rulable. The settlement engine is idempotent per
    jump; a repeat ruling is additionally blocked here by the SUBMITTED guard, so an
    operator double-click can neither double-pay nor flip a settled verdict.
    """
    if operator.id not in settings.OPERATOR_USER_IDS:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Operator access required")
    if verdict not in _VERDICT_MAP:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, f"Unknown verdict: {verdict!r}")
    jump = db.get(Jump, jump_id)
    if jump is None or jump.task_id != task.id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Jump not found")
    if jump.status != JumpStatus.SUBMITTED.value:
        raise HTTPException(status.HTTP_409_CONFLICT, f"Jump is {jump.status}, not submitted")

    new_status, outcome = _VERDICT_MAP[verdict]
    # Settle now on a refund (never held) or when the task auto-releases; otherwise
    # flip to VERIFIED and hold the payout for a separate release.
    settled = None
    if outcome == SettlementOutcome.REFUND or task.auto_release:
        settled = settlement.settle_jump(db, jump, outcome, coin=coin)
    jump.status = new_status
    jump.resolved_at = utcnow()
    db.flush()
    return jump, settled


def release_jump(
    db: Session,
    operator: User,
    task: Task,
    jump_id: int,
    *,
    coin: str = ledger.POINTS,
) -> tuple[Jump, Settlement]:
    """Operator-gated. Release a HELD payout — settle a VERIFIED jump whose task held
    its payment (``auto_release=False``). Pays the Jumper exactly once.

    Idempotent: an already-settled jump returns its existing settlement (the engine is
    keyed exactly-once per jump), so a double-click cannot double-pay. Only a VERIFIED
    jump can be released (a held jump is approved-but-unpaid); other statuses 409.
    """
    if operator.id not in settings.OPERATOR_USER_IDS:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Operator access required")
    jump = db.get(Jump, jump_id)
    if jump is None or jump.task_id != task.id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Jump not found")
    if jump.status != JumpStatus.VERIFIED.value:
        raise HTTPException(status.HTTP_409_CONFLICT, f"Jump is {jump.status}, not verified")

    settled = settlement.settle_jump(db, jump, SettlementOutcome.PAYOUT, coin=coin)
    db.flush()
    return jump, settled
