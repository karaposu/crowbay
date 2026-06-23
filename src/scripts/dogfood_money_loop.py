"""Dogfood the money loop end-to-end on POINTS, through the real HTTP API.

Proves the WIRED-NOT-RUN money loop actually RUNS live: faucet -> fund -> claim
-> submit -> verdict -> settle, with correct exactly-once balances + commission,
across BOTH the payout (verified) and refund (rejected) paths.

It drives the real FastAPI app through its real routes (the same code a live
`make run` server runs), against a THROWAWAY sqlite DB — so it never touches the
dev DB. The only shortcut is marking a jump SUBMITTED by a direct DB write: the
proof-capture file-flow is the separate M1 edge we're deferring, not the money math.

Run from src/:   python scripts/dogfood_money_loop.py
"""

import os
import sys
import tempfile

# src/ on the import path + a throwaway DB, BEFORE importing the app (Settings +
# the engine read env at import time — mirrors tests/conftest.py).
_SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _SRC)
_TMP = tempfile.mkdtemp(prefix="cj_dogfood_")
os.environ["DATABASE_URL"] = f"sqlite:///{_TMP}/dogfood.db"
os.environ.setdefault("SECRET_KEY", "dogfood-secret-not-for-production-00000000")
os.environ.setdefault("BOT_BRIDGE_SECRET", "dogfood-bridge-secret")

from decimal import Decimal  # noqa: E402

from fastapi.testclient import TestClient  # noqa: E402

import db.models  # noqa: F401, E402  (register tables on Base.metadata)
from app import app  # noqa: E402
from config import settings  # noqa: E402
from db.base import Base, utcnow  # noqa: E402
from db.engine import SessionLocal, engine  # noqa: E402
from db.models import Jump, JumpStatus, Payment, User  # noqa: E402

Base.metadata.create_all(engine)

# --- turn the loop ON in-process (the .env does the same for a live server) ----
settings.SETTLEMENT_BACKEND = "points"
settings.COMMISSION_RATE = "0.1"  # 10% off-the-top, to show the commission split

client = TestClient(app)

GREEN, DIM, BOLD, RESET = "\033[32m", "\033[2m", "\033[1m", "\033[0m"


def step(msg):
    print(f"\n{BOLD}▶ {msg}{RESET}")


def ok(msg):
    print(f"  {GREEN}✓{RESET} {msg}")


def reg(email):
    r = client.post("/auth/register", json={"email": email, "password": "password1234"})
    assert r.status_code == 201, r.text
    return {"Authorization": f"Bearer {r.json()['access_token']}"}


def bal(headers) -> Decimal:
    r = client.get("/wallet/balance", headers=headers)
    assert r.status_code == 200, r.text
    return Decimal(str(r.json()["balance"]))


def user_id(email) -> int:
    s = SessionLocal()
    uid = s.query(User).filter_by(email=email).one().id
    s.close()
    return uid


def mark_submitted(jid):
    """The proof-capture file-flow is the deferred M1 edge; mark SUBMITTED directly."""
    s = SessionLocal()
    j = s.get(Jump, jid)
    j.status = JumpStatus.SUBMITTED.value
    j.submitted_at = utcnow()
    s.commit()
    s.close()


def fund_and_run(launcher_h, jumper_h, op_h, *, outcome):
    """One full task: launch funded -> jump -> submit -> operator verdict."""
    r = client.post(
        "/tasks",
        headers=launcher_h,
        json={"desc": "record a short clip", "total_budget": 10, "you_earn": 10, "num_jumpers": 1},
    )
    assert r.status_code == 201, r.text
    tid = r.json()["id"]
    ok(f"task #{tid} launched + funded (10 held in escrow) — launcher balance now {bal(launcher_h)}")

    r = client.post(f"/tasks/{tid}/jump", headers=jumper_h)
    assert r.status_code == 201, r.text
    jid = r.json()["id"]
    ok(f"jumper claimed task #{tid} -> jump #{jid} ({r.json()['status']})")

    mark_submitted(jid)
    ok(f"jump #{jid} marked SUBMITTED (proof-capture deferred — the file-flow edge)")

    r = client.post(f"/tasks/{tid}/jumps/{jid}/verdict", headers=op_h, json={"outcome": outcome})
    assert r.status_code == 200, r.text
    ok(f"operator ruled '{outcome}' -> jump status '{r.json()['status']}', money settled")
    return tid, jid


