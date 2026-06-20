# filepath: src/tests/test_money_loop.py

"""The wired money loop: fund-at-launch + the operator verdict trigger + settle.

Service-level tests for the funding hook and the verdict→settlement mapping, plus
one API-level end-to-end run of the whole loop on the points currency.
"""

from datetime import timedelta
from decimal import Decimal

import pytest
from fastapi import HTTPException

from config import settings
from db.base import utcnow
from db.models import (
    Jump,
    JumpStatus,
    Payment,
    PaymentType,
    SettlementOutcome,
    TaskStatus,
    User,
)
from schemas.task import TaskCreate
from services import ledger, settlement, verdict
from services import tasks as task_service

# --- helpers -----------------------------------------------------------------

def _user(db, email):
    u = User(email=email, password_hash="x")
    db.add(u)
    db.flush()
    return u


def _taskcreate(you_earn=10.0, num_jumpers=1, total_budget=None):
    if total_budget is None:
        total_budget = you_earn * num_jumpers
    return TaskCreate(
        desc="record the thing", total_budget=total_budget,
        you_earn=you_earn, num_jumpers=num_jumpers,
    )


def _submitted_jump(db, owner, jumper, *, you_earn=10.0, num_jumpers=1):
    """Launch (funded) → jump (auto-approve) → mark SUBMITTED, the pre-verdict state."""
    task = task_service.launch_task(
        db, owner, _taskcreate(you_earn=you_earn, num_jumpers=num_jumpers)
    )
    jump = task_service.jump_on_task(db, task, jumper)
    jump.status = JumpStatus.SUBMITTED.value
    jump.submitted_at = utcnow()
    db.flush()
    return task, jump


def _bal(client, headers) -> Decimal:
    return Decimal(str(client.get("/wallet/balance", headers=headers).json()["balance"]))


@pytest.fixture()
def points(monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "points")
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0")


@pytest.fixture()
def operator(db_session, monkeypatch):
    op = _user(db_session, "op@example.com")
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op.id])
    return op


# --- fund-at-launch ----------------------------------------------------------

