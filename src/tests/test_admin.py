# filepath: src/tests/test_admin.py

"""The Operator's Seat — read-only admin dashboard (State-of-the-World + Worklist)."""

from decimal import Decimal

import pytest
from fastapi import HTTPException

from config import settings
from db.base import utcnow
from db.models import JumpStatus, User
from db.models.proof import POSTGRES_BYTEA, Proof
from db.models.verification import ProofType, UserProof
from schemas.task import TaskCreate
from services import admin, blobstore, ledger, verdict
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
    task = task_service.launch_task(
        db, owner, _taskcreate(you_earn=you_earn, num_jumpers=num_jumpers)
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
def operator(db_session, monkeypatch):
    op = _user(db_session, "op@example.com")
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op.id])
    return op


# --- State-of-the-World: money positions -------------------------------------

def test_overview_money_positions_satisfy_the_double_entry_identity(db_session, points, operator):
    owner = _user(db_session, "own@example.com")
    jumper = _user(db_session, "jmp@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))  # deposit 100
    # 3-jumper task → hold 30; one jump completes → payout 10 (commission 0).
    task = task_service.launch_task(db_session, owner, _taskcreate(you_earn=10.0, num_jumpers=3))
    jump = task_service.jump_on_task(db_session, task, jumper)
    jump.status = JumpStatus.SUBMITTED.value
    jump.submitted_at = utcnow()
    db_session.flush()
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")

    ov = admin.system_overview(db_session)
    pos = next(w for w in ov.wallets if w.coin == ledger.POINTS)
    assert pos.deposited == Decimal(100)
    assert pos.withdrawn == Decimal(0)
    assert pos.escrow_held == Decimal(20)  # held 30 − drawn 10
    assert pos.platform_reserve == Decimal(0)
    assert pos.user_balances == Decimal(80)  # owner 70 + jumper 10
    # the double-entry identity: balances + escrow + revenue == deposited − withdrawn.
    assert pos.user_balances + pos.escrow_held + pos.platform_reserve == Decimal(100)
    # solvency (commission 0): assets == liabilities → reserve 0, solvent.
    assert pos.solvency.assets == Decimal(100)  # deposited − withdrawn
    assert pos.solvency.liabilities == Decimal(100)  # balances 80 + escrow 20
    assert pos.solvency.reserve == Decimal(0)
    assert pos.solvency.solvent is True


def test_overview_solvency_reserve_is_the_commission_buffer(
    db_session, points, operator, monkeypatch
):
    """With commission, the reserve = accumulated commission and liabilities
    EXCLUDE it — the platform's cut is its buffer, not money owed to users."""
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0.1")  # 10% off-the-top
    owner = _user(db_session, "owns@example.com")
    jumper = _user(db_session, "jmps@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, you_earn=10.0, num_jumpers=1)
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")  # payout 10, commission 1

    pos = next(w for w in admin.system_overview(db_session).wallets if w.coin == ledger.POINTS)
    assert pos.platform_reserve == Decimal(1)
    assert pos.user_balances == Decimal(99)  # owner 90 + jumper 9 (10 − 1 commission)
    assert pos.escrow_held == Decimal(0)  # the whole 10 hold was drawn by the payout
    assert pos.solvency.assets == Decimal(100)
    assert pos.solvency.liabilities == Decimal(99)  # owed to users — NOT the commission
    assert pos.solvency.reserve == pos.platform_reserve == Decimal(1)
    assert pos.solvency.solvent is True


def test_overview_busyness_counts(db_session, points, operator):
    owner = _user(db_session, "own2@example.com")
    j1 = _user(db_session, "j1@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    # one task with a SUBMITTED jump awaiting a verdict.
    _submitted_jump(db_session, owner, j1, num_jumpers=1)

    ov = admin.system_overview(db_session)
    assert ov.busyness.pending_verdicts == 1
    assert ov.busyness.full_tasks == 1  # 1-jumper task with its slot taken → FULL
    assert ov.busyness.pending_extractions == 0


# --- State-of-the-World: users -----------------------------------------------

def test_list_users_aggregates(db_session, points, operator):
    owner = _user(db_session, "own3@example.com")
    jumper = _user(db_session, "jmp3@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, you_earn=10.0, num_jumpers=1)
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")

    rows, total = admin.list_users(db_session)
    by_id = {r.id: r for r in rows}
    # jumper: earned 10, balance 10, 1 task done, 0 launched.
    assert by_id[jumper.id].earned == Decimal(10)
    assert by_id[jumper.id].balance == Decimal(10)
    assert by_id[jumper.id].tasks_done == 1
    assert by_id[jumper.id].tasks_launched == 0
    # owner: earned 0, balance 90 (100 − 10 paid out of the hold), 0 done, 1 launched.
    assert by_id[owner.id].earned == Decimal(0)
    assert by_id[owner.id].balance == Decimal(90)
    assert by_id[owner.id].tasks_launched == 1
    assert total >= 3  # owner + jumper + operator


# --- Worklist ----------------------------------------------------------------

def test_verdict_worklist_lists_submitted_jumps(db_session, points, operator):
    owner = _user(db_session, "own4@example.com")
    jumper = _user(db_session, "jmp4@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, num_jumpers=1)

    rows, total = admin.verdict_worklist(db_session)
    assert total == 1
    assert rows[0].jump_id == jump.id
    assert rows[0].task_id == task.id
    assert rows[0].task_desc == task.desc
    # after a verdict, it leaves the queue.
    verdict.rule_jump(db_session, operator, task, jump.id, "verified")
    _, total_after = admin.verdict_worklist(db_session)
    assert total_after == 0


def test_extraction_worklist_groups_uploaded_proofs_by_user(db_session, points, operator):
    user = _user(db_session, "kyc@example.com")
    pt = ProofType(
        proof_name="government_id_photo", proof_category="document",
        description="x", file_requirements={}, extraction_capabilities={},
    )
    db_session.add(pt)
    db_session.flush()
    for _ in range(2):  # two uploaded proofs for one user
        db_session.add(UserProof(
            user_id=user.id, proof_type_id=pt.id, status="uploaded",
            file_hash="deadbeef", uploaded_at=utcnow(),
        ))
    db_session.flush()

    rows, total = admin.extraction_worklist(db_session)
    assert total == 1  # one USER (not two proofs)
    assert rows[0].user_id == user.id
    assert rows[0].pending_proofs == 2
    assert rows[0].email == "kyc@example.com"


# --- Worklist: the evidence to act on (recording + extraction detail) --------

def _proof_for(db, jump, task, *, data=b"REC", mime="video/mp4"):
    locator = blobstore.write(db, data, backend=POSTGRES_BYTEA)
    proof = Proof(
        jump_id=jump.id, task_id=task.id, storage_backend=POSTGRES_BYTEA,
        locator=locator, content_hash="x", byte_size=len(data), mime_type=mime,
        captured_at=utcnow(),
    )
    db.add(proof)
    db.flush()
    return proof


def test_verdict_worklist_surfaces_the_recording(db_session, points, operator):
    owner = _user(db_session, "ow5@example.com")
    jumper = _user(db_session, "jp5@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, num_jumpers=1)
    _proof_for(db_session, jump, task, data=b"RECORDING", mime="video/mp4")

    rows, _ = admin.verdict_worklist(db_session)
    row = next(r for r in rows if r.jump_id == jump.id)
    assert row.proof_id is not None
    assert row.proof_mime_type == "video/mp4"
    assert row.proof_byte_size == len(b"RECORDING")


def test_verdict_worklist_proof_is_none_without_a_recording(db_session, points, operator):
    owner = _user(db_session, "ow6@example.com")
    jumper = _user(db_session, "jp6@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    _, jump = _submitted_jump(db_session, owner, jumper, num_jumpers=1)  # no proof row

    rows, _ = admin.verdict_worklist(db_session)
    row = next(r for r in rows if r.jump_id == jump.id)
    assert row.proof_id is None
    assert row.proof_byte_size is None


def test_verdict_recording_streams_bytes_to_operator(client, register, db_session, monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "points")
    monkeypatch.setattr(settings, "COMMISSION_RATE", "0")
    op_h, _ = register("recop@example.com")
    op = db_session.query(User).filter_by(email="recop@example.com").one()
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op.id])
    owner = _user(db_session, "recown@example.com")
    jumper = _user(db_session, "recjmp@example.com")
    ledger.credit(db_session, owner.id, ledger.POINTS, Decimal(100))
    task, jump = _submitted_jump(db_session, owner, jumper, num_jumpers=1)
    _proof_for(db_session, jump, task, data=b"VIDEOBYTES", mime="video/mp4")
    db_session.commit()

    url = f"/admin/worklist/verdicts/{jump.id}/recording"
    nonop_h, _ = register("recnonop@example.com")
    assert client.get(url, headers=nonop_h).status_code == 403  # not an operator
    r = client.get(url, headers=op_h)
    assert r.status_code == 200, r.text
    assert r.content == b"VIDEOBYTES"
    assert r.headers["content-type"].startswith("video/mp4")
    missing = client.get("/admin/worklist/verdicts/999999/recording", headers=op_h)
    assert missing.status_code == 404  # a jump with no recording


def test_extraction_detail_lists_uploaded_proofs(db_session, points, operator):
    user = _user(db_session, "kyc2@example.com")
    pt = ProofType(
        proof_name="passport", proof_category="document",
        description="x", file_requirements={}, extraction_capabilities={},
    )
    db_session.add(pt)
    db_session.flush()
    db_session.add(UserProof(
        user_id=user.id, proof_type_id=pt.id, status="uploaded",
        file_hash="abc", uploaded_at=utcnow(),
    ))
    db_session.add(UserProof(  # already verified → not pending, must be excluded
        user_id=user.id, proof_type_id=pt.id, status="verified",
        file_hash="def", uploaded_at=utcnow(),
    ))
    db_session.flush()

    proofs = admin.extraction_proofs(db_session, user.id)
    assert len(proofs) == 1  # only the uploaded one
    assert proofs[0].proof_type == "passport"
    assert proofs[0].status == "uploaded"
    assert proofs[0].file_hash == "abc"


# --- the operator gate (service + API) ---------------------------------------

def test_admin_reads_require_operator(db_session, points):
    nonop = _user(db_session, "nonop@example.com")  # not in OPERATOR_USER_IDS (default [])
    with pytest.raises(HTTPException) as ei:
        admin.require_operator(nonop)
    assert ei.value.status_code == 403


def test_admin_overview_api_gate(client, register, db_session, monkeypatch):
    op_h, _ = register("apiop@example.com")
    nonop_h, _ = register("apinonop@example.com")
    op = db_session.query(User).filter_by(email="apiop@example.com").one()
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op.id])

    assert client.get("/admin/overview", headers=nonop_h).status_code == 403
    r = client.get("/admin/overview", headers=op_h)
    assert r.status_code == 200, r.text
    assert "wallets" in r.json() and "busyness" in r.json()
