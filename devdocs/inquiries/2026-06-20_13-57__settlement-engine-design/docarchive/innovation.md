# Innovation — Settlement Engine: leverage points

## User Input

```
_branch.md + sensemaking.md + decomposition.md + surfacing.md. Non-obvious moves on: the exactly-once ANCHOR, CONSERVATION enforcement, CRASH-RECOVERY + COMPLETENESS, CRYPTO-future-proofing (non-transactional send), and TESTING money-correctness. Leverage: Stripe idempotency keys; the outbox pattern; double-entry as a test oracle; Payment status+tx_ref are already outbox primitives; a reconciliation sweep.
```

**Seed (Gap):** "the ledger write is transactional but the crypto send isn't — and a crash mid-settle, or a forgotten path, silently strands money. What structure makes settlement *self-healing* and crypto-ready without a rewrite?"

**Methodology mode:** Generator-weighted exploration. Decision: Generator-weighted + strong Framer presence.

---

## Phase 2 — Generate (mechanism outputs)

### Absence Recognition → **C1: a `Settlement` record, ONE PER JUMP — the exactly-once anchor.**
Where does the per-jump unique key *live*? In its own row. A **`Settlement` table `{jump_id UNIQUE, outcome (payout|refund), status, amount}`** — the **unique constraint on `jump_id` IS exactly-once** (the DB refuses a 2nd settlement of a jump). It *references* the Payment ledger rows (the actual money movements). This separates **the settlement decision** (one per jump, unique) from **the ledger movements** (the PAYOUT/COMMISSION/REFUND rows). Clean home for the key.

### Combination → **C2: conservation is a DERIVED query — reuse the `balance()` pattern.**
The `balance()` function already derives a number from ledger rows. **Hold-remaining is the same move**: `task_hold − Σ(releases for the task)`, computed from the ledger under the lock. **No stored `hold_remaining` field** — conservation is a query, exactly like balance. The invariant `Σreleases ≤ hold` is checked against this derived number.

### Inversion
- **C3 (the big one): settle isn't only event-triggered — it's a RECONCILIATION SWEEP over un-settled terminal jumps.** Instead of *only* firing `settle` on each verdict, also run a **periodic sweep** that finds **terminal-but-unsettled** jumps (VERIFIED/REJECTED/FORFEITED/expired with no `Settlement` row) and settles them. Because settle is idempotent (C1), the sweep is **safe to re-run**. This gives **completeness** (a forgotten trigger is caught) **and crash-recovery** (a crash mid-settle leaves no `Settlement` row → the sweep retries) for free. The verdict-trigger is the *fast path*; the sweep is the *safety net*.
- **C4: settle records INTENT; a separate sender performs the send (the OUTBOX pattern).** `settle()` writes the ledger rows as **PENDING** (intent) atomically; a separate **sender** performs `backend.send()` then marks **COMPLETED** + `tx_ref`. This **decouples the transactional ledger from the non-transactional crypto send** — solving the deferred send-vs-ledger ordering. At launch (points) the send is a no-op, so PENDING→COMPLETED is immediate; for crypto, the sender owns the real send + retries.

