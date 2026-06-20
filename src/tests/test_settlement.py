# filepath: src/tests/test_settlement.py

"""Settlement engine — money-correctness tests.

The headline guarantee is exactly-once: settling a jump twice moves money once.
Around it: conservation (Σ releases ≤ hold), refunds, off-the-top commission, and
a randomized double-entry oracle that asserts the ledger conserves money after an
arbitrary sequence of payouts / refunds / duplicate re-settles.
"""

import random
from decimal import Decimal

import pytest
from sqlalchemy.exc import IntegrityError

from config import settings
from db.models import (
    Jump,
    JumpStatus,
    Payment,
    PaymentType,
    Settlement,
    SettlementOutcome,
    Task,
    User,
)
from services import commission, funding, ledger
from services.funding import FundingError
from services.settlement import SettlementError, released, settle_jump

# --- helpers -----------------------------------------------------------------

def _user(db, email):
    u = User(email=email, password_hash="x")
    db.add(u)
    db.flush()
    return u


def _task(db, owner, you_earn, num_jumpers):
    t = Task(owner_id=owner.id, desc="t", you_earn=you_earn, num_jumpers=num_jumpers)
    db.add(t)
    db.flush()
    return t


def _jump(db, task, jumper):
    j = Jump(task_id=task.id, jumper_id=jumper.id, status=JumpStatus.SUBMITTED.value)
    db.add(j)
    db.flush()
    return j


@pytest.fixture()
def points(monkeypatch):
    """Force the points backend (the no-op outward send) for the engine under test."""
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "points")


# --- funding (the engine's precondition) -------------------------------------

def test_fund_holds_whole_task_and_drops_owner_balance(db_session, monkeypatch):
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0")
    owner = _user(db_session, "owner1@t.local")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = _task(db_session, owner, you_earn=10.0, num_jumpers=3)
    funding.fund_task(db_session, task)
    # hold = 3 × 10 = 30 held; owner balance 100 − 30 = 70.
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(70)
    assert task.commission_rate == Decimal("0")


def test_fund_insufficient_balance_raises(db_session, monkeypatch):
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0")
    owner = _user(db_session, "broke@t.local")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(5))
    task = _task(db_session, owner, you_earn=10.0, num_jumpers=3)  # needs 30
    with pytest.raises(FundingError):
        funding.fund_task(db_session, task)


# --- payout / refund ----------------------------------------------------------

def test_payout_credits_jumper_net_of_commission(db_session, points, monkeypatch):
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0.1")
    owner = _user(db_session, "o@t.local")
    jumper = _user(db_session, "j@t.local")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = _task(db_session, owner, you_earn=10.0, num_jumpers=1)
    funding.fund_task(db_session, task)  # holds 10, stamps rate 0.1
    jump = _jump(db_session, task, jumper)

    settle_jump(db_session, jump, SettlementOutcome.PAYOUT)
    # gross 10, commission 10×0.1 = 1, jumper nets 9.
    assert ledger.balance(db_session, jumper.id, ledger.POINTS) == Decimal(9)
    # owner: 100 − 10 (hold). The payout is drawn from the hold, not the owner again.
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(90)


def test_refund_returns_share_to_owner(db_session, points, monkeypatch):
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0.1")
    owner = _user(db_session, "o2@t.local")
    jumper = _user(db_session, "j2@t.local")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = _task(db_session, owner, you_earn=10.0, num_jumpers=1)
    funding.fund_task(db_session, task)
    jump = _jump(db_session, task, jumper)

    settle_jump(db_session, jump, SettlementOutcome.REFUND)
    # owner gets the 10 share back: 100 − 10 + 10 = 100. jumper untouched.
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(100)
    assert ledger.balance(db_session, jumper.id, ledger.POINTS) == Decimal(0)


# --- exactly-once -------------------------------------------------------------

def test_settle_same_jump_twice_moves_money_once(db_session, points, monkeypatch):
    """The headline guarantee."""
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0")
    owner = _user(db_session, "o3@t.local")
    jumper = _user(db_session, "j3@t.local")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = _task(db_session, owner, you_earn=10.0, num_jumpers=1)
    funding.fund_task(db_session, task)
    jump = _jump(db_session, task, jumper)

    s1 = settle_jump(db_session, jump, SettlementOutcome.PAYOUT)
    s2 = settle_jump(db_session, jump, SettlementOutcome.PAYOUT)  # retry
    assert s1.id == s2.id  # same settlement returned — no second movement
    assert ledger.balance(db_session, jumper.id, ledger.POINTS) == Decimal(10)
    payout_rows = (
        db_session.query(Payment)
        .filter(Payment.payment_type == PaymentType.PAYOUT.value, Payment.task_id == task.id)
        .count()
    )
    assert payout_rows == 1
    assert db_session.query(Settlement).filter(Settlement.jump_id == jump.id).count() == 1


