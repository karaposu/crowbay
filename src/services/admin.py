# filepath: src/services/admin.py

"""Admin / operator dashboard reads — the Operator's Seat, the read-only NOW slice.

Two faces (cf. the admin-dashboard meaning finding,
devdocs/inquiries/2026-06-20_23-09__admin-dashboard-meaning/finding.md):

- STATE-OF-THE-WORLD: the system's money-positions (per coin) + busyness, and a
  users list with derived aggregates (balance / earned / task-counts).
- WORKLIST: the queues of decisions parked for the operator that ALREADY have a
  built action — the proof verdict (SUBMITTED jumps; services.verdict.rule_jump)
  and the attribute extraction (users with uploaded proofs;
  services.verification.verify_user). The payment-release queue is intentionally
  NOT here — it waits on the release-gate decision (G1).

Everything is a DERIVED PROJECTION over the existing ledger + entities — no new
stored state. Operator-gated; read-only (no money moves here).
"""

from decimal import Decimal

from fastapi import HTTPException, status
from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload

from db.models import (
    Jump,
    JumpStatus,
    Payment,
    PaymentStatus,
    PaymentType,
    Task,
    TaskStatus,
    User,
)
from db.models.proof import Proof
from db.models.settlement import Settlement
from db.models.verification import UserProof
from schemas.admin import (
    Busyness,
    CoinPosition,
    ExtractionQueueRow,
    ProofRow,
    ReleaseQueueRow,
    Solvency,
    SystemOverview,
    UserRow,
    VerdictQueueRow,
)
from services import blobstore, capabilities, ledger, system_account

_UPLOADED = "uploaded"  # UserProof.status awaiting operator extraction


def require_operator(operator: User) -> None:
    # Shares the ONE operator predicate with the capability shim
    # (services.capabilities.is_operator) so the gate the UI reads (/auth/me) and
    # the gate the API enforces can't drift. When the role model lands, both move
    # together — the shim re-sources, the gates move to require(<capability>).
    if not capabilities.is_operator(operator):
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Operator access required")


# --- State-of-the-World ------------------------------------------------------

def _solvency(
    deposited: Decimal, withdrawn: Decimal, escrow_held: Decimal, user_balances: Decimal
) -> Solvency:
    """Derive the solvency answer from a coin's position. `assets` (what entered
    and stayed) vs `liabilities` (what's owed to users, spendable + in-flight
    escrow); the `reserve` between them is the platform's buffer. By the ledger's
    double-entry identity reserve ≡ accumulated commission, so this is structurally
    green now — it bites once a dispute draws the reserve down or crypto lets
    on-chain assets drift from the ledger."""
    assets = deposited - withdrawn
    liabilities = user_balances + escrow_held
    reserve = assets - liabilities
    return Solvency(
        assets=assets, liabilities=liabilities, reserve=reserve, solvent=reserve >= 0
    )


def _money_positions(db: Session) -> list[CoinPosition]:
    """Per-coin system money-positions, summed exactly in Decimal over COMPLETED
    ledger rows (the same exactness rule as services.ledger.balance). The reserved
    system account is EXCLUDED from the real-user aggregates; its own balance is the
    platform reserve (so the reserve is a real account position, not a derived total)."""
    system = system_account.system_user(db)
    rows = (
        db.query(Payment.coin_ticker, Payment.payment_type, Payment.amount)
        .filter(
            Payment.status == PaymentStatus.COMPLETED.value,
            Payment.user_id != system.id,
        )
        .all()
    )
    by_coin: dict[str, dict[str, Decimal]] = {}
    for coin, ptype, amount in rows:
        sums = by_coin.setdefault(coin, {})
        sums[ptype] = sums.get(ptype, Decimal(0)) + Decimal(amount)

    positions: list[CoinPosition] = []
    for coin in sorted(by_coin):
        s = by_coin[coin]
        dep = s.get(PaymentType.DEPOSIT.value, Decimal(0))
        wd = s.get(PaymentType.WITHDRAWAL.value, Decimal(0))
        hold = s.get(PaymentType.ESCROW_HOLD.value, Decimal(0))
        pay = s.get(PaymentType.PAYOUT.value, Decimal(0))
        ref = s.get(PaymentType.REFUND.value, Decimal(0))
        comm = s.get(PaymentType.COMMISSION.value, Decimal(0))
        escrow_held = hold - (pay + ref)
        user_balances = dep - wd - hold + pay + ref - comm  # real users (system excluded)
        # The platform's reserve = the system account's REAL balance for this coin
        # (its accrued COMMISSION_CREDIT). By the transfer pairing it equals Σ COMMISSION
        # above, so it also equals the derived solvency reserve — a built-in cross-check.
        platform_reserve = ledger.balance(db, system.id, coin)
        positions.append(
            CoinPosition(
                coin=coin,
                deposited=dep,
                withdrawn=wd,
                escrow_held=escrow_held,
                platform_reserve=platform_reserve,
                user_balances=user_balances,
                solvency=_solvency(dep, wd, escrow_held, user_balances),
            )
        )
    return positions


