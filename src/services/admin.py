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
from db.models.verification import (
    ProofType,
    UserProof,
    UserVerification,
    VerificationData,
    VerificationProofRequirement,
    VerificationType,
)
from schemas.admin import (
    Busyness,
    CoinPosition,
    ExtractionProofRow,
    ExtractionQueueRow,
    ExtractionVerificationCard,
    ExtractionView,
    ProofRow,
    ReleaseQueueRow,
    Solvency,
    SystemOverview,
    TaskDetail,
    TaskJumpRow,
    TaskRow,
    TaskSettlementRow,
    UserAttributeRow,
    UserDetail,
    UserJumpRow,
    UserPaymentRow,
    UserRow,
    UserVerificationRow,
    VerdictQueueRow,
)
from config import settings
from services import audit, blobstore, capabilities, ledger, matching, system_account
from services import verification as verification_service

_UPLOADED = "uploaded"  # UserProof.status awaiting operator extraction
_FLAGGED = "flagged"  # held for a second review (non-terminal; stays on the extraction view)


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
            role=u.role,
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


def user_detail(db: Session, user_id: int, *, coin: str = ledger.POINTS) -> UserDetail:
    """The per-user drill-down behind the users list: the same aggregates list_users
    computes (balance / earned / task-counts) for ONE user, plus the staff role and
    the child collections — the user's jumps (as Jumper), their ledger rows, and
    their verifications + current attributes (metadata only; the encrypted KYC bytes
    are NOT served). 404 if the user doesn't exist or is the reserved system account
    (the platform, not a member — same exclusion as the list)."""
    user = db.query(User).filter(User.id == user_id).first()
    if user is None or user.is_system:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "User not found")

    jumps = (
        db.query(Jump)
        .options(joinedload(Jump.task))
        .filter(Jump.jumper_id == user_id)
        .order_by(Jump.created_at.desc(), Jump.id.desc())
        .all()
    )
    payments = (
        db.query(Payment)
        .filter(Payment.user_id == user_id)
        .order_by(Payment.created_at.desc(), Payment.id.desc())
        .all()
    )
    verifications = (
        db.query(UserVerification)
        .options(joinedload(UserVerification.verification_type))
        .filter(UserVerification.user_id == user_id)
        .order_by(UserVerification.created_at.desc(), UserVerification.id.desc())
        .all()
    )
    attributes = (
        db.query(VerificationData)
        .filter(
            VerificationData.user_id == user_id,
            VerificationData.is_current.is_(True),
        )
        .order_by(VerificationData.field_name.asc())
        .all()
    )
    return UserDetail(
        id=user.id,
        email=user.email,
        name=user.name,
        telegram_handle=user.telegram_handle,
        role=user.role,
        created_at=user.created_at,
        balance=ledger.balance(db, user.id, coin),
        earned=_earned(db, user.id, coin),
        tasks_done=(
            db.query(func.count(Jump.id))
            .filter(Jump.jumper_id == user.id, Jump.status == JumpStatus.VERIFIED.value)
            .scalar()
            or 0
        ),
        tasks_launched=(
            db.query(func.count(Task.id)).filter(Task.owner_id == user.id).scalar() or 0
        ),
        jumps=[
            UserJumpRow(
                jump_id=j.id,
                task_id=j.task_id,
                task_desc=j.task.desc if j.task else "",
                status=j.status,
                created_at=j.created_at,
                submitted_at=j.submitted_at,
                resolved_at=j.resolved_at,
            )
            for j in jumps
        ],
        payments=[
            UserPaymentRow(
                id=p.id,
                payment_type=p.payment_type,
                coin_ticker=p.coin_ticker,
                amount=Decimal(p.amount),
                status=p.status,
                task_id=p.task_id,
                created_at=p.created_at,
            )
            for p in payments
        ],
        verifications=[
            UserVerificationRow(
                verification_name=(
                    v.verification_type.verification_name if v.verification_type else None
                ),
                status=v.status,
                completed_at=v.completed_at,
            )
            for v in verifications
        ],
        attributes=[
            UserAttributeRow(
                field_name=a.field_name,
                field_value=a.field_value,
                confidence_score=a.confidence_score,
                is_current=a.is_current,
            )
            for a in attributes
        ],
    )


# --- Tasks (read-view: list + detail) ----------------------------------------

