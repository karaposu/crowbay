# filepath: src/tests/test_capability_gating.py

"""The capability-rendered gating model (R3).

Pins the shared action->capability contract from
devdocs/inquiries/2026-06-21_17-00__dashboard-ui-design/capability-gating-model.md:
the UI gates every button on `<capability> in /auth/me.capabilities`, naming the
SAME capability the backend gate uses. These tests guard that the contract stays
consistent (no orphan capability, no typo'd name) and that the gating predicate
holds against the real shim, so the UI and the gate can't drift.
"""

from config import settings
from db.models import User
from services import capabilities
from services.capabilities import ACTION_CAPABILITY, Capability


def _user(db, email):
    u = User(email=email, password_hash="x")
    db.add(u)
    db.flush()
    return u


def test_action_capability_values_are_real_capabilities():
    for action, cap in ACTION_CAPABILITY.items():
        assert isinstance(cap, Capability), f"{action!r} maps to a non-Capability {cap!r}"


def test_gating_model_exhausts_the_capability_vocabulary():
    """Every capability must gate SOMETHING — the write actions plus the baseline
    read capability (view_dashboard) exhaust the vocabulary. A capability nothing
    gates on is a dangling name the UI would never render (drift surface)."""
    gated = set(ACTION_CAPABILITY.values()) | {Capability.VIEW_DASHBOARD}
    assert gated == set(Capability), (
        "capability vocabulary and the gating model disagree — orphan(s): "
        f"{set(Capability) - gated}"
    )


def test_operator_satisfies_every_action_gate(db_session, monkeypatch):
    """Founder-all: an operator's capability set enables every action button."""
    op = _user(db_session, "gateop@example.com")
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op.id])
    caps = capabilities.capabilities_for(op)
    for action, required in ACTION_CAPABILITY.items():
        assert required in caps, f"operator missing capability for {action!r}"


def test_non_operator_satisfies_no_action_gate(db_session):
    """Default-deny: a non-operator's set enables no action button."""
    nonop = _user(db_session, "gatenon@example.com")  # not in OPERATOR_USER_IDS
    caps = capabilities.capabilities_for(nonop)
    for action, required in ACTION_CAPABILITY.items():
        assert required not in caps, f"non-operator unexpectedly gated for {action!r}"
