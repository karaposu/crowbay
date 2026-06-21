# filepath: src/services/settlement.py

"""The settlement engine — move money EXACTLY ONCE when a jump resolves.

The highest-correctness piece of the money loop. On a verdict it draws one
per-jump share out of the task's escrow hold (funded by services.funding) and
either PAYS the Jumper (outcome = payout) or REFUNDS the Launcher (outcome =
refund). Backend-agnostic: `points` and `real_crypto` differ only in the final
outward send (services.settlement_backend); the ledger movement and the
guarantees below are shared.

THREE money-conservation guarantees, each with a concrete mechanism:

1. EXACTLY-ONCE (per jump). A jump settles once — payout OR refund, never both,
   never twice. Mechanism: the Settlement row's UNIQUE(jump_id), inserted in the
   SAME transaction as the payout/refund. A duplicate fails the constraint, which
   rolls the whole transaction (money rows included) back. The app-level check
   below (return the existing settlement) handles the ordinary retry; the
   constraint is the backstop for the concurrent race the check can't see.

2. CONSERVATION (Σ releases ≤ hold). A task's PAYOUT + REFUND draws never exceed
   its ESCROW_HOLD. Mechanism: a derived sum (the ledger's own pattern — no
   stored field) checked under the task row-lock before each draw.

3. ATOMICITY. The payout/commission/refund rows and the Settlement row are one
   transaction — the request boundary commits them together or not at all.

Concurrency: the read-then-write (conservation read, then draw) is serialized by
a row-lock on the task (`with_for_update`) — on Postgres two settlements of the
same task can't interleave. (SQLite ignores the lock; correctness there rests on
the single-writer test setup plus the UNIQUE backstop.)

The verdict→outcome mapping (VERIFIED→payout; REJECTED/FORFEITED/expiry→refund)
is the TRIGGER's job (the operator approve/reject endpoint, not yet built); this
engine takes the outcome as given and is a pure money-mover. Transaction
discipline: never commits.
"""

from decimal import Decimal

from sqlalchemy.orm import Session

from db.models import Jump, Payment, PaymentStatus, PaymentType, Task
from db.models.settlement import Settlement, SettlementOutcome
from services import commission, ledger, system_account
from services.settlement_backend import get_backend

# The ledger types that DRAW against a task's escrow hold (conservation sums
# these). The commission rows are NOT draws — COMMISSION (−, Jumper) +
# COMMISSION_CREDIT (+, system) are a transfer of the platform's cut out of the
# Jumper's already-paid gross, outside the hold.
_DRAW_TYPES = (PaymentType.PAYOUT.value, PaymentType.REFUND.value)


class SettlementError(Exception):
    """A settlement that must not proceed (unknown outcome, or over-release)."""


def released(db: Session, task_id: int, coin: str) -> Decimal:
    """The sum already drawn from a task's hold: Σ(PAYOUT + REFUND), COMPLETED
    rows only. The conservation quantity — reuses the derived-balance pattern
    (sum rows in Python with Decimal; no stored field to drift)."""
    rows = (
        db.query(Payment.amount)
        .filter(
            Payment.task_id == task_id,
            Payment.coin_ticker == coin,
            Payment.payment_type.in_(_DRAW_TYPES),
            Payment.status == PaymentStatus.COMPLETED.value,
        )
        .all()
    )
    total = Decimal(0)
    for (amount,) in rows:
        total += Decimal(amount)
    return total