def test_jump_settles_once_payout_blocks_later_refund(db_session, points, monkeypatch):
    """A jump settles ONE way — a refund after a payout (or vice versa) is a no-op."""
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0")
    owner = _user(db_session, "o4@t.local")
    jumper = _user(db_session, "j4@t.local")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = _task(db_session, owner, you_earn=10.0, num_jumpers=1)
    funding.fund_task(db_session, task)
    jump = _jump(db_session, task, jumper)

    settle_jump(db_session, jump, SettlementOutcome.PAYOUT)
    s = settle_jump(db_session, jump, SettlementOutcome.REFUND)  # ignored
    assert s.outcome == SettlementOutcome.PAYOUT
    # No REFUND row: the owner did not also get money back on top of paying out.
    assert (
        db_session.query(Payment)
        .filter(Payment.payment_type == PaymentType.REFUND.value)
        .count()
        == 0
    )
    assert ledger.balance(db_session, jumper.id, ledger.POINTS) == Decimal(10)
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(90)


def test_unique_jump_id_blocks_duplicate_settlement_rows(db_session):
    """The database-level backstop: UNIQUE(jump_id) rejects a second settlement
    even if the application idempotency check were bypassed."""
    owner = _user(db_session, "o5@t.local")
    jumper = _user(db_session, "j5@t.local")
    task = _task(db_session, owner, you_earn=10.0, num_jumpers=1)
    jump = _jump(db_session, task, jumper)
    db_session.add(
        Settlement(jump_id=jump.id, task_id=task.id, outcome=SettlementOutcome.PAYOUT)
    )
    db_session.flush()
    db_session.add(
        Settlement(jump_id=jump.id, task_id=task.id, outcome=SettlementOutcome.REFUND)
    )
    with pytest.raises(IntegrityError):
        db_session.flush()
    db_session.rollback()


# --- conservation + guards ----------------------------------------------------

def test_over_release_raises(db_session, points, monkeypatch):
    """Two jumps on a task funded for one (over-subscribed) — the second draw
    would exceed the hold and is refused."""
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0")
    owner = _user(db_session, "o6@t.local")
    j_a = _user(db_session, "a@t.local")
    j_b = _user(db_session, "b@t.local")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = _task(db_session, owner, you_earn=10.0, num_jumpers=1)  # hold = 10
    funding.fund_task(db_session, task)
    jump_a = _jump(db_session, task, j_a)
    jump_b = _jump(db_session, task, j_b)

    settle_jump(db_session, jump_a, SettlementOutcome.PAYOUT)  # draws 10 of 10
    with pytest.raises(SettlementError):
        settle_jump(db_session, jump_b, SettlementOutcome.PAYOUT)  # would exceed hold
    assert released(db_session, task.id, ledger.POINTS) == Decimal(10)


def test_unknown_outcome_raises(db_session, points):
    owner = _user(db_session, "o7@t.local")
    jumper = _user(db_session, "j7@t.local")
    task = _task(db_session, owner, you_earn=10.0, num_jumpers=1)
    jump = _jump(db_session, task, jumper)
    with pytest.raises(SettlementError):
        settle_jump(db_session, jump, "banana")


# --- commission ---------------------------------------------------------------

def test_no_commission_row_when_rate_zero(db_session, points, monkeypatch):
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0")
    owner = _user(db_session, "o8@t.local")
    jumper = _user(db_session, "j8@t.local")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = _task(db_session, owner, you_earn=10.0, num_jumpers=1)
    funding.fund_task(db_session, task)
    jump = _jump(db_session, task, jumper)
    settle_jump(db_session, jump, SettlementOutcome.PAYOUT)
    assert (
        db_session.query(Payment)
        .filter(Payment.payment_type == PaymentType.COMMISSION.value)
        .count()
        == 0
    )
    assert ledger.balance(db_session, jumper.id, ledger.POINTS) == Decimal(10)


def test_commission_uses_rate_stamped_at_funding(db_session, points, monkeypatch):
    """A rate change after funding must NOT alter an in-flight task."""
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0.1")
    owner = _user(db_session, "o9@t.local")
    jumper = _user(db_session, "j9@t.local")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = _task(db_session, owner, you_earn=10.0, num_jumpers=1)
    funding.fund_task(db_session, task)  # stamps 0.1
    jump = _jump(db_session, task, jumper)
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0.5")  # changes AFTER funding
    settle_jump(db_session, jump, SettlementOutcome.PAYOUT)
    # commission still 10×0.1 = 1 → jumper nets 9 (not 10×0.5 → 5).
    assert ledger.balance(db_session, jumper.id, ledger.POINTS) == Decimal(9)


