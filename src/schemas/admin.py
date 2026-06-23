# filepath: src/schemas/admin.py

from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel


class Solvency(BaseModel):
    """The oversight's real question, derived from a coin's position: *can the
    platform cover what it owes?* — not the raw balances, but the answer.

    assets ≡ liabilities + reserve by the ledger's double-entry identity, so on
    the closed points ledger `reserve` equals the accumulated commission and
    `solvent` is structurally true. It starts to bite only once a dispute makes
    the platform absorb a loss (a draw against the reserve) or real crypto lets
    on-chain assets drift from the ledger — which is exactly when the operator
    needs it named.
    """

    assets: Decimal  # deposited − withdrawn: real value that entered and stayed
    liabilities: Decimal  # user_balances + escrow_held: what's owed to users
    reserve: Decimal  # assets − liabilities: the platform's own buffer (= commission)
    solvent: bool  # reserve >= 0: can the platform cover what it owes?


class CoinPosition(BaseModel):
    """One system money-position (per coin). What entered is accounted for by what's
    owed to REAL users (user_balances) + what's locked in escrow (escrow_held) + the
    platform's own reserve (platform_reserve — the REAL reserved-system-account balance,
    not a derived Σ COMMISSION).

    Invariant (the double-entry identity): user_balances + escrow_held +
    platform_reserve == deposited − withdrawn.
    """

    coin: str
    deposited: Decimal  # Σ DEPOSIT — money/points that entered
    withdrawn: Decimal  # Σ WITHDRAWAL — money that left
    escrow_held: Decimal  # locked in-flight: Σ ESCROW_HOLD − Σ(PAYOUT + REFUND)
    platform_reserve: Decimal  # the reserved system account's REAL balance (accrued commission)
    user_balances: Decimal  # owed to REAL users (a liability; excludes the system account)
    solvency: Solvency  # the derived "can we cover what we owe?" answer


class Busyness(BaseModel):
    open_tasks: int
    full_tasks: int
    active_jumps: int
    pending_verdicts: int  # SUBMITTED jumps awaiting an operator verdict
    pending_extractions: int  # users with uploaded proofs awaiting extraction


class SystemOverview(BaseModel):
    wallets: list[CoinPosition]
    busyness: Busyness


class UserRow(BaseModel):
    id: int
    email: str | None
    name: str | None
    telegram_handle: str | None
    role: str | None  # staff role (None = a member) — the display side of Staff & Roles
    created_at: datetime
    balance: Decimal  # current spendable balance (POINTS)
    earned: Decimal  # net earned = Σ PAYOUT − Σ COMMISSION (POINTS)
    tasks_done: int  # VERIFIED jumps (as a Jumper)
    tasks_launched: int  # tasks owned (as a Launcher)


class VerdictQueueRow(BaseModel):
    """A jump awaiting the operator's proof verdict (the Worklist).

    Carries a reference to the recording the operator must review to rule; the
    bytes themselves are fetched via GET /admin/worklist/verdicts/{jump_id}/
    recording. proof_* is None when the jump is SUBMITTED without a proof row.
    """

    jump_id: int
    task_id: int
    task_desc: str
    jumper_id: int
    you_earn: float
    submitted_at: datetime | None
    proof_id: int | None  # the recording to rule on (None → nothing to review yet)
    proof_captured_at: datetime | None
    proof_mime_type: str | None
    proof_byte_size: int | None


class ReleaseQueueRow(BaseModel):
    """A VERIFIED jump whose payout is HELD (the task's auto_release is off), awaiting
    an operator release — the payment-release queue (G1)."""

    jump_id: int
    task_id: int
    task_desc: str
    jumper_id: int
    you_earn: float
    verified_at: datetime | None


class ExtractionQueueRow(BaseModel):
    """A user with uploaded identity proofs awaiting attribute extraction.

    Grouped per user — the operator extracts a user (consuming all their uploaded
    proofs) in one action (services.verification.verify_user)."""

    user_id: int
    email: str | None
    telegram_handle: str | None
    pending_proofs: int
    earliest_uploaded_at: datetime | None


class ProofRow(BaseModel):
    """One identity proof awaiting extraction — the per-user drill-down behind an
    ExtractionQueueRow. Metadata only: the encrypted KYC bytes are NOT served here
    (that path waits on the KYC-extract PII-tier decision — the roles finding)."""

    proof_id: int
    proof_type: str | None
    status: str
    file_hash: str
    uploaded_at: datetime | None


# --- Tasks (read-view) -------------------------------------------------------
# A read-view over the existing Task / Jump / Settlement entities — no new state.
# Mirrors the list_users projection: a page of rows with a light derived aggregate
# (the jumps-count = slots filled), plus a per-task drill-down. See
# devdocs/inquiries/2026-06-22_20-41__dashboard-pending-backends-shape/finding.md
# (Build-Card 1 — Tasks).

class TaskRow(BaseModel):
    """A task in the admin list: its own fields + a derived jumps-count (slots
    filled). Newest-first, like the users list."""

    id: int
    owner_id: int
    owner_email: str | None
    owner_handle: str | None
    desc: str
    status: str
    category: str | None
    total_budget: float
    you_earn: float  # per-Jumper pay
    num_jumpers: int  # slots
    jumps_count: int  # jumps taken (slots filled) — derived
    created_at: datetime


