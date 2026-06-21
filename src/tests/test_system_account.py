# filepath: src/tests/test_system_account.py

"""The reserved PLATFORM account (G3): commission is a balanced transfer into a real
system account, so the platform's reserve is a real ledger balance (not a derived
Σ COMMISSION) — and that real balance equals the derived solvency reserve."""

from decimal import Decimal

import pytest

from config import settings
from db.base import utcnow
from db.models import JumpStatus, PaymentType, User
from schemas.task import TaskCreate
from services import admin, ledger, system_account, verdict
from services import tasks as task_service


def _user(db, email):
    u = User(email=email, password_hash="x")
    db.add(u)
    db.flush()
    return u


def _submitted_jump(db, owner, jumper, *, you_earn=10.0):
    task = task_service.launch_task(
        db,
        owner,
        TaskCreate(desc="record it", total_budget=you_earn, you_earn=you_earn, num_jumpers=1),
    )
    jump = task_service.jump_on_task(db, task, jumper)
    jump.status = JumpStatus.SUBMITTED.value
    jump.submitted_at = utcnow()
    db.flush()
    return task, jump


@pytest.fixture()
def points(monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "points")
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0")


@pytest.fixture()
def points_commission(monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "points")
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0.1")  # 10%


@pytest.fixture()
def operator(db_session, monkeypatch):
    op = _user(db_session, "sysop@example.com")
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op.id])
    return op


# --- the _SIGN totality invariant (guards the intrinsic-sign landmine) --------

def test_every_payment_type_has_a_ledger_sign():
    """A PaymentType missing from ledger._SIGN would silently contribute 0 to every
    balance + solvency read. This fails loudly the moment one is added without a sign."""
    missing = [t.value for t in PaymentType if t.value not in ledger._SIGN]
    assert not missing, f"PaymentType(s) missing from ledger._SIGN: {missing}"


# --- the system account is a real singleton ----------------------------------

def test_system_user_is_a_singleton(db_session):
    a = system_account.system_user(db_session)
    b = system_account.system_user(db_session)
    assert a.id == b.id  # get-or-create returns the same reserved account
    assert a.is_system is True


# --- commission routes to the system account as a real balance ---------------

def test_commission_routes_to_the_system_account(db_session, points_commission, operator):
    owner = _user(db_session, "sysown@example.com")
    jumper = _user(db_session, "sysjmp@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, you_earn=10.0)
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")  # payout 10, commission 1

    system = system_account.system_user(db_session)
    # the platform's revenue is a REAL account balance, not a derived number.
    assert ledger.balance(db_session, system.id, ledger.POINTS) == Decimal(1)
    # the jumper got the payout net of the commission they paid.
    assert ledger.balance(db_session, jumper.id, ledger.POINTS) == Decimal(9)
    # conservation: nothing created or destroyed.
    assert system_account.reserve(db_session, ledger.POINTS) == Decimal(1)


def test_platform_reserve_is_real_and_equals_the_derived_reserve(
    db_session, points_commission, operator
):
    owner = _user(db_session, "rsown@example.com")
    jumper = _user(db_session, "rsjmp@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, you_earn=10.0)
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")

    pos = next(w for w in admin.system_overview(db_session).wallets if w.coin == ledger.POINTS)
    assert pos.platform_reserve == Decimal(1)  # the system account's real balance
    assert pos.platform_reserve == pos.solvency.reserve  # real == derived (the cross-check)
    assert pos.user_balances == Decimal(99)  # owed to REAL users; the reserve is NOT here
    # the double-entry identity holds with the reserve as a real account position.
    assert pos.user_balances + pos.escrow_held + pos.platform_reserve == Decimal(100)


def test_commission_zero_leaves_an_empty_reserve(db_session, points, operator):
    owner = _user(db_session, "z0own@example.com")
    jumper = _user(db_session, "z0jmp@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, you_earn=10.0)
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")

    assert system_account.reserve(db_session, ledger.POINTS) == Decimal(0)  # no commission → empty


# --- the system account is not a marketplace member --------------------------

def test_system_account_excluded_from_users_list(db_session, points, operator):
    system_account.system_user(db_session)  # ensure it exists
    rows, _total = admin.list_users(db_session)
    emails = {r.email for r in rows}
    assert system_account.SYSTEM_EMAIL not in emails  # the platform isn't a user