def list_tasks(
    db: Session, *, page: int = 1, size: int = 20
) -> tuple[list[TaskRow], int]:
    """Tasks newest-first with a derived jumps-count (slots filled). Mirrors
    list_users — a page of rows with a light per-row aggregate; fine at cold-start
    scale (≤250 tasks)."""
    total = db.query(func.count(Task.id)).scalar() or 0
    tasks = (
        db.query(Task)
        .options(joinedload(Task.owner))
        .order_by(Task.creation_date.desc(), Task.id.desc())
        .offset((page - 1) * size)
        .limit(size)
        .all()
    )
    rows = [
        TaskRow(
            id=t.id,
            owner_id=t.owner_id,
            owner_email=t.owner.email if t.owner else None,
            owner_handle=t.owner.telegram_handle if t.owner else None,
            desc=t.desc,
            status=t.status,
            category=t.category,
            total_budget=t.total_budget,
            you_earn=t.you_earn,
            num_jumpers=t.num_jumpers,
            jumps_count=(
                db.query(func.count(Jump.id)).filter(Jump.task_id == t.id).scalar() or 0
            ),
            created_at=t.creation_date,
        )
        for t in tasks
    ]
    return rows, total


def task_detail(db: Session, task_id: int) -> TaskDetail:
    """The per-task drill-down: the task + its jumps + its settlements. A read-view
    over existing entities — no new state. 404 if the task doesn't exist. The
    Settlement rows are thin (outcome + timing; the amounts live in the Payment
    ledger)."""
    task = (
        db.query(Task)
        .options(joinedload(Task.owner), joinedload(Task.jumps))
        .filter(Task.id == task_id)
        .first()
    )
    if task is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Task not found")
    jumps = sorted(task.jumps, key=lambda j: (j.created_at, j.id))
    settlements = (
        db.query(Settlement)
        .filter(Settlement.task_id == task_id)
        .order_by(Settlement.created_at.asc(), Settlement.id.asc())
        .all()
    )
    return TaskDetail(
        id=task.id,
        owner_id=task.owner_id,
        owner_email=task.owner.email if task.owner else None,
        owner_handle=task.owner.telegram_handle if task.owner else None,
        desc=task.desc,
        status=task.status,
        category=task.category,
        total_budget=task.total_budget,
        you_earn=task.you_earn,
        num_jumpers=task.num_jumpers,
        commission_rate=task.commission_rate,
        auto_release=task.auto_release,
        created_at=task.creation_date,
        submission_deadline=task.submission_deadline,
        jumps=[
            TaskJumpRow(
                jump_id=j.id,
                jumper_id=j.jumper_id,
                status=j.status,
                created_at=j.created_at,
                submitted_at=j.submitted_at,
                resolved_at=j.resolved_at,
            )
            for j in jumps
        ],
        settlements=[
            TaskSettlementRow(jump_id=s.jump_id, outcome=s.outcome, created_at=s.created_at)
            for s in settlements
        ],
    )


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


# --- Operator verification / extraction (the watch-and-fill operator workflow) ---
# The byte-serving + the per-verification projection behind the extraction UX. Save
# (verify_user) + reject already live in services.verification + routers.verification;
# these add the two missing reads — the decrypted proof bytes (gated + AUDITED) and
# the card projection. See the operator-verification-workflow-ux finding.

def _proof_mime(proof: UserProof) -> str:
    """Best-effort content-type for a KYC proof — UserProof stores no mime, so guess
    coarsely by category (biometric selfie -> video; document/credential -> image).
    The dashboard re-types the blob from proof_category anyway."""
    cat = proof.proof_type.proof_category if proof.proof_type else None
    return "video/mp4" if cat == "biometric" else "image/jpeg"


def proof_bytes_for(
    db: Session, operator: User, user_id: int, proof_id: int, *, request_id: str | None = None
) -> tuple[bytes, str]:
    """Decrypt + return one KYC proof's bytes for an operator's extraction review —
    the gated, AUDITED byte path (the data-minimization boundary in code). 404 if the
    proof doesn't exist or isn't this user's. Bytes are decrypted ON SERVE; they stay
    Fernet ciphertext at rest. Every view is audited (who-viewed-whose-proof)."""
    proof = (
        db.query(UserProof)
        .options(joinedload(UserProof.proof_type))
        .filter(UserProof.id == proof_id, UserProof.user_id == user_id)
        .first()
    )
    if proof is None or proof.locator is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Proof not found")
    data = blobstore.read_proof_bytes(db, proof.locator)
    audit.record(
        db,
        "verification.proof_viewed",
        actor_id=operator.id,
        target_type="user_proof",
        target_id=proof.id,
        payload={"user_id": user_id},
        request_id=request_id,
    )
    return data, _proof_mime(proof)


