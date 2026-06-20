# filepath: src/services/funding.py

"""Escrow funding — the settlement engine's precondition (launchable-MVP step 2).

Funding records the per-task ESCROW_HOLD: the Launcher's derived balance drops by
`num_jumpers × you_earn` (the whole task's payout, held). The settlement engine
(services.settlement) later draws each per-jump share back out of this hold as a
PAYOUT (to the Jumper) or a REFUND (to the Launcher). Conservation — Σ(payout +
refund) ≤ hold — is enforced THERE against the hold recorded HERE, so the two
share the hold-accounting: a wrong hold here makes the engine's check wrong.

The commission rate is stamped onto the task here, at funding, so a later change
to COMMISSION_RATE applies only to tasks funded afterward; in-flight tasks settle
under the rate they were funded with.

Transaction discipline: never commits (the request boundary owns the commit).
"""

from decimal import Decimal

from sqlalchemy.orm import Session

from config import settings
from db.models import Payment, PaymentType, Task
from services import ledger


class FundingError(Exception):
    """The Launcher can't fund the task (insufficient balance)."""


def hold_for(task: Task) -> Decimal:
    """The whole-task escrow hold: num_jumpers × per-Jumper you_earn. Decimal via
    str() — you_earn is a Float column, so Decimal(float) would carry imprecision."""
    return Decimal(str(task.you_earn)) * task.num_jumpers


def fund_task(db: Session, task: Task, *, coin: str = ledger.POINTS) -> Payment:
    """Hold the task's full payout in escrow and stamp its commission rate.

    Records one ESCROW_HOLD row (−1) on the owner for num_jumpers × you_earn,
    after checking the owner's derived balance covers it. Idempotency is NOT
    handled here (a task funds once, at launch, by construction); the exactly-once
    guarantee lives in settlement, keyed per jump.
    """
    hold = hold_for(task)
    bal = ledger.balance(db, task.owner_id, coin)
    if bal < hold:
        raise FundingError(
            f"insufficient balance: owner {task.owner_id} has {bal} {coin}, needs {hold}"
        )
    # Stamp the rate this task settles under (off-the-top; see services.commission).
    task.commission_rate = Decimal(str(settings.COMMISSION_RATE))
    db.flush()
    return ledger.record_payment(
        db,
        user_id=task.owner_id,
        coin_ticker=coin,
        amount=hold,
        payment_type=PaymentType.ESCROW_HOLD,
        task_id=task.id,
    )