def test_launch_funds_escrow_when_backend_on(db_session, points):
    owner = _user(db_session, "o@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = task_service.launch_task(db_session, owner, _taskcreate(you_earn=10.0, num_jumpers=3))
    # hold = 3 × 10 = 30 → owner balance 70; rate stamped.
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(70)
    assert task.commission_rate is not None
    holds = (
        db_session.query(Payment)
        .filter(Payment.payment_type == PaymentType.ESCROW_HOLD.value, Payment.task_id == task.id)
        .count()
    )
    assert holds == 1


def test_launch_unfunded_when_backend_off(db_session, monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "off")
    owner = _user(db_session, "o2@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = task_service.launch_task(db_session, owner, _taskcreate(you_earn=10.0, num_jumpers=3))
    # today's behaviour: no hold, balance untouched, no commission rate stamped.
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(100)
    assert task.commission_rate is None


def test_launch_insufficient_balance_is_blocked(db_session, points):
    owner = _user(db_session, "broke@example.com")  # no points
    with pytest.raises(HTTPException) as ei:
        task_service.launch_task(db_session, owner, _taskcreate(you_earn=10.0, num_jumpers=3))
    assert ei.value.status_code == 402


# --- the verdict trigger -----------------------------------------------------

def test_verdict_verified_pays_jumper_net_of_commission(db_session, points, operator, monkeypatch):
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0.1")
    owner = _user(db_session, "own@example.com")
    jumper = _user(db_session, "jmp@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, you_earn=10.0, num_jumpers=1)

    j, settled = verdict.rule_jump(db_session, operator, task, jump.id, "verified")
    assert j.status == JumpStatus.VERIFIED.value
    assert settled.outcome == SettlementOutcome.PAYOUT
    # gross 10, commission 1, jumper nets 9; owner stays at 90 (hold consumed).
    assert ledger.balance(db_session, jumper.id, ledger.POINTS) == Decimal(9)
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(90)


def test_verdict_rejected_refunds_owner(db_session, points, operator):
    owner = _user(db_session, "own2@example.com")
    jumper = _user(db_session, "jmp2@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, you_earn=10.0, num_jumpers=1)
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(90)  # held

    j, settled = verdict.rule_jump(db_session, operator, task, jump.id, "rejected")
    assert j.status == JumpStatus.REJECTED.value
    assert settled.outcome == SettlementOutcome.REFUND
    # the share returns to the owner; the jumper gets nothing.
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(100)
    assert ledger.balance(db_session, jumper.id, ledger.POINTS) == Decimal(0)


def test_verdict_requires_operator(db_session, points):
    owner = _user(db_session, "own3@example.com")
    jumper = _user(db_session, "jmp3@example.com")
    notop = _user(db_session, "notop@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper)
    with pytest.raises(HTTPException) as ei:  # OPERATOR_USER_IDS defaults to []
        verdict.rule_jump(db_session, notop, task, jump.id, "verified")
    assert ei.value.status_code == 403


def test_verdict_requires_submitted_jump(db_session, points, operator):
    owner = _user(db_session, "own4@example.com")
    jumper = _user(db_session, "jmp4@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = task_service.launch_task(db_session, owner, _taskcreate())
    jump = task_service.jump_on_task(db_session, task, jumper)  # ACTIVE, not submitted
    with pytest.raises(HTTPException) as ei:
        verdict.rule_jump(db_session, operator, task, jump.id, "verified")
    assert ei.value.status_code == 409


def test_double_verdict_blocked_and_pays_once(db_session, points, operator):
    owner = _user(db_session, "own5@example.com")
    jumper = _user(db_session, "jmp5@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, you_earn=10.0, num_jumpers=1)

    verdict.rule_jump(db_session, operator, task, jump.id, "verified")
    # the jump is no longer SUBMITTED → a second ruling is refused.
    with pytest.raises(HTTPException) as ei:
        verdict.rule_jump(db_session, operator, task, jump.id, "verified")
    assert ei.value.status_code == 409
    # paid exactly once.
    assert ledger.balance(db_session, jumper.id, ledger.POINTS) == Decimal(10)
    payouts = (
        db_session.query(Payment).filter(Payment.payment_type == PaymentType.PAYOUT.value).count()
    )
    assert payouts == 1


# --- the whole loop, through the HTTP API ------------------------------------

def test_end_to_end_money_loop_via_api(client, register, db_session, monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "points")
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0.1")
    op_h, _ = register("eop@example.com")
    launcher_h, _ = register("elaunch@example.com")
    jumper_h, _ = register("ejump@example.com")
    op = db_session.query(User).filter_by(email="eop@example.com").one()
    launcher = db_session.query(User).filter_by(email="elaunch@example.com").one()
    op_id, launcher_id = op.id, launcher.id
    db_session.commit()  # release the read snapshot so later reads see API commits
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op_id])

    # 1. faucet the Launcher 100 points.
    r = client.post("/wallet/faucet", headers=op_h, json={"user_id": launcher_id, "amount": 100})
    assert r.status_code == 200, r.text

    # 2. launch a funded task (you_earn 10 × 1 jumper → holds 10 → balance 90).
    r = client.post(
        "/tasks", headers=launcher_h,
        json={"desc": "record a thing", "total_budget": 10, "you_earn": 10, "num_jumpers": 1},
    )
    assert r.status_code == 201, r.text
    tid = r.json()["id"]
    assert _bal(client, launcher_h) == Decimal(90)

    # 3. a Jumper jumps (auto-approved → ACTIVE).
    r = client.post(f"/tasks/{tid}/jump", headers=jumper_h)
    assert r.status_code == 201, r.text
    jid = r.json()["id"]

    # 4. advance to SUBMITTED (the proof-bytes capture flow is out of scope here).
    db_session.commit()  # fresh snapshot — see the jump the API just committed
    jump = db_session.get(Jump, jid)
    jump.status = JumpStatus.SUBMITTED.value
    jump.submitted_at = utcnow()
    db_session.commit()

    # 5. operator verdict: verified → pays the Jumper net of commission.
    r = client.post(f"/tasks/{tid}/jumps/{jid}/verdict", headers=op_h, json={"outcome": "verified"})
    assert r.status_code == 200, r.text
    assert r.json()["status"] == "verified"

    # 6. money moved end-to-end: Jumper nets 9, Launcher stays at 90 (hold consumed).
    assert _bal(client, jumper_h) == Decimal(9)
    assert _bal(client, launcher_h) == Decimal(90)


# --- completeness: the closeout (refund the undrawn remainder) ----------------

def test_close_out_refunds_full_hold_when_nothing_drawn(db_session, points):
    owner = _user(db_session, "co@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = task_service.launch_task(db_session, owner, _taskcreate(you_earn=10.0, num_jumpers=3))
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(70)  # 30 held
    refund = settlement.close_out(db_session, task)
    assert refund is not None
    # the whole hold comes back — no share was drawn.
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(100)


def test_close_out_refunds_remainder_after_partial_completion(db_session, points, operator):
    owner = _user(db_session, "co2@example.com")
    jumper = _user(db_session, "cj2@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    # a 3-jumper task; one jump completes, two shares go unfilled.
    task = task_service.launch_task(db_session, owner, _taskcreate(you_earn=10.0, num_jumpers=3))
    jump = task_service.jump_on_task(db_session, task, jumper)
    jump.status = JumpStatus.SUBMITTED.value
    jump.submitted_at = utcnow()
    db_session.flush()
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")  # pays 10
    settlement.close_out(db_session, task)  # refunds the 20 remainder
    # owner: 100 − 30 hold + 20 refund = 90; jumper paid 10. conserved.
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(90)
    assert ledger.balance(db_session, jumper.id, ledger.POINTS) == Decimal(10)


def test_close_out_idempotent_by_conservation(db_session, points):
    owner = _user(db_session, "co3@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = task_service.launch_task(db_session, owner, _taskcreate(you_earn=10.0, num_jumpers=2))
    settlement.close_out(db_session, task)
    second = settlement.close_out(db_session, task)  # remainder now 0
    assert second is None
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(100)
    refunds = (
        db_session.query(Payment)
        .filter(Payment.payment_type == PaymentType.REFUND.value, Payment.task_id == task.id)
        .count()
    )
    assert refunds == 1  # refunded once, not twice


def test_close_out_noop_when_fully_drawn(db_session, points, operator):
    owner = _user(db_session, "co4@example.com")
    jumper = _user(db_session, "cj4@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, you_earn=10.0, num_jumpers=1)
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")  # draws the whole hold
    assert settlement.close_out(db_session, task) is None


# --- completeness: cancel ----------------------------------------------------

def test_cancel_refunds_remainder_and_marks_cancelled(db_session, points):
    owner = _user(db_session, "cx@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = task_service.launch_task(db_session, owner, _taskcreate(you_earn=10.0, num_jumpers=2))
    cancelled = task_service.cancel_task(db_session, owner, task)
    assert cancelled.status == TaskStatus.CANCELLED.value
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(100)


def test_cancel_requires_owner(db_session, points):
    owner = _user(db_session, "cx2@example.com")
    other = _user(db_session, "cx2other@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = task_service.launch_task(db_session, owner, _taskcreate(num_jumpers=1))
    with pytest.raises(HTTPException) as ei:
        task_service.cancel_task(db_session, other, task)
    assert ei.value.status_code == 403


def test_cancel_blocked_while_a_jump_awaits_verdict(db_session, points):
    owner = _user(db_session, "cx3@example.com")
    jumper = _user(db_session, "cj3@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, num_jumpers=1)
    with pytest.raises(HTTPException) as ei:
        task_service.cancel_task(db_session, owner, task)
    assert ei.value.status_code == 409
    # money still held; nothing refunded prematurely.
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(90)


def test_cancel_terminal_task_rejected(db_session, points):
    owner = _user(db_session, "cx4@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = task_service.launch_task(db_session, owner, _taskcreate(num_jumpers=1))
    task_service.cancel_task(db_session, owner, task)
    with pytest.raises(HTTPException) as ei:
        task_service.cancel_task(db_session, owner, task)  # already cancelled
    assert ei.value.status_code == 409


def test_cancel_with_settlement_off_just_marks_cancelled(db_session, monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "off")
    owner = _user(db_session, "cx5@example.com")
    task = task_service.launch_task(db_session, owner, _taskcreate(num_jumpers=1))  # unfunded
    cancelled = task_service.cancel_task(db_session, owner, task)
    assert cancelled.status == TaskStatus.CANCELLED.value
    refunds = (
        db_session.query(Payment).filter(Payment.payment_type == PaymentType.REFUND.value).count()
    )
    assert refunds == 0


# --- completeness: the deadline sweep ----------------------------------------

def test_sweep_expired_refunds_and_closes(db_session, points):
    owner = _user(db_session, "sw@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task = task_service.launch_task(db_session, owner, _taskcreate(you_earn=10.0, num_jumpers=2))
    task.submission_deadline = utcnow() - timedelta(hours=1)  # already past
    db_session.flush()
    closed = task_service.sweep_expired_tasks(db_session)
    assert task in closed
    assert task.status == TaskStatus.CANCELLED.value
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(100)


def test_sweep_skips_a_task_awaiting_a_verdict(db_session, points, operator):
    owner = _user(db_session, "sw2@example.com")
    jumper = _user(db_session, "sj2@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, _jump = _submitted_jump(db_session, owner, jumper, num_jumpers=1)
    task.submission_deadline = utcnow() - timedelta(hours=1)
    db_session.flush()
    assert task_service.sweep_expired_tasks(db_session) == []
    assert task.status != TaskStatus.CANCELLED.value
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(90)  # untouched


def test_sweep_ignores_tasks_without_deadline(db_session, points):
    owner = _user(db_session, "sw3@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task_service.launch_task(db_session, owner, _taskcreate(num_jumpers=1))  # no deadline
    assert task_service.sweep_expired_tasks(db_session) == []


# --- completeness: cancel through the HTTP API -------------------------------

def test_cancel_endpoint_refunds_via_api(client, register, db_session, monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "points")
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0")
    op_h, _ = register("xop@example.com")
    launcher_h, _ = register("xlaunch@example.com")
    op = db_session.query(User).filter_by(email="xop@example.com").one()
    launcher = db_session.query(User).filter_by(email="xlaunch@example.com").one()
    op_id, launcher_id = op.id, launcher.id
    db_session.commit()
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op_id])

    client.post("/wallet/faucet", headers=op_h, json={"user_id": launcher_id, "amount": 100})
    r = client.post(
        "/tasks", headers=launcher_h,
        json={"desc": "x", "total_budget": 20, "you_earn": 10, "num_jumpers": 2},
    )
    assert r.status_code == 201, r.text
    tid = r.json()["id"]
    assert _bal(client, launcher_h) == Decimal(80)  # 20 held

    r = client.post(f"/tasks/{tid}/cancel", headers=launcher_h)
    assert r.status_code == 200, r.text
    assert r.json()["status"] == "cancelled"
    assert _bal(client, launcher_h) == Decimal(100)  # remainder refunded
