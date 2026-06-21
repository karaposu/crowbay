# Surfacing — Settlement Engine

## User Input

```
_branch.md + TERRITORY NOTE: ARTIFACT (read the settlement code: ledger.py, payment.py, settlement_backend.py, task/jump models — what exists vs what the engine adds) + POSSIBILITY (the meaning-gap space: unit, commission, refund-triggers, exactly-once, conservation, atomicity, finality). Center on the money-conservation invariants.
```

**Mode:** dual (artifact + possibility) · **Entry:** signal-first · **Territory:** explicit-bounded (the settlement code + the engine design space).

---

## Traversal Trace

| # | Region | Item(s) | Relevance | Conf | Note |
|---|---|---|---|---|---|
| 1 | The ledger primitive (EXISTS) | `ledger.py`: `record_payment` (append-only, doesn't commit), `credit`, `balance` (derived signed sum over COMPLETED rows); `_SIGN` map | **core** | HIGH | the engine writes its rows via `record_payment`; the docstring ANTICIPATES it ("payout/refund + the exactly-once gate build on record_payment... must take a row lock") |
| 2 | The SIGN map (EXISTS) | DEPOSIT +1, PAYOUT +1, WITHDRAWAL −1, ESCROW_HOLD −1, **COMMISSION −1** | **core** | HIGH | COMMISSION = −1 → a *debit*; **who receives the commission is undecided** (no +1 for a platform account) |
| 2b | **No REFUND type** (GAP) | types = DEPOSIT/WITHDRAWAL/ESCROW_HOLD/PAYOUT/COMMISSION | **core** | HIGH | a refund is a +1 to the Launcher — but there's **no REFUND/RELEASE type**; the vocabulary needs one |
| 3 | **Payment model has NO unique constraint** (GAP) | `payment.py`: id, user_id, task_id, payment_type, amount(Numeric 30,9), status, tx_ref — no unique index | **core** | HIGH | exactly-once is **NOT DB-enforceable today**; the engine must ADD an idempotency key / unique index (a migration) |
| 4 | The settlement backend (EXISTS) | `settlement_backend.py`: PointsBackend.send=no-op ("the ledger PAYOUT row IS the settlement"), RealCryptoBackend.send=NotImplementedError, get_backend() | **core** | HIGH | the engine calls `backend.send()` for the outward send; on points it's a no-op → the ledger row is atomic & final |
| 5 | Jump states (the triggers) | `JumpStatus`: PENDING→ACTIVE→SUBMITTED→**VERIFIED \| REJECTED \| FORFEITED** + timestamps | **core** | HIGH | VERIFIED→pay; REJECTED/FORFEITED→refund; the settlement UNIT is the JUMP |
| 6 | Task states + budget | `TaskStatus`: DRAFT/OPEN/FULL/COMPLETED/**CANCELLED**/**DISPUTED**; `total_budget`/`you_earn`(per-Jumper)/`num_jumpers`/deadlines | **core** | HIGH | the hold is per-TASK (the budget); CANCELLED→refund-remaining; **DISPUTED = the dispute/claw-back hook**; unfilled slots → refund |
| 7 | Transaction discipline (EXISTS) | `record_payment` never commits — the request boundary (`get_db`) owns the commit | **core** | HIGH | one settlement = one request = one transaction → ATOMICITY rides the existing discipline |
| P1 | GAP — the COMMISSION model | gross/net · %/flat · off-the-top (Jumper's pay − commission) vs on-top (Launcher pays you_earn + commission) · platform-account vs netted | **core** | HIGH | the genuine USER decision; intersects the SIGN-map's COMMISSION=−1 (who it's on) |
| P2 | GAP — the EXACTLY-ONCE mechanism | a unique per-(jump, outcome) key + a unique constraint (DB rejects double-settle) + a row-lock (`with_for_update`, concurrency) + idempotent retry | **core** | HIGH | row-lock handles concurrency; the **unique constraint handles retry-after-commit** — BOTH needed (the model lacks the constraint, #3) |
| P3 | GAP — the REFUND triggers (enumerate) | REJECTED · FORFEITED · ACTIVE-past-submission-deadline · SUBMITTED-never-verified (verdict-expiry) · unfilled-slots-at-close · CANCELLED · DISPUTED(hold) | **core** | HIGH | every path must settle so **no money is stuck/lost**; verdict-expiry (auto-release) is the deferred auto-pay question |
| P4 | GAP — the settlement UNIT + hold drawdown | per-JUMP release drawing from the per-TASK hold; conservation = Σ(per-jump releases) ≤ hold | **core** | HIGH | no stored "hold-remaining" field → computed per-task (a query) under the lock |
| P5 | GAP — FINALITY | one-way at launch; a wrong verdict → DISPUTED → claw-back (DEFERRED); the crypto send-vs-ledger ordering (DEFERRED — points send is a no-op) | **sub** | HIGH | the DISPUTED task state is the hook; at launch settlement is final |

---

## State Summary

**Territory:** the settlement code (ledger / payment-model / backend / task+jump models) + the engine design space.

**Coverage map:**
- The spine — **confirmed built**: `record_payment` (the primitive), the SIGN map, the backend seam, the per-request transaction discipline. The engine *rides* these.
- The exactly-once mechanism — **confirmed-absent**: no unique constraint on Payment; the engine must add the idempotency key + the row-lock.
- The REFUND type — **confirmed-absent**: the vocabulary lacks it.
- The commission model — **confirmed-open**: COMMISSION=−1 but the recipient/flow is undecided.
- The refund-trigger set + the unit + conservation + finality — **enumerated** (possibility), grounded in the jump/task states.

**Concept-names (provenance → gloss):**
- `record_payment-is-the-primitive` (#1) — the engine writes rows through it; doesn't commit (the request owns the transaction).
- `no-unique-constraint` (#3, P2) — exactly-once isn't DB-enforced yet → a schema gap.
- `no-REFUND-type` (#2b) — a refund has no clean payment type.
- `COMMISSION=−1-ambiguous` (#2, P1) — the commission's recipient/flow is the genuine open decision.
- `unit-is-the-jump` (#5, P4) — per-jump release from the per-task hold.
- `DISPUTED-is-the-clawback-hook` (#6, P5) — the dispute/finality state already exists.
- `points-send-is-a-no-op` (#4) — at launch the ledger row IS the settlement (atomic & final).

**Frontier flags (for sensemaking — surfaced, not interpreted):**
- F1 — **Exactly-once is NOT DB-enforceable today** (the Payment model has no unique constraint). The engine MUST add an idempotency key / unique index (a migration). The row-lock handles *concurrency* (two simultaneous clicks); the unique constraint handles *retry-after-commit* (a retried request after the first committed). **Both are needed** — this is the #1 correctness mechanism and a schema change.
- F2 — **The vocabulary lacks a REFUND (+1) type.** A refund credits the Launcher (+1), but the types are DEPOSIT/WITHDRAWAL/ESCROW_HOLD/PAYOUT/COMMISSION. Add a `REFUND` type (+1 in the SIGN map) — a clean enum/migration addition.
- F3 — **The COMMISSION sign + flow is the genuine open decision** — COMMISSION=−1, but: is it off-the-top (Jumper's pay − commission) or on-top (Launcher pays you_earn + commission)? does a platform *account* receive it (a +1 row), or is it netted? This is the product decision the user flagged, and it determines the payout math + the conservation check.
- F4 — **The refund-trigger set is broader than approve/reject** — forfeit, submission-deadline-expiry, verdict-expiry (the deferred auto-release), unfilled-slots, cancel, dispute. Each needs a settlement path so no money is stuck. The DISPUTED state is the dispute/claw-back hook (finality deferred).
- F5 — **Conservation has no stored field** — "Σ releases ≤ hold" is computed per-task at settlement time (a query over the task's ledger rows) under the row-lock — there's no `hold_remaining` column.

**Workspace-populated:** `{populated: true, populated-at: 2026-06-20_14-00, extent: ledger + payment-model + backend + task/jump states + the commission/refund/exactly-once/unit/conservation/finality gap-space all read}`

---

## Telemetry

- Mode: dual (artifact + possibility) · entry: signal-first
- Cycles: 3 regions (spine-as-built / the gaps-in-the-model / the flow-and-event space) · items: ~14 · core: 12 · sub: 1
- Boundary-discovery: not fired (explicit-bounded)
- Convergence: reached (the spine read; every listed gap grounded in code; 3 confirmed-absent schema gaps surfaced)
- Failure modes checked: Missed-relevance (the no-unique-constraint F1 + the no-REFUND-type F2 + the DISPUTED hook surfaced — the load-bearing ones), Recency-Equates-Idleness (avoided)
- **Self-assessment: PROCEED** — the spine-vs-engine boundary is clear; the three schema gaps (no unique constraint / no REFUND type / commission flow) and the broader refund-trigger set are surfaced for sensemaking, centered on the conservation invariants.
