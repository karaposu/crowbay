# filepath: src/tests/test_release.py

"""Configurable payment-release wiring (G1, Task.auto_release): a VERIFIED verdict
either pays the Jumper immediately (auto_release=True, default) or HOLDS the payout
until an operator release (auto_release=False). Reject always refunds immediately."""

from decimal import Decimal

import pytest
from fastapi import HTTPException

from config import settings
from db.base import utcnow
from db.models import JumpStatus, User
from db.models.settlement import Settlement
from schemas.task import TaskCreate
from services import admin, ledger, verdict
from services import tasks as task_service


def _user(db, email):
    u = User(email=email, password_hash="x")
    db.add(u)
    db.flush()
    return u


def _taskcreate(*, auto_release=True, you_earn=10.0, num_jumpers=1):
    return TaskCreate(
        desc="record the thing",
        total_budget=you_earn * num_jumpers,
        you_earn=you_earn,
        num_jumpers=num_jumpers,
        auto_release=auto_release,
    )


def _submitted_jump(db, owner, jumper, *, auto_release=True, you_earn=10.0):
    task = task_service.launch_task(
        db, owner, _taskcreate(auto_release=auto_release, you_earn=you_earn)
    )
    jump = task_service.jump_on_task(db, task, jumper)
    jump.status = JumpStatus.SUBMITTED.value
    jump.submitted_at = utcnow()
    db.flush()
    return task, jump


def _settlement(db, jump_id):
    return db.query(Settlement).filter(Settlement.jump_id == jump_id).one_or_none()


@pytest.fixture()
def points(monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "points")
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0")


@pytest.fixture()
def operator(db_session, monkeypatch):
    op = _user(db_session, "relop@example.com")
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op.id])
    return op


# --- the two release modes ---------------------------------------------------

def test_auto_release_pays_on_verdict(db_session, points, operator):
    owner = _user(db_session, "ao@example.com")
    jumper = _user(db_session, "aj@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, auto_release=True)

    j, settled = verdict.rule_jump(db_session, operator, task, jump.id, "verified")
    assert j.status == JumpStatus.VERIFIED.value
    assert settled is not None  # paid immediately
    assert ledger.balance(db_session, jumper.id, ledger.POINTS) == Decimal(10)


def test_hold_does_not_pay_until_release(db_session, points, operator):
    owner = _user(db_session, "ho@example.com")
    jumper = _user(db_session, "hj@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, auto_release=False)

    j, settled = verdict.rule_jump(db_session, operator, task, jump.id, "verified")
    # approved but HELD: verified, no settlement, jumper unpaid, owner's hold intact.
    assert j.status == JumpStatus.VERIFIED.value
    assert settled is None
    assert _settlement(db_session, jump.id) is None
    assert ledger.balance(db_session, jumper.id, ledger.POINTS) == Decimal(0)
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(90)  # 100 − 10 hold

    j2, settled2 = verdict.release_jump(db_session, operator, task, jump.id)
    assert settled2 is not None
    assert ledger.balance(db_session, jumper.id, ledger.POINTS) == Decimal(10)  # released


def test_reject_refunds_regardless_of_hold(db_session, points, operator):
    owner = _user(db_session, "ro@example.com")
    jumper = _user(db_session, "rj@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, auto_release=False)

    _, settled = verdict.rule_jump(db_session, operator, task, jump.id, "rejected")
    assert settled is not None  # a refund is never held
    assert ledger.balance(db_session, owner.id, ledger.POINTS) == Decimal(100)  # hold refunded


# --- the release worklist -----------------------------------------------------

def test_release_worklist_lists_held_then_clears(db_session, points, operator):
    owner = _user(db_session, "wo@example.com")
    jumper = _user(db_session, "wj@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, auto_release=False)
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")  # held

    rows, total = admin.release_worklist(db_session)
    assert total == 1
    assert rows[0].jump_id == jump.id
    assert rows[0].you_earn == 10.0

    verdict.release_jump(db_session, operator, task, jump.id)
    _, total_after = admin.release_worklist(db_session)
    assert total_after == 0  # released → settled → leaves the queue


def test_auto_released_jump_is_not_in_release_worklist(db_session, points, operator):
    owner = _user(db_session, "x2o@example.com")
    jumper = _user(db_session, "x2j@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, auto_release=True)
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")  # paid now
    _, total = admin.release_worklist(db_session)
    assert total == 0  # auto-released → already settled → not awaiting release


# --- guards + idempotency -----------------------------------------------------

def test_release_requires_operator(db_session, points, operator):
    owner = _user(db_session, "go@example.com")
    jumper = _user(db_session, "gj@example.com")
    nonop = _user(db_session, "gn@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, auto_release=False)
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")
    with pytest.raises(HTTPException) as ei:
        verdict.release_jump(db_session, nonop, task, jump.id)
    assert ei.value.status_code == 403


def test_release_rejects_non_verified(db_session, points, operator):
    owner = _user(db_session, "no@example.com")
    jumper = _user(db_session, "nj@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, auto_release=False)
    # still SUBMITTED — not verified yet.
    with pytest.raises(HTTPException) as ei:
        verdict.release_jump(db_session, operator, task, jump.id)
    assert ei.value.status_code == 409


def test_release_is_idempotent(db_session, points, operator):
    owner = _user(db_session, "io@example.com")
    jumper = _user(db_session, "ij@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, auto_release=False)
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")
    verdict.release_jump(db_session, operator, task, jump.id)
    verdict.release_jump(db_session, operator, task, jump.id)  # double-click
    assert ledger.balance(db_session, jumper.id, ledger.POINTS) == Decimal(10)  # paid once


# --- the release endpoint (API gate) -----------------------------------------

def test_release_endpoint_flow(client, register, db_session, monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "points")
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0")
    op_h, _ = register("apirelop@example.com")
    op = db_session.query(User).filter_by(email="apirelop@example.com").one()
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op.id])
    owner = _user(db_session, "apirelown@example.com")
    jumper = _user(db_session, "apireljmp@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, auto_release=False)
    verdict.rule_jump(db_session, op, task, jump.id, "verified")  # held
    db_session.commit()

    url = f"/tasks/{task.id}/jumps/{jump.id}/release"
    nonop_h, _ = register("apirelnon@example.com")
    assert client.post(url, headers=nonop_h).status_code == 403  # not an operator
    r = client.post(url, headers=op_h)
    assert r.status_code == 200, r.text
    assert r.json()["status"] == "verified"