def test_commission_for_basic():
    assert commission.commission_for(Decimal(10), Decimal("0.1")) == Decimal("1")
    assert commission.commission_for(Decimal(10), Decimal(0)) == Decimal(0)
    assert commission.commission_for(Decimal(10), Decimal("-0.1")) == Decimal(0)


def test_commission_for_never_carries_float():
    # 0.1 as a raw float is 0.1000000000000000055…; str() coercion keeps it exact.
    assert commission.commission_for(Decimal("0.1"), 0.1) == Decimal("0.01")


# --- the double-entry oracle --------------------------------------------------

def test_double_entry_oracle_random_sequence(db_session, points, monkeypatch):
    """After a random sequence of payouts, refunds, and duplicate re-settles across
    several tasks, the ledger conserves money. Universal identity (holds always):

        Σ(user balances) + Σ(commission) + Σ(escrow still held) == Σ(deposits)

    plus: no task over-releases; a fully-settled task released exactly its hold;
    each jump appears in exactly one settlement; each draw row has a settlement.
    """
    rng = random.Random(1234)

    owners = [_user(db_session, f"own{i}@t.local") for i in range(2)]
    jumpers = [_user(db_session, f"jmp{i}@t.local") for i in range(4)]
    deposit = Decimal(1000)
    for o in owners:
        ledger.credit(db_session, o.id, ledger.POINTS, deposit)

    # (you_earn, num_jumpers, rate) — mix of rates including zero.
    specs = [
        (10.0, 1, "0"),
        (7.0, 2, "0.1"),
        (5.0, 3, "0.05"),
    ]
    tasks, jumps = [], []
    jumper_i = 0
    for k, (you_earn, n, rate) in enumerate(specs):
        monkeypatch.setattr(settings, "COMMISSION_RATE", rate)
        t = _task(db_session, owners[k % len(owners)], you_earn, n)
        funding.fund_task(db_session, t)
        tasks.append(t)
        for _ in range(n):
            jmp = _jump(db_session, t, jumpers[jumper_i % len(jumpers)])
            jumps.append((jmp, t))
            jumper_i += 1

    # Independently compute the expected per-user balances from pre-decided outcomes.
    expected = {u.id: Decimal(0) for u in owners + jumpers}
    for o in owners:
        expected[o.id] += deposit
    for t in tasks:
        expected[t.owner_id] -= funding.hold_for(t)  # one hold per task

    outcomes = {}
    for (jmp, t) in jumps:
        outcome = rng.choice([SettlementOutcome.PAYOUT, SettlementOutcome.REFUND])
        outcomes[jmp.id] = outcome
        share = Decimal(str(t.you_earn))
        if outcome == SettlementOutcome.PAYOUT:
            comm = commission.commission_for(share, Decimal(str(t.commission_rate or 0)))
            expected[jmp.jumper_id] += share - comm
        else:
            expected[t.owner_id] += share

    # Build the op stream with random duplicate re-settles, then shuffle and run.
    ops = []
    for (jmp, _t) in jumps:
        ops.append(jmp)
        if rng.random() < 0.4:
            ops.append(jmp)  # a duplicate — must be a no-op
    rng.shuffle(ops)
    for jmp in ops:
        settle_jump(db_session, jmp, outcomes[jmp.id])

    # 1. Per-task conservation: released == hold (all fully settled), never exceeds.
    for t in tasks:
        rel = released(db_session, t.id, ledger.POINTS)
        assert rel == funding.hold_for(t)

    # 2. Exactly-once: one settlement per jump; #draw-rows == #settlements.
    assert db_session.query(Settlement).count() == len(jumps)
    for (jmp, _t) in jumps:
        assert db_session.query(Settlement).filter(Settlement.jump_id == jmp.id).count() == 1
    n_draws = (
        db_session.query(Payment)
        .filter(Payment.payment_type.in_([PaymentType.PAYOUT.value, PaymentType.REFUND.value]))
        .count()
    )
    assert n_draws == len(jumps)

    # 3. Per-user balances match the independent expectation.
    for uid, exp in expected.items():
        assert ledger.balance(db_session, uid, ledger.POINTS) == exp, f"user {uid}"

    # 4. The universal conservation identity.
    def _sum(payment_type):
        rows = (
            db_session.query(Payment.amount)
            .filter(Payment.payment_type == payment_type)
            .all()
        )
        return sum((Decimal(a) for (a,) in rows), Decimal(0))

    sum_balances = sum(
        (ledger.balance(db_session, u.id, ledger.POINTS) for u in owners + jumpers),
        Decimal(0),
    )
    escrow_held = _sum(PaymentType.ESCROW_HOLD.value) - (
        _sum(PaymentType.PAYOUT.value) + _sum(PaymentType.REFUND.value)
    )
    assert escrow_held >= 0
    assert sum_balances + _sum(PaymentType.COMMISSION.value) + escrow_held == _sum(
        PaymentType.DEPOSIT.value
    )