### Constraint Manipulation
- **ADD "settlement state must be reconstructable from the ledger alone"** → no derived state stored; conservation + hold-remaining are queries (C2). Auditable by construction.
- **REMOVE "settle must complete the send synchronously in the request"** → the outbox (C4): the request commits the *intent*; the *send* is async. This is what makes crypto safe (a send failure doesn't roll back the verdict).

### Domain Transfer
- **C5: double-entry accounting as the TEST ORACLE.** Every settlement is balanced — the hold decreases by exactly what the payee(s) increase. So the test isn't "did it pay?" — it's the **accounting identity**: per task at terminal, `held_in = Σ(payouts + commission + refunds)`, and globally `Σ(all signed rows) = total_deposits`. **The money-correctness test suite asserts these identities** after random sequences of approve/reject/double-click/retry/crash.
- **C6: Stripe-style idempotency** — the `jump_id` is the idempotency key; a duplicate `settle(jump)` is a no-op (the unique `Settlement` row). The proven payments pattern, applied 1:1.

### Extrapolation → **C7: the crypto send WILL fail sometimes — the outbox + sweep already handle it.**
At crypto scale, sends fail (gas, on-chain errors). With C4 (outbox) + C3 (sweep): a failed send leaves the payout **PENDING**; the **sweep retries** it; `tx_ref` records eventual success; status→COMPLETED. **The Payment `status` (PENDING/COMPLETED/FAILED) + `tx_ref` are already these outbox primitives** — so the seam is half-built. Build it now (PENDING intent + a trivial points-sender), and crypto becomes "implement the sender," not "rewrite settlement."

---

## Phase 3 — Test (5-test survival)

| Cand | Novelty | Scrutiny | Fertility | Actionable | Mech-indep | Verdict |
|---|---|---|---|---|---|---|
| **C1** Settlement record (unique jump_id) | HIGH | Strong — the unique constraint IS exactly-once; clean home | the anchor for everything | YES — a small table | Absence+Combination+Domain(C6) | **ACTIONABLE** |
| **C3** reconciliation sweep | HIGH | Strong — completeness + crash-recovery for free; safe because idempotent | self-healing settlement | YES — a periodic job | Inversion+Constraint | **ACTIONABLE** |
| **C4** outbox (intent + async sender) | HIGH | Strong — decouples ledger (txn) from send (non-txn) | crypto-future-proof | YES — PENDING intent + sender; status+tx_ref exist | Inversion+Domain+Absence | **ACTIONABLE** |
| **C2** conservation = derived query | MED | Strong — reuses balance(); no new field | auditable | YES | Combination | **ACTIONABLE** |
| **C5** double-entry test oracle | HIGH | Strong — turns "test it" into a checkable identity | the money-correctness test design | YES — assert the identities under random ops | Domain | **ACTIONABLE** |
| **C6** jump_id = idempotency key | MED | Strong — Stripe-proven | makes C1 concrete | YES | Domain | **ACTIONABLE** |
| **C7** send-failure handled by outbox+sweep | MED | Strong — the crypto reality | future-proofs | YES (a why + the seam) | Extrapolation+Domain | **ACTIONABLE (as the why)** |

---

## Assembly Check — the emergent architecture

The survivors converge on a **self-healing, crypto-ready settlement engine** a plain reading misses:

> ### Settlement = a per-jump `Settlement` record (the exactly-once anchor) + an outbox send + a reconciliation sweep, tested by double-entry identities.
>
> 1. **The anchor (C1+C6):** one **`Settlement{jump_id UNIQUE, outcome, status}`** row per jump — the unique constraint is the exactly-once guarantee; the `jump_id` is the idempotency key. It references the Payment ledger rows.
> 2. **Conservation (C2):** `hold_remaining = task_hold − Σ(releases)` is a **derived query** (reuse `balance()`), checked under the row-lock. No stored field.
> 3. **The outbox (C4+C7):** `settle()` writes the ledger rows + the Settlement record as **PENDING** in one transaction; a **sender** performs `backend.send()` → COMPLETED + `tx_ref`. **`status` + `tx_ref` already exist** — so this seam is half-built. Points-sender = a no-op (immediate); crypto-sender = the real send + retry. **Decouples the transactional ledger from the non-transactional send.**
> 4. **The sweep (C3):** a periodic job settles **terminal-but-unsettled** jumps + retries PENDING sends. Idempotent ⇒ safe. Gives **completeness** (no forgotten path) **and crash-recovery** (a crash mid-settle is just an un-settled jump the sweep finds).
> 5. **The test oracle (C5):** the money-correctness suite asserts the **double-entry identities** (`held = Σreleases` per task; global conservation) after random approve/reject/double-click/retry/crash sequences — *that's* how you prove exactly-once + no-over-release + completeness.

**The synthesis payoff:** the engine becomes **self-healing** (the sweep + idempotency turn every failure — crash, forgotten trigger, failed send — into "an un-settled or PENDING row a sweep retries") and **crypto-ready** (the outbox seam, already half-built via `status`/`tx_ref`), while exactly-once collapses to **one DB unique constraint** (`Settlement.jump_id`). And the scariest property (money-correctness) gets a **checkable test oracle** (double-entry) instead of hand-written assertions.

**On the launch scope (honest):** at launch the sweep can be a *manual operator action or a simple cron* (not heavy infra), and the points-sender is a no-op — so this architecture is *seam-light* now and *pays off* when crypto + scale arrive. The unique-constraint + the double-entry test are the must-build-now core; the sweep + outbox are cheap seams worth laying from the start.

---

## Telemetry

- Coverage: all 7 mechanisms fired (4 Generators + 3 Framers).
- Convergence: C1 (Settlement anchor) + C4 (outbox) + C3 (sweep) reached by Absence + Inversion + Domain → high confidence on the self-healing + crypto-ready architecture.
- Inherited-frame audit: the seed's assumption "settle is a synchronous event-handler" was explicitly challenged (C3 sweep — not only event-triggered; C4 outbox — async send). Audit does not fire.
- Survivors: 7 ACTIONABLE.
- Failure modes checked: premature-evaluation (held to Phase 3); innovation-without-grounding (every candidate cites a real primitive: record_payment, balance(), Payment.status/tx_ref, the jump states); survival-bias (none forced — the launch-scope honesty notes the sweep/outbox are cheap seams, not heavy infra now).
