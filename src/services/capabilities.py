# filepath: src/services/capabilities.py

"""The capability shim — the single source the dashboard UI gates on.

The staff dashboard renders from CAPABILITIES, not role-strings: the UI shows
the Release button iff the session carries ``release_payment``, the faucet iff
``add_funds``, and so on — never ``if role == "operator"``. This is the keystone
of the dashboard-UI-design finding
(devdocs/inquiries/2026-06-21_17-00__dashboard-ui-design/finding.md, §5).

Why it matters — the source is swappable, the contract is not:

- ``capabilities_for`` is the SINGLE swap-point (it has exactly one caller, the
  /auth/me endpoint). In EXPAND (the role-authority backend, Phase 1) it re-sources
  from ``User.role`` via ``ROLE_CAPABILITIES``, with the flat ``OPERATOR_USER_IDS``
  list kept as a permanent break-glass fallback (a roled-less operator resolves to
  admin/all — the no-lockout guarantee). The capability NAMES below stay the
  contract, so the UI — which gates on the names — does not change.
- The money-path gates (verdict/wallet/verification/clarifier_drafts/tasks) read
  ``OPERATOR_USER_IDS`` DIRECTLY and are UNAFFECTED by the swap; they cut over to
  ``require_capability`` one at a time in Phase 2 (MIGRATE). Design:
  devdocs/inquiries/2026-06-21_21-40__deferred-role-authority-backend/finding.md

The capability NAMES are grounded in the operator-gated actions that are actually
BUILT today (each maps to a real gated endpoint); the comment groups them by the
roles "diamond" domain they will eventually re-home to. New authorities are added
as the registry grows — one capability per built action.
"""

from enum import Enum

from sqlalchemy.orm import Session

from config import settings
from db.models import Role, User


class Capability(str, Enum):
    """The staff capabilities the session can carry. Each value is the wire
    contract the UI gates on; the grouping is the future role-split."""

    # WORK domain (the future ``moderator`` role)
    VERIFY_PROOF = "verify_proof"            # services.verdict.rule_jump
    EXTRACT_ATTRIBUTE = "extract_attribute"  # services.verification verify/reject

    # MONEY domain (the future ``operator`` role)
    RELEASE_PAYMENT = "release_payment"            # services.verdict.release_jump
    RESOLVE_CLARIFIER_DRAFT = "resolve_clarifier_draft"  # services.clarifier_drafts

    # PLATFORM domain (the future ``admin`` role)
    ADD_FUNDS = "add_funds"  # services.wallet faucet

    # Baseline staff capability — may open the staff console at all (the reads)
    VIEW_DASHBOARD = "view_dashboard"  # services.admin.require_operator


# admin holds every capability — the founder/all set (and the break-glass set).
_ALL: frozenset[Capability] = frozenset(Capability)


# The role->capability registry (EXPAND — the role-authority backend's read source).
# The SISTER of ACTION_CAPABILITY (action->cap): composed, they give the full
# authority chain role -> caps -> actions. In-code (version-controlled, not a
# runtime-editable table) and grounded in the roles "diamond". Invariants (guarded
# by test_role_authority): admin == the union of all (admin never silently loses a
# capability); every capability is granted by >=1 role (no orphan).
ROLE_CAPABILITIES: dict[Role, frozenset[Capability]] = {
    Role.ADMIN: _ALL,  # PLATFORM — every capability (admin == the union)
    Role.OPERATOR: frozenset({  # MONEY
        Capability.RELEASE_PAYMENT,
        Capability.RESOLVE_CLARIFIER_DRAFT,
        Capability.VIEW_DASHBOARD,
    }),
    Role.MODERATOR: frozenset({  # WORK
        Capability.VERIFY_PROOF,
        Capability.EXTRACT_ATTRIBUTE,
        Capability.VIEW_DASHBOARD,
    }),
}


def role_of(user: User) -> Role | None:
    """The user's staff role (None = non-staff). Converts the stored string value
    to the Role enum; the column only ever holds a Role value or NULL."""
    return Role(user.role) if user.role is not None else None


def _in_operator_list(user: User) -> bool:
    """The raw flat break-glass list (settings.OPERATOR_USER_IDS) — the permanent
    config-level emergency admin path. Additive for a roled-less user; it never
    overrides a SET role (capabilities_for checks the role FIRST)."""
    return user.id in settings.OPERATOR_USER_IDS


def is_operator(user: User) -> bool:
    """The "is staff" predicate, re-sourced (EXPAND): has-any-staff-role, ELSE the
    break-glass flat list. The canonical predicate services.admin.require_operator
    shares (the /admin-reads gate) + the /auth/me field. Backward-compat: every
    caller keeps working while the meaning generalizes from "in the flat list" to
    "has a staff role (or break-glass)".

    NOTE: the money-path gates do NOT call this — they read OPERATOR_USER_IDS
    directly and are untouched by EXPAND (they cut over in Phase 2 / MIGRATE).
    """
    return user.role is not None or _in_operator_list(user)


def capabilities_for(user: User) -> frozenset[Capability]:
    """The capability set the session carries — the shim the UI reads via /auth/me.
    THE single swap-point (one caller: /auth/me). Re-sourced (EXPAND) from User.role:

    - a staff role -> ROLE_CAPABILITIES[role];
    - no role but on the break-glass list -> admin/all (the founder before/without a
      role backfill — the no-lockout fallback);
    - otherwise -> none.

    The Capability vocabulary and the /auth/me shape are UNCHANGED — a source-swap,
    not a contract rewrite.
    """
    role = role_of(user)
    if role is not None:
        return ROLE_CAPABILITIES[role]
    if _in_operator_list(user):  # break-glass: a roled-less operator resolves to admin/all
        return _ALL
    return frozenset()


def backfill_roles_from_operator_ids(db: Session) -> int:
    """Migration step (EXPAND): give every current break-glass operator role=admin
    (preserving founder-all) so access flows through the role path going forward.
    Idempotent + no-lockout: sets a role ONLY where none is set (never overrides a
    set role); the break-glass fallback keeps access alive even if this never runs.
    Config-dependent (reads OPERATOR_USER_IDS), so it lives here, not in the Alembic
    migration. Returns the count updated."""
    updated = 0
    for uid in settings.OPERATOR_USER_IDS:
        user = db.query(User).filter(User.id == uid, User.role.is_(None)).one_or_none()
        if user is not None:
            user.role = Role.ADMIN.value
            updated += 1
    return updated


# The canonical action->capability contract — the SINGLE source both sides name.
# The dashboard gates the action's button on `<capability> in /auth/me.capabilities`;
# the backend gate guards the same endpoint on the same capability. Sharing this
# one map is what stops the UI and the gate drifting (the gating-model keystone,
# see devdocs/inquiries/2026-06-21_17-00__dashboard-ui-design/capability-gating-model.md).
# Keys are stable action identifiers (the built operator-gated write actions); a
# new authority is one row here, picked up by both the UI button and the gate.
ACTION_CAPABILITY: dict[str, Capability] = {
    "verdict.rule_jump": Capability.VERIFY_PROOF,
    "verification.verify_user": Capability.EXTRACT_ATTRIBUTE,
    "verdict.release_jump": Capability.RELEASE_PAYMENT,
    "clarifier_drafts.resolve": Capability.RESOLVE_CLARIFIER_DRAFT,
    "wallet.faucet": Capability.ADD_FUNDS,
}
# VIEW_DASHBOARD is the baseline READ capability (it gates the /admin reads + the
# sections themselves, not a write action), so it is intentionally absent above;
# ACTION_CAPABILITY covers the write actions. Together they exhaust the vocabulary.