def print_ledger():
    s = SessionLocal()
    rows = s.query(Payment).order_by(Payment.id).all()
    emails = {u.id: u.email.split("@")[0] for u in s.query(User).all()}
    print(f"\n{DIM}  ── the ledger (double-entry; the points loop's source of truth) ──{RESET}")
    for p in rows:
        who = emails.get(p.user_id, p.user_id)
        amt = f"{p.amount:+}"
        print(f"{DIM}    {p.id:>2}  {who:<18} {str(p.payment_type):<22} {amt:>8} {p.coin_ticker}{RESET}")
    s.close()


def main():
    print(f"{BOLD}=== Crowdjump money-loop dogfood (points) ==={RESET}")
    print(f"{DIM}SETTLEMENT_BACKEND={settings.SETTLEMENT_BACKEND}  "
          f"COMMISSION_RATE={settings.COMMISSION_RATE}  (throwaway DB){RESET}")

    step("Create the three actors (operator, launcher, jumper)")
    op_h = reg("dogfood-op@example.com")
    launcher_h = reg("dogfood-launcher@example.com")
    jumper_h = reg("dogfood-jumper@example.com")
    op_id = user_id("dogfood-op@example.com")
    settings.OPERATOR_USER_IDS = [op_id]  # the .env does this with [6] for a live server
    ok(f"operator is user #{op_id} (in OPERATOR_USER_IDS)")

    step("Money-in: operator grants the launcher 100 points (the faucet)")
    launcher_id = user_id("dogfood-launcher@example.com")
    r = client.post("/wallet/faucet", headers=op_h, json={"user_id": launcher_id, "amount": 100})
    assert r.status_code == 200, r.text
    ok(f"launcher funded -> balance {bal(launcher_h)}")

    step("PAYOUT path: a task ruled 'verified' pays the jumper, net of commission")
    fund_and_run(launcher_h, jumper_h, op_h, outcome="verified")
    ok(f"jumper balance now {bal(jumper_h)}  (10 payout − 1 commission = 9)")

    step("REFUND path: a second task ruled 'rejected' refunds the launcher")
    before = bal(launcher_h)
    fund_and_run(launcher_h, jumper_h, op_h, outcome="rejected")
    ok(f"launcher balance {before} -> {bal(launcher_h)}  (10 held then refunded = net 0)")

    # --- the proof: exact balances + conservation --------------------------------
    print_ledger()

    s = SessionLocal()
    system = s.query(User).filter(User.is_system.is_(True)).one_or_none()
    from services import ledger as _ledger
    sys_bal = _ledger.balance(s, system.id, _ledger.POINTS) if system else Decimal(0)
    s.close()

    launcher_bal, jumper_bal = bal(launcher_h), bal(jumper_h)
    step("Result")
    print(f"  launcher : {launcher_bal}")
    print(f"  jumper   : {jumper_bal}")
    print(f"  platform : {sys_bal}  (commission)")
    total = launcher_bal + jumper_bal + sys_bal
    print(f"  ─────────────────────")
    print(f"  total    : {total}  (== 100 minted by the faucet)")

    assert launcher_bal == Decimal(90), launcher_bal
    assert jumper_bal == Decimal(9), jumper_bal
    assert sys_bal == Decimal(1), sys_bal
    assert total == Decimal(100), total
    print(f"\n{GREEN}{BOLD}✓ MONEY LOOP PROVEN LIVE — exactly-once, conserved, both paths.{RESET}")
    print(f"{DIM}  (payout + commission + refund all settled through the real HTTP routes){RESET}")


if __name__ == "__main__":
    main()