class TaskJumpRow(BaseModel):
    """One jump under a task, in the task drill-down."""

    jump_id: int
    jumper_id: int
    status: str
    created_at: datetime
    submitted_at: datetime | None
    resolved_at: datetime | None


class TaskSettlementRow(BaseModel):
    """One settlement under a task. THIN by design — the Settlement row records the
    outcome + timing, not the amount (the amounts are the Payment ledger rows). cf.
    the settlement engine's exactly-once anchor (db.models.settlement)."""

    jump_id: int
    outcome: str  # "payout" | "refund"
    created_at: datetime


class TaskDetail(BaseModel):
    """The per-task drill-down: the task's fields + its jumps + its settlements."""

    id: int
    owner_id: int
    owner_email: str | None
    owner_handle: str | None
    desc: str
    status: str
    category: str | None
    total_budget: float
    you_earn: float
    num_jumpers: int
    commission_rate: Decimal | None
    auto_release: bool
    created_at: datetime
    submission_deadline: datetime | None
    jumps: list[TaskJumpRow]
    settlements: list[TaskSettlementRow]


# --- User detail (read-view) -------------------------------------------------
# The per-user drill-down behind the users LIST (GET /admin/users → UserRow). Mirrors
# the list_users per-user aggregate for ONE user, with the child collections added.
# The encrypted KYC proof bytes are NEVER served here (data-minimization). See the
# same finding (Build-Card 2 — user-detail).

class UserJumpRow(BaseModel):
    """One jump the user made as a Jumper (in the user detail)."""

    jump_id: int
    task_id: int
    task_desc: str
    status: str
    created_at: datetime
    submitted_at: datetime | None
    resolved_at: datetime | None


class UserPaymentRow(BaseModel):
    """One ledger row for the user (in the user detail)."""

    id: int
    payment_type: str
    coin_ticker: str
    amount: Decimal
    status: str
    task_id: int | None
    created_at: datetime


class UserVerificationRow(BaseModel):
    """A verification the user holds — metadata only (its name + status), never the
    encrypted KYC bytes."""

    verification_name: str | None
    status: str
    completed_at: datetime | None


class UserAttributeRow(BaseModel):
    """A current extracted/verified attribute — the queryable layer task filters
    match against (the field, not the KYC source bytes). Metadata only."""

    field_name: str
    field_value: str
    confidence_score: float | None
    is_current: bool


# --- Operator verification / extraction (the watch-and-fill operator workflow) ---
# The per-user extraction view: the user's uploaded proofs + the per-verification
# cards (which verifications those proofs can satisfy + the attribute keys to fill).
# See devdocs/inquiries/2026-06-23_05-32__operator-verification-workflow-ux/finding.md.
# The proof BYTES are served separately (GET …/proofs/{id}/bytes), gated + audited;
# this view is metadata + the card grouping.

class ExtractionProofRow(BaseModel):
    """One uploaded proof awaiting extraction — metadata for the thumbnail + the
    watch pane. The bytes come from the gated byte endpoint, not here."""

    proof_id: int
    proof_type: str | None
    proof_category: str | None  # document | biometric | credential — picks img vs video
    status: str
    file_hash: str
    uploaded_at: datetime | None


class ExtractionVerificationCard(BaseModel):
    """A 'Verification for X' card: the verification + the uploaded proofs that can
    satisfy it + the attribute key(s) the operator fills. `required_by_tasks` is the
    derived task-bond (a separate route; empty until that lands)."""

    verification_name: str
    tier: int | None
    status: str  # the user's current UserVerification status, or "pending"
    attribute_keys: list[str]  # the demographic keys to fill (empty = identity-confirm only)
    satisfying_proof_ids: list[int]
    required_by_tasks: list[int]  # the derived bond (basic-filter cases); empty for now


class ExtractionView(BaseModel):
    """The operator's per-user extraction workspace. Save is ONE verify_user call
    over the union of attribute keys (the built action is per-user, consuming all
    uploaded proofs); the cards are the per-verification grouping."""

    user_id: int
    email: str | None
    consent_at: datetime | None  # KYC consent must exist before proofs are accepted
    proofs: list[ExtractionProofRow]
    cards: list[ExtractionVerificationCard]
    attribute_keys: list[str]  # the union of fillable keys — the editor's fields


class UserDetail(BaseModel):
    """The per-user drill-down: the list_users aggregates (balance / earned /
    task-counts) + the staff role + the user's jumps, ledger rows, and verifications
    (metadata only). The role field is the DISPLAY side of Staff & Roles; granting a
    role is a separate (deferred) write."""

    id: int
    email: str | None
    name: str | None
    telegram_handle: str | None
    role: str | None  # staff role (None = a member); display-only here
    created_at: datetime
    balance: Decimal  # current spendable balance (POINTS)
    earned: Decimal  # net earned = Σ PAYOUT − Σ COMMISSION (POINTS)
    tasks_done: int  # VERIFIED jumps (as a Jumper)
    tasks_launched: int  # tasks owned (as a Launcher)
    jumps: list[UserJumpRow]
    payments: list[UserPaymentRow]
    verifications: list[UserVerificationRow]
    attributes: list[UserAttributeRow]
