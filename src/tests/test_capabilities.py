# filepath: src/tests/test_capabilities.py

"""The capability shim + the /auth/me payload — the dashboard-UI keystone.

The UI gates on CAPABILITIES (not role-strings); the session carries them via
/auth/me. Today the source is the flat OPERATOR_USER_IDS gate (operator => all,
else none); these tests pin that contract + the shared-predicate guarantee so
the eventual role-model swap is a source change only.
"""

import pytest
from fastapi import HTTPException

from config import settings
from db.models import User
from services import admin, capabilities
from services.capabilities import Capability


def _user(db, email):
    u = User(email=email, password_hash="x")
    db.add(u)
    db.flush()
    return u


# --- the shim source (unit) --------------------------------------------------

def test_non_operator_has_no_capabilities(db_session):
    u = _user(db_session, "noncap@example.com")  # OPERATOR_USER_IDS defaults to []
    assert capabilities.is_operator(u) is False
    assert capabilities.capabilities_for(u) == frozenset()


def test_operator_holds_every_capability(db_session, monkeypatch):
    u = _user(db_session, "cap@example.com")
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [u.id])
    assert capabilities.is_operator(u) is True
    # founder/all: an operator holds the entire vocabulary today
    assert capabilities.capabilities_for(u) == frozenset(Capability)


def test_capabilities_resource_from_the_flat_gate(db_session, monkeypatch):
    """The shim's SOURCE is OPERATOR_USER_IDS today — swap the list and the
    capability set swaps. This is the seam that re-sources when User.role lands;
    the capability NAMES stay the contract the UI gates on."""
    u = _user(db_session, "swap@example.com")
    assert capabilities.capabilities_for(u) == frozenset()  # not yet an operator
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [u.id])
    assert capabilities.capabilities_for(u) == frozenset(Capability)  # now all


def test_require_operator_shares_the_is_operator_predicate(db_session, monkeypatch):
    """The API gate (services.admin.require_operator) and the UI shim read ONE
    predicate — they can't drift."""
    u = _user(db_session, "gate@example.com")
    assert capabilities.is_operator(u) is False
    with pytest.raises(HTTPException) as ei:
        admin.require_operator(u)
    assert ei.value.status_code == 403

    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [u.id])
    assert capabilities.is_operator(u) is True
    admin.require_operator(u)  # now passes — no raise


# --- the /auth/me payload (API) ----------------------------------------------

def test_me_lists_all_capabilities_for_an_operator(client, register, db_session, monkeypatch):
    h, _ = register("meop@example.com")
    op = db_session.query(User).filter_by(email="meop@example.com").one()
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op.id])

    r = client.get("/auth/me", headers=h)
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["id"] == op.id
    assert body["email"] == "meop@example.com"
    assert body["is_operator"] is True
    assert set(body["capabilities"]) == {c.value for c in Capability}


def test_me_for_a_non_operator_carries_no_capabilities(client, register, db_session):
    h, _ = register("menon@example.com")  # not in OPERATOR_USER_IDS
    r = client.get("/auth/me", headers=h)
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["is_operator"] is False
    assert body["capabilities"] == []


def test_me_requires_authentication(client):
    assert client.get("/auth/me").status_code == 401