def _busyness(db: Session) -> Busyness:
    def _tasks(st: str) -> int:
        return db.query(func.count(Task.id)).filter(Task.status == st).scalar() or 0

    def _jumps(st: str) -> int:
        return db.query(func.count(Jump.id)).filter(Jump.status == st).scalar() or 0

    pending_extractions = (
        db.query(func.count(func.distinct(UserProof.user_id)))
        .filter(UserProof.status == _UPLOADED)
        .scalar()
        or 0
    )
    return Busyness(
        open_tasks=_tasks(TaskStatus.OPEN.value),
        full_tasks=_tasks(TaskStatus.FULL.value),
        active_jumps=_jumps(JumpStatus.ACTIVE.value),
        pending_verdicts=_jumps(JumpStatus.SUBMITTED.value),
        pending_extractions=pending_extractions,
    )


def system_overview(db: Session) -> SystemOverview:
    return SystemOverview(wallets=_money_positions(db), busyness=_busyness(db))


def _earned(db: Session, user_id: int, coin: str) -> Decimal:
    """Net earnings = Σ PAYOUT − Σ COMMISSION for the user (COMPLETED rows)."""
    rows = (
        db.query(Payment.payment_type, Payment.amount)
        .filter(
            Payment.user_id == user_id,
            Payment.coin_ticker == coin,
            Payment.status == PaymentStatus.COMPLETED.value,
            Payment.payment_type.in_(
                [PaymentType.PAYOUT.value, PaymentType.COMMISSION.value]
            ),
        )
        .all()
    )
    total = Decimal(0)
    for ptype, amount in rows:
        total += Decimal(amount) if ptype == PaymentType.PAYOUT.value else -Decimal(amount)
    return total


def list_users(
    db: Session, *, page: int = 1, size: int = 20, coin: str = ledger.POINTS
) -> tuple[list[UserRow], int]:
    """Users newest-first with derived aggregates (balance / earned / task-counts).
    A handful of small per-user queries — fine at cold-start scale (≤250 tasks).
    The reserved system account is excluded (it's the platform, not a member)."""
    total = (
        db.query(func.count(User.id)).filter(User.is_system.is_(False)).scalar() or 0
    )
    users = (
        db.query(User)
        .filter(User.is_system.is_(False))
        .order_by(User.created_at.desc(), User.id.desc())
        .offset((page - 1) * size)
        .limit(size)
        .all()
    )
    rows = [
        UserRow(
            id=u.id,
            email=u.email,
            name=u.name,
            telegram_handle=u.telegram_handle,
            created_at=u.created_at,
            balance=ledger.balance(db, u.id, coin),
            earned=_earned(db, u.id, coin),
            tasks_done=(
                db.query(func.count(Jump.id))
                .filter(Jump.jumper_id == u.id, Jump.status == JumpStatus.VERIFIED.value)
                .scalar()
                or 0
            ),
            tasks_launched=(
                db.query(func.count(Task.id)).filter(Task.owner_id == u.id).scalar() or 0
            ),
        )
        for u in users
    ]
    return rows, total


# --- Worklist ----------------------------------------------------------------

def _latest_proofs_by_jump(db: Session, jump_ids: list[int]) -> dict[int, Proof]:
    """The recording per jump (the latest, if a jump somehow has more than one).
    One query for the whole page — no N+1."""
    if not jump_ids:
        return {}
    proofs = (
        db.query(Proof)
        .filter(Proof.jump_id.in_(jump_ids))
        .order_by(Proof.jump_id, Proof.captured_at.asc(), Proof.id.asc())
        .all()
    )
    return {p.jump_id: p for p in proofs}  # ordered asc → the latest wins per jump


def _verdict_row(j: Jump, p: Proof | None) -> VerdictQueueRow:
    return VerdictQueueRow(
        jump_id=j.id,
        task_id=j.task_id,
        task_desc=j.task.desc,
        jumper_id=j.jumper_id,
        you_earn=j.task.you_earn,
        submitted_at=j.submitted_at,
        proof_id=p.id if p else None,
        proof_captured_at=p.captured_at if p else None,
        proof_mime_type=p.mime_type if p else None,
        proof_byte_size=p.byte_size if p else None,
    )


