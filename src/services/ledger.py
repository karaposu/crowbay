# filepath: src/services/ledger.py

"""The shared money ledger (launchable-MVP step 1).

A balance is DERIVED from the Payment rows — there is no stored balance field.
The same primitive serves every coin: the throwaway `points` test currency
(coin_ticker="POINTS") and, later, real crypto (TON/USDT). Only COMPLETED rows
count toward a balance; PENDING/FAILED rows do not.

This is the spine the rest of the money loop hangs off. Escrow-hold (step 2)
and payout/refund + the exactly-once gate (step 4) build on `record_payment`;
step 1 ships only `credit` + the derived `balance` read, exercised on points.

Transaction discipline: these primitives never commit — the request boundary
(`db.deps.get_db`) owns the commit. Money mutations that read-then-write under
contention (settlement's exactly-once release, step 4) must take a row lock
(`with_for_update`); the step-1 primitives here have no contended mutation yet.
"""

from decimal import Decimal

from sqlalchemy.orm import Session

from db.models import Payment, PaymentStatus, PaymentType

POINTS = "POINTS"  # the coin_ticker for the throwaway test currency

# The sign each ledger row contributes to a user's balance.
_SIGN: dict[str, int] = {
    PaymentType.DEPOSIT.value: +1,
    PaymentType.PAYOUT.value: +1,
    PaymentType.WITHDRAWAL.value: -1,
    PaymentType.ESCROW_HOLD.value: -1,
    PaymentType.COMMISSION.value: -1,
    PaymentType.COMMISSION_CREDIT.value: +1,  # the system account's receipt of commission
    PaymentType.REFUND.value: +1,
}


def record_payment(
    db: Session,
    *,
    user_id: int,
    coin_ticker: str,
    amount: Decimal,
    payment_type: PaymentType,
    task_id: int | None = None,
    tx_ref: str | None = None,
    status: PaymentStatus = PaymentStatus.COMPLETED,
) -> Payment:
    """Append one ledger row and return it. The ledger is append-only — a
    balance is derived from rows, never mutated in place. `amount` should be a
    Decimal / int / str (never a float, to avoid carrying float rounding in)."""
    payment = Payment(
        user_id=user_id,
        task_id=task_id,
        payment_type=payment_type.value,
        coin_ticker=coin_ticker,
        amount=Decimal(amount),
        status=status.value,
        tx_ref=tx_ref,
    )
    db.add(payment)
    db.flush()
    return payment


def credit(
    db: Session,
    user_id: int,
    coin_ticker: str,
    amount: Decimal,
    *,
    task_id: int | None = None,
    tx_ref: str | None = None,
) -> Payment:
    """Credit a user (a COMPLETED DEPOSIT row). On `points` this is the
    test-currency faucet; the same call records a real deposit on a crypto coin."""
    return record_payment(
        db,
        user_id=user_id,
        coin_ticker=coin_ticker,
        amount=amount,
        payment_type=PaymentType.DEPOSIT,
        task_id=task_id,
        tx_ref=tx_ref,
    )


def balance(db: Session, user_id: int, coin_ticker: str) -> Decimal:
    """A user's derived balance for one coin: the signed sum of COMPLETED ledger
    rows. Summed in Python with Decimal so the result is exact and independent
    of the SQL dialect's SUM semantics."""
    rows = (
        db.query(Payment.payment_type, Payment.amount)
        .filter(
            Payment.user_id == user_id,
            Payment.coin_ticker == coin_ticker,
            Payment.status == PaymentStatus.COMPLETED.value,
        )
        .all()
    )
    total = Decimal(0)
    for payment_type, amount in rows:
        total += _SIGN.get(payment_type, 0) * Decimal(amount)
    return total
