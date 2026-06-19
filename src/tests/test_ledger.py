# filepath: src/tests/test_ledger.py

from decimal import Decimal

import pytest

from db.models import PaymentStatus, PaymentType, User
from services import ledger


@pytest.fixture()
def user(db_session):
    u = User(email="ledger@test.local", password_hash="x")
    db_session.add(u)
    db_session.flush()
    return u


def test_balance_starts_at_zero(db_session, user):
    assert ledger.balance(db_session, user.id, ledger.POINTS) == Decimal(0)


def test_credit_increases_derived_balance(db_session, user):
    ledger.credit(db_session, user.id, ledger.POINTS, Decimal(100))
    assert ledger.balance(db_session, user.id, ledger.POINTS) == Decimal(100)


def test_debit_rows_reduce_balance(db_session, user):
    ledger.credit(db_session, user.id, ledger.POINTS, Decimal(100))
    ledger.record_payment(
        db_session,
        user_id=user.id,
        coin_ticker=ledger.POINTS,
        amount=Decimal(30),
        payment_type=PaymentType.ESCROW_HOLD,
    )
    assert ledger.balance(db_session, user.id, ledger.POINTS) == Decimal(70)


def test_only_completed_rows_count(db_session, user):
    ledger.record_payment(
        db_session,
        user_id=user.id,
        coin_ticker=ledger.POINTS,
        amount=Decimal(50),
        payment_type=PaymentType.DEPOSIT,
        status=PaymentStatus.PENDING,
    )
    assert ledger.balance(db_session, user.id, ledger.POINTS) == Decimal(0)


def test_balance_is_isolated_per_coin(db_session, user):
    ledger.credit(db_session, user.id, ledger.POINTS, Decimal(100))
    ledger.credit(db_session, user.id, "TON", Decimal(5))
    assert ledger.balance(db_session, user.id, ledger.POINTS) == Decimal(100)
    assert ledger.balance(db_session, user.id, "TON") == Decimal(5)


def test_decimal_amount_is_exact(db_session, user):
    # The point of Numeric over Float: fractional amounts add up exactly.
    ledger.credit(db_session, user.id, "TON", Decimal("0.1"))
    ledger.credit(db_session, user.id, "TON", Decimal("0.2"))
    assert ledger.balance(db_session, user.id, "TON") == Decimal("0.3")
