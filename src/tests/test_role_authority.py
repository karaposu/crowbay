# filepath: src/tests/test_role_authority.py

"""The role-authority backend — EXPAND phase (Phase 1).

The deferred role-authority backend's read-side pivot: User.role + the
ROLE_CAPABILITIES registry + capabilities_for re-sourced from the role (with a
permanent break-glass fallback). The money-path gates are UNTOUCHED (Phase 2 /
MIGRATE cuts them over). Design:
devdocs/inquiries/2026-06-21_21-40__deferred-role-authority-backend/finding.md
"""

from config import settings
from db.models import Role, User
from services import admin, capabilities
from services.capabilities import ROLE_CAPABILITIES, Capability


def _user(db, email, role=None):
    u = User(email=email, password_hash="x", role=role)
    db.add(u)
    db.flush()
    return u


# --- the role->capability registry invariants --------------------------------

def test_admin_holds_the_union_of_all_capabilities():
    """HARD invariant: admin == the union of every role's caps == the full
    vocabulary. admin can never silently lose a capability."""
    union = frozenset().union(*ROLE_CAPABILITIES.values())
    assert ROLE_CAPABILITIES[Role.ADMIN] == union
    assert ROLE_CAPABILITIES[Role.ADMIN] == frozenset(Capability)


def test_no_orphan_capability():
    """SOFT invariant: every capability is granted by >=1 role (no capability that
    no staffer can ever exercise)."""
    granted = frozenset().union(*ROLE_CAPABILITIES.values())
    assert granted == frozenset(Capability), (
        f"orphan capability ungranted by any role: {set(Capability) - granted}"
    )


def test_every_diamond_role_has_an_assignment():
    for role in Role:
        assert role in ROLE_CAPABILITIES, f"role {role} has no capability assignment"


# --- capabilities_for re-sourced from the role -------------------------------

def test_admin_role_gets_all_capabilities(db_session):
    admin_u = _user(db_session, "rauth-admin@example.com", role=Role.ADMIN.value)
    assert capabilities.capabilities_for(admin_u) == frozenset(Capability)


def test_operator_role_gets_money_capabilities(db_session):
    op = _user(db_session, "rauth-op@example.com", role=Role.OPERATOR.value)
    assert capabilities.capabilities_for(op) == frozenset({
        Capability.RELEASE_PAYMENT,
        Capability.RESOLVE_CLARIFIER_DRAFT,
        Capability.VIEW_DASHBOARD,
    })


def test_moderator_role_gets_work_capabilities(db_session):
    mod = _user(db_session, "rauth-mod@example.com", role=Role.MODERATOR.value)
    assert capabilities.capabilities_for(mod) == frozenset({
        Capability.VERIFY_PROOF,
        Capability.EXTRACT_ATTRIBUTE,
        Capability.VIEW_DASHBOARD,
    })


def test_non_staff_user_gets_no_capabilities(db_session):
    member = _user(db_session, "rauth-member@example.com")  # role=None, not an operator
    assert capabilities.capabilities_for(member) == frozenset()
    assert capabilities.is_operator(member) is False


# --- the break-glass fallback (no lockout) -----------------------------------

def test_break_glass_roleless_operator_resolves_to_admin(db_session, monkeypatch):
    """A roled-less user on the OPERATOR_USER_IDS list resolves to admin/all — the
    no-lockout fallback (the founder before/without a backfill)."""
    founder = _user(db_session, "rauth-founder@example.com")  # role=None
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [founder.id])
    assert capabilities.is_operator(founder) is True
    assert capabilities.capabilities_for(founder) == frozenset(Capability)


def test_a_set_role_is_never_overridden_by_the_break_glass(db_session, monkeypatch):
    """Break-glass is additive for role=None; it must NEVER override a SET role
    (else a de-roled ex-admin keeps access via the config — a security hole)."""
    mod = _user(db_session, "rauth-modglass@example.com", role=Role.MODERATOR.value)
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [mod.id])  # also on the flat list
    # the SET role wins — NOT admin/all
    assert capabilities.capabilities_for(mod) == ROLE_CAPABILITIES[Role.MODERATOR]


def test_is_operator_true_for_any_staff_role(db_session):
    """is_operator (the /admin-reads predicate) = has-any-staff-role; require_operator
    passes for any staff role even when NOT on the flat list."""
    mod = _user(db_session, "rauth-modop@example.com", role=Role.MODERATOR.value)
    assert capabilities.is_operator(mod) is True
    admin.require_operator(mod)  # no raise — the /admin reads gate admits any staff role


# --- the backfill (migration step) -------------------------------------------

def test_backfill_sets_admin_for_operator_ids(db_session, monkeypatch):
    founder = _user(db_session, "rauth-bf-founder@example.com")  # role=None
    other = _user(db_session, "rauth-bf-other@example.com")      # role=None, not an operator
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [founder.id])
    n = capabilities.backfill_roles_from_operator_ids(db_session)
    db_session.flush()
    assert n == 1
    assert founder.role == Role.ADMIN.value
    assert other.role is None  # untouched — not an operator


def test_backfill_is_idempotent_and_never_overrides_a_set_role(db_session, monkeypatch):
    mod = _user(db_session, "rauth-bf-mod@example.com", role=Role.MODERATOR.value)
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [mod.id])
    n = capabilities.backfill_roles_from_operator_ids(db_session)
    assert n == 0  # already has a role → not overridden
    assert mod.role == Role.MODERATOR.value