def settle_jump(
    db: Session,
    jump: Jump,
    outcome: str,
    *,
    coin: str = ledger.POINTS,
) -> Settlement:
    """Settle one jump exactly once. Returns the Settlement — the existing one if
    the jump was already settled (idempotent; no second money movement). Raises
    SettlementError on an unknown outcome or an over-release.

    The caller (trigger) maps the verdict to `outcome` (SettlementOutcome.PAYOUT |
    REFUND) and must call this only on a jump whose verdict is final.
    """
    if outcome not in (SettlementOutcome.PAYOUT, SettlementOutcome.REFUND):
        raise SettlementError(f"unknown settlement outcome: {outcome!r}")

    # Row-lock the task: serialize concurrent settlements drawing on the same hold
    # so the conservation check below sees a stable Σ-released (Postgres; the lock
    # is a no-op on SQLite).
    task = db.query(Task).filter(Task.id == jump.task_id).with_for_update().one()

    # Idempotent retry: an already-settled jump returns its settlement unchanged.
    # (UNIQUE(jump_id) backstops the race where two callers both pass this check;
    # one insert wins, the other's whole transaction rolls back.)
    existing = db.query(Settlement).filter(Settlement.jump_id == jump.id).one_or_none()
    if existing is not None:
        return existing

    share = Decimal(str(task.you_earn))  # per-Jumper share; str() — you_earn is Float
    hold = share * task.num_jumpers
    already = released(db, task.id, coin)
    if already + share > hold:
        raise SettlementError(
            f"over-release: task {task.id} hold {hold} would be exceeded by drawing "
            f"{share} (already released {already})"
        )

    if outcome == SettlementOutcome.PAYOUT:
        # Gross payout to the Jumper, then the off-the-top commission deduction.
        target = ledger.record_payment(
            db,
            user_id=jump.jumper_id,
            coin_ticker=coin,
            amount=share,
            payment_type=PaymentType.PAYOUT,
            task_id=task.id,
        )
        comm = commission.commission_for(share, Decimal(str(task.commission_rate or 0)))
        if comm > 0:
            # The commission is a TRANSFER from the Jumper to the platform's reserved
            # system account: COMMISSION (−comm, Jumper) + COMMISSION_CREDIT (+comm,
            # system) net zero, so the platform's revenue is a real account balance.
            ledger.record_payment(
                db,
                user_id=jump.jumper_id,
                coin_ticker=coin,
                amount=comm,
                payment_type=PaymentType.COMMISSION,
                task_id=task.id,
            )
            ledger.record_payment(
                db,
                user_id=system_account.system_user(db).id,
                coin_ticker=coin,
                amount=comm,
                payment_type=PaymentType.COMMISSION_CREDIT,
                task_id=task.id,
            )
    else:  # SettlementOutcome.REFUND — the share goes back to the Launcher.
        target = ledger.record_payment(
            db,
            user_id=task.owner_id,
            coin_ticker=coin,
            amount=share,
            payment_type=PaymentType.REFUND,
            task_id=task.id,
        )

    # The exactly-once anchor, in the same transaction as the money rows. flush()
    # fires the UNIQUE(jump_id) check now (not at commit), so a duplicate surfaces
    # here and rolls the money rows back with it.
    settlement = Settlement(jump_id=jump.id, task_id=task.id, outcome=outcome)
    db.add(settlement)
    db.flush()

    # The outward send (no-op for points; the TON rail for real_crypto). None when
    # settlement is "off". Inline for step 1 — points never fails; the async-outbox
    # split (record now; send + reconcile later) lands with the crypto rail.
    backend = get_backend()
    if backend is not None:
        backend.send(target)

    return settlement


def close_out(db: Session, task: Task, *, coin: str = ledger.POINTS) -> Payment | None:
    """Refund a task's UNDRAWN escrow remainder (hold − released) to the Launcher.

    The completeness settlement: every share a task held is eventually drawn (paid
    to a Jumper) or refunded, so no money is stranded. Called when a task ends with
    shares unfilled or incomplete — on cancel, and (via the expiry sweep) at the
    submission deadline. Returns the REFUND row, or None when nothing is left.

    Exactly-once by CONSERVATION, not a unique key: the amount IS the derived
    remainder, computed under the task row-lock. A second call sees released == hold
    → remainder 0 → no-op, so it cannot over-refund even if a caller's status guard
    is bypassed (the row-lock serializes the read-then-write). Never commits.
    """
    locked = db.query(Task).filter(Task.id == task.id).with_for_update().one()
    hold = Decimal(str(locked.you_earn)) * locked.num_jumpers
    remainder = hold - released(db, locked.id, coin)
    if remainder <= 0:
        return None
    refund = ledger.record_payment(
        db,
        user_id=locked.owner_id,
        coin_ticker=coin,
        amount=remainder,
        payment_type=PaymentType.REFUND,
        task_id=locked.id,
    )
    backend = get_backend()
    if backend is not None:
        backend.send(refund)
    return refund
