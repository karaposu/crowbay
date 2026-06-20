# filepath: src/tests/test_wallet.py

"""The points faucet + balance read (the money loop's money-in)."""

from decimal import Decimal

from config import settings
from db.models import User


def _bal(client, headers) -> Decimal:
    return Decimal(str(client.get("/wallet/balance", headers=headers).json()["balance"]))


def test_balance_starts_at_zero(client, register):
    headers, _ = register("z@example.com")
    r = client.get("/wallet/balance", headers=headers)
    assert r.status_code == 200, r.text
    assert r.json()["coin"] == "POINTS"
    assert Decimal(str(r.json()["balance"])) == Decimal(0)


def test_operator_faucet_grants_points(client, register, db_session, monkeypatch):
    op_headers, _ = register("op@example.com")
    target_headers, _ = register("target@example.com")
    op = db_session.query(User).filter_by(email="op@example.com").one()
    target = db_session.query(User).filter_by(email="target@example.com").one()
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op.id])

    r = client.post(
        "/wallet/faucet", headers=op_headers, json={"user_id": target.id, "amount": 100}
    )
    assert r.status_code == 200, r.text
    assert Decimal(str(r.json()["balance"])) == Decimal(100)
    # the target sees the granted balance
    assert _bal(client, target_headers) == Decimal(100)


def test_faucet_requires_operator(client, register, db_session, monkeypatch):
    nop_headers, _ = register("nop@example.com")
    target_headers, _ = register("t2@example.com")
    target = db_session.query(User).filter_by(email="t2@example.com").one()
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [])  # nobody is an operator

    r = client.post(
        "/wallet/faucet", headers=nop_headers, json={"user_id": target.id, "amount": 50}
    )
    assert r.status_code == 403
    # nothing was granted
    assert _bal(client, target_headers) == Decimal(0)


def test_faucet_unknown_user_404(client, register, db_session, monkeypatch):
    op_headers, _ = register("op2@example.com")
    op = db_session.query(User).filter_by(email="op2@example.com").one()
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op.id])
    r = client.post("/wallet/faucet", headers=op_headers, json={"user_id": 999999, "amount": 10})
    assert r.status_code == 404


def test_faucet_rejects_non_positive_amount(client, register, db_session, monkeypatch):
    op_headers, _ = register("op3@example.com")
    target = db_session.query(User).filter_by(email="op3@example.com").one()
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [target.id])
    # amount must be > 0 (schema-level gt=0 → 422)
    r = client.post("/wallet/faucet", headers=op_headers, json={"user_id": target.id, "amount": 0})
    assert r.status_code == 422
