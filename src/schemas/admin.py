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