def verdict_worklist(
    db: Session, *, page: int = 1, size: int = 20
) -> tuple[list[VerdictQueueRow], int]:
    """Jumps awaiting a proof verdict (SUBMITTED), oldest first (FIFO), each with a
    reference to its recording (so the operator can review before ruling)."""
    base = db.query(Jump).filter(Jump.status == JumpStatus.SUBMITTED.value)
    total = base.with_entities(func.count(Jump.id)).scalar() or 0
    jumps = (
        base.options(joinedload(Jump.task))
        .order_by(Jump.submitted_at.asc(), Jump.id.asc())
        .offset((page - 1) * size)
        .limit(size)
        .all()
    )
    proofs = _latest_proofs_by_jump(db, [j.id for j in jumps])
    rows = [_verdict_row(j, proofs.get(j.id)) for j in jumps]
    return rows, total


def recording_for(db: Session, jump_id: int) -> tuple[bytes, str]:
    """The recording bytes + mime for a jump's proof — the operator's review path.
    Raises 404 if the jump has no proof recording."""
    proof = (
        db.query(Proof)
        .filter(Proof.jump_id == jump_id)
        .order_by(Proof.captured_at.desc(), Proof.id.desc())
        .first()
    )
    if proof is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "No recording for this jump")
    data = blobstore.read(db, proof.locator, backend=proof.storage_backend)
    return data, proof.mime_type or "application/octet-stream"


def release_worklist(
    db: Session, *, page: int = 1, size: int = 20
) -> tuple[list[ReleaseQueueRow], int]:
    """Jumps VERIFIED but not yet settled — their payout is HELD (the task's
    auto_release is off) awaiting an operator release. Oldest verdict first (FIFO).
    'Unsettled' is derived: a VERIFIED jump with no Settlement row."""
    settled_ids = db.query(Settlement.jump_id)
    base = db.query(Jump).filter(
        Jump.status == JumpStatus.VERIFIED.value,
        Jump.id.notin_(settled_ids),
    )
    total = base.with_entities(func.count(Jump.id)).scalar() or 0
    jumps = (
        base.options(joinedload(Jump.task))
        .order_by(Jump.resolved_at.asc(), Jump.id.asc())
        .offset((page - 1) * size)
        .limit(size)
        .all()
    )
    rows = [
        ReleaseQueueRow(
            jump_id=j.id,
            task_id=j.task_id,
            task_desc=j.task.desc,
            jumper_id=j.jumper_id,
            you_earn=j.task.you_earn,
            verified_at=j.resolved_at,
        )
        for j in jumps
    ]
    return rows, total


def extraction_worklist(
    db: Session, *, page: int = 1, size: int = 20
) -> tuple[list[ExtractionQueueRow], int]:
    """Users with uploaded identity proofs awaiting attribute extraction, grouped
    per user (the operator's unit of work), oldest upload first."""
    total = (
        db.query(func.count(func.distinct(UserProof.user_id)))
        .filter(UserProof.status == _UPLOADED)
        .scalar()
        or 0
    )
    groups = (
        db.query(
            UserProof.user_id.label("user_id"),
            func.count(UserProof.id).label("cnt"),
            func.min(UserProof.uploaded_at).label("earliest"),
        )
        .filter(UserProof.status == _UPLOADED)
        .group_by(UserProof.user_id)
        .order_by(func.min(UserProof.uploaded_at).asc())
        .offset((page - 1) * size)
        .limit(size)
        .all()
    )
    user_ids = [g.user_id for g in groups]
    users = (
        {u.id: u for u in db.query(User).filter(User.id.in_(user_ids)).all()}
        if user_ids
        else {}
    )
    rows = [
        ExtractionQueueRow(
            user_id=g.user_id,
            email=users[g.user_id].email if g.user_id in users else None,
            telegram_handle=users[g.user_id].telegram_handle if g.user_id in users else None,
            pending_proofs=g.cnt,
            earliest_uploaded_at=g.earliest,
        )
        for g in groups
    ]
    return rows, total


def extraction_proofs(db: Session, user_id: int) -> list[ProofRow]:
    """The uploaded identity proofs awaiting extraction for one user — the
    drill-down behind an ExtractionQueueRow. Metadata only (no bytes)."""
    proofs = (
        db.query(UserProof)
        .options(joinedload(UserProof.proof_type))
        .filter(UserProof.user_id == user_id, UserProof.status == _UPLOADED)
        .order_by(UserProof.uploaded_at.asc(), UserProof.id.asc())
        .all()
    )
    return [
        ProofRow(
            proof_id=p.id,
            proof_type=p.proof_type.proof_name if p.proof_type else None,
            status=p.status,
            file_hash=p.file_hash,
            uploaded_at=p.uploaded_at,
        )
        for p in proofs
    ]