def extraction_view(db: Session, user_id: int) -> ExtractionView:
    """The operator's per-user extraction workspace: the user's uploaded proofs + the
    per-verification cards (which verifications the proofs can satisfy, via
    VerificationProofRequirement, + the attribute keys to fill) + the union of keys the
    editor offers. Save is ONE verify_user call over the filled keys (the built action
    is per-user). 404 if the user doesn't exist or is the reserved system account."""
    user = db.query(User).filter(User.id == user_id).first()
    if user is None or user.is_system:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "User not found")

    # uploaded proofs are the active work; flagged proofs are held (non-terminal) but
    # stay visible here so a second reviewer can see + unflag them.
    proofs = (
        db.query(UserProof)
        .options(joinedload(UserProof.proof_type))
        .filter(
            UserProof.user_id == user_id,
            UserProof.status.in_([_UPLOADED, _FLAGGED]),
        )
        .order_by(UserProof.uploaded_at.asc(), UserProof.id.asc())
        .all()
    )
    proof_type_ids = {p.proof_type_id for p in proofs}

    cards: list[ExtractionVerificationCard] = []
    union_keys: set[str] = set()
    if proof_type_ids:
        # the proof↔verification fold: which verifications the user's proof types satisfy.
        reqs = (
            db.query(VerificationProofRequirement)
            .filter(VerificationProofRequirement.proof_type_id.in_(proof_type_ids))
            .all()
        )
        vt_to_ptypes: dict[int, set[int]] = {}
        for r in reqs:
            vt_to_ptypes.setdefault(r.verification_type_id, set()).add(r.proof_type_id)
        vtypes = (
            {
                vt.id: vt
                for vt in db.query(VerificationType)
                .filter(VerificationType.id.in_(vt_to_ptypes.keys()))
                .all()
            }
            if vt_to_ptypes
            else {}
        )
        statuses = {
            uv.verification_type_id: uv.status
            for uv in db.query(UserVerification)
            .filter(UserVerification.user_id == user_id)
            .all()
        }
        for vt_id, ptype_ids in vt_to_ptypes.items():
            vt = vtypes.get(vt_id)
            if vt is None:
                continue
            keys = verification_service.attribute_keys_for(vt.verification_name)
            union_keys.update(keys)
            cards.append(
                ExtractionVerificationCard(
                    verification_name=vt.verification_name,
                    tier=vt.tier,
                    status=statuses.get(vt_id, "pending"),
                    attribute_keys=keys,
                    satisfying_proof_ids=[p.id for p in proofs if p.proof_type_id in ptype_ids],
                    required_by_tasks=[],  # the derived task-bond is a separate route
                )
            )
        cards.sort(key=lambda c: (c.tier or 0, c.verification_name))

        # the derived task-bond (R6): which open tasks' filters REQUIRE each verification's
        # granted attribute. An inverted matching read over Task.filters — basic filters
        # only (advanced filters aren't parsed → they produce no bond: the critique's
        # omit-where-unmappable bound, for free). Soft motivational context, not a guarantee.
        open_tasks = (
            db.query(Task.id, Task.filters)
            .filter(Task.status == TaskStatus.OPEN.value)
            .order_by(Task.creation_date.desc())
            .limit(settings.BROWSE_SCAN_LIMIT)
            .all()
        )
        bond: dict[str, list[int]] = {}
        for tid, filters in open_tasks:
            constrained = matching.constrained_fields(matching.parse_filters(filters))
            if not constrained:
                continue
            for card in cards:
                if constrained & set(card.attribute_keys):
                    bond.setdefault(card.verification_name, []).append(tid)
        for card in cards:
            card.required_by_tasks = bond.get(card.verification_name, [])

    return ExtractionView(
        user_id=user.id,
        email=user.email,
        consent_at=user.kyc_consent_at,
        proofs=[
            ExtractionProofRow(
                proof_id=p.id,
                proof_type=p.proof_type.proof_name if p.proof_type else None,
                proof_category=p.proof_type.proof_category if p.proof_type else None,
                status=p.status,
                file_hash=p.file_hash,
                uploaded_at=p.uploaded_at,
            )
            for p in proofs
        ],
        cards=cards,
        attribute_keys=sorted(union_keys),
    )
