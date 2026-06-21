# Sensemaking — Settlement Engine

## User Input

```
_branch.md + surfacing.md (spine-as-built + 5 frontier flags). Build the stable model: SHOULD-BE = 3 conservation invariants + atomicity + finality + the per-jump unit; SHOULDN'T-BE = the anti-patterns. Resolve the gaps: the exactly-once mechanism (per-JUMP key + unique constraint + row-lock; settle ONCE — pay OR refund), the REFUND type, the refund-trigger enumeration, and flag COMMISSION as the USER decision.
```

---

## SV1 — Baseline Understanding

The engine pays/refunds on a verdict, exactly once. The spine is built; the engine adds the release logic + an exactly-once gate. The risk is money-correctness, and the surfacing found three real schema gaps.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- C1 — The engine **moves money** → correctness dominates (never double-pay, never pay-and-refund, never over-release, never strand money).
- C2 — It rides the **existing spine** (`record_payment` is the primitive; the request boundary owns the commit; the backend switches only the send).
- C3 — **Points-first / backend-agnostic** — the points/crypto difference is only the final `send` (a no-op on points → the ledger row IS the settlement, atomic & final).

**Key Insights**
- K1 — **Exactly-once needs TWO mechanisms, not one:** a **unique constraint** (the DB rejects a retried/duplicate settlement — handles retry-after-commit) **plus** a **row-lock** (`with_for_update` — serializes concurrent attempts). The Payment model has **neither** today (F1) → a schema change.
- K2 — **The idempotency key is per-JUMP, not per-(jump,outcome).** A jump settles **once, total** — *either* paid *or* refunded, never both. So one settlement row per jump; the outcome (payout vs refund) is decided at settlement time. This is what structurally prevents pay-AND-refund.
- K3 — **A refund needs a payment type that doesn't exist (F2)** — add a `REFUND` (+1) type to the vocabulary + the SIGN map.
- K4 — **The commission model is the one genuine USER decision (F3)** — off-the-top vs on-top, the rate; the ledger row/sign *follows* from it.
- K5 — **Completeness is an invariant, not a feature** — *every* terminal jump/task state must release its share, or money is stranded (F4).

**Structural Points**
- SP1 — The settlement **unit is the JUMP**, drawing from the **per-TASK hold** (the `ESCROW_HOLD −1` on the Launcher). Σ(per-jump releases) ≤ the hold.
- SP2 — **One settlement = one DB transaction** (atomicity rides the existing per-request commit discipline).
- SP3 — The **DISPUTED task state already exists** = the dispute/claw-back hook (finality deferred).

**Foundational Principles**
- P1 — **Money is conserved:** held = Σ(payouts + commission) + Σ(refunds). The hold is released exactly, never exceeded.
- P2 — **The DB enforces correctness, not the application logic** — a unique constraint that the database *itself* refuses to violate beats a Python check that a race can slip past.

**Meaning-Nodes**
- M1 — "release the hold exactly once per jump, never more than held, and always eventually."
- M2 — "the database is the exactly-once guarantee."

### SV2 — Anchor-Informed Understanding

The engine sharpens into **three conservation invariants enforced structurally** (a unique constraint + a row-lock + a per-task conservation check), plus a **completeness obligation** (every path settles). The "scariness" concentrates in K1/K2 — the exactly-once mechanism — and the one *product* unknown (commission) is cleanly separable from the engineering.

---

## Phase 2 — Perspective Checking

- **Technical:** the engine = `settle(jump)` → under the task's row-lock, decide outcome (pay/refund), check Σreleases + this ≤ hold, write the rows (PAYOUT+COMMISSION or REFUND) + the unique settlement key, all in one transaction; `backend.send()` (no-op on points). The unique key makes a retry a no-op. → K1, K2, SP2.
- **Risk/Failure (money):** the anti-patterns are each a violated invariant — pay-twice (no unique key), pay-and-refund (key not per-jump), over-release (no conservation check), non-atomic (multi-transaction), money-stuck (a path with no settlement). → the shouldn't-be.
- **Human/operator:** the operator clicks approve/reject; the engine must be idempotent to a double-click and a retry — the operator should never *be able* to double-pay. → K1.
- **Strategic (points→crypto):** on points the send is a no-op so the ledger row is atomic + final; on crypto the send is a real-world action that can't be rolled back with the transaction → a *future* send-vs-ledger ordering problem (deferred — the rail). → C3, finality.
- **Resource/Feasibility:** the engine rides `record_payment` + the existing transaction discipline; the new work is the unique constraint (migration) + the REFUND type (migration) + the release logic + the conservation query. Bounded. → C2.
- **Ethical/Systemic:** stranded money (a forgotten refund path) silently cheats a Launcher; double-pay silently bleeds the platform. Completeness + exactly-once are *fairness*, not just correctness. → K5, P1.

### SV3 — Multi-Perspective Understanding

The model is now a **structurally-enforced conservation engine**: the DB (unique constraint) guarantees exactly-once, the row-lock guarantees conservation under concurrency, one transaction guarantees atomicity, and an enumerated trigger-set guarantees completeness. The commission is a separable product knob. The crypto send-vs-ledger ordering is a real but *deferred* (rail) concern.

---

## Phase 3 — Ambiguity Collapse

### A1 — what makes exactly-once actually hold? (F1)
**Counter:** "a row-lock alone is enough — lock the jump, check if it's settled, settle."
**Why it fails (structural):** a row-lock serializes *concurrent* attempts, but it does **not** stop a **retry after the first transaction committed** (the lock is released; a later retry sees the committed state and could re-settle if the check is only in Python and the request somehow re-runs). The *durable* guarantee is a **unique constraint** the DB refuses to double-insert. So you need **both**: the unique constraint for idempotency-across-time, the lock for concurrency-in-the-moment.
**Confidence:** HIGH.
**Resolution:** add a **per-jump unique settlement key** (a column or a unique index on `(jump_id)` for the settlement row, or an idempotency-key column) + a **row-lock** on the task/jump at release. **Fixed:** exactly-once is DB-enforced. **No longer allowed:** a Python-only idempotency check.

### A2 — per-jump key or per-(jump,outcome)? (K2)
**Counter:** "key on (jump, outcome) so a payout and a refund are different keys."
**Why it fails (structural):** that would *permit* a jump to be both paid AND refunded (two different keys, both succeed) — the exact double-spend to prevent. A jump has **one** terminal money event.
**Confidence:** HIGH.
**Resolution:** the key is **per-jump** — one settlement per jump; the outcome is a field on it. **Fixed:** a jump settles once. **No longer allowed:** separate pay/refund keys per jump.

### A3 — the commission model (F3, the USER decision)
**Counter:** "just pick a model."
**Why it stays open (structural):** it's a *product/pricing* choice, not an engineering one — it changes what the Launcher pays and what the Jumper earns. Two clean models: **off-the-top** (held = num_jumpers × you_earn; Jumper gets you_earn − commission; commission is the platform's cut of the pay) vs **on-top** (held = num_jumpers × you_earn + commission; Jumper gets the full you_earn; the Launcher pays the commission).
**Confidence:** MED — recommend **off-the-top with a configurable rate** (simplest: `you_earn` is the gross, the platform takes a % cut), but **flag it as the user's call.** The ledger representation follows: PAYOUT(you_earn − commission) to the Jumper + a COMMISSION row for the platform's cut; the conservation per jump is `you_earn = net + commission`.
**Resolution (provisional):** off-the-top, configurable rate, **pending the user.** **Fixed:** the *invariant* (held-per-jump = net + commission) regardless of the model. **Open:** the rate + on-top-vs-off-top.

### A4 — does every path settle? (F4, completeness)
**Resolution (the enumeration):** every terminal state releases its share —
- **VERIFIED** → PAYOUT (net) + COMMISSION.
- **REJECTED** → REFUND the slot to the Launcher.
- **FORFEITED** (Jumper backed out) → REFUND the slot.
- **ACTIVE past submission-deadline** (never submitted) → forfeit → REFUND the slot.
- **SUBMITTED never verified** → at launch, **NO auto-release** (auto-release was killed as a launch default) → stays held until the operator rules; a timeout policy is deferred.
- **Unfilled slots at task close** (fewer jumps than num_jumpers) → REFUND the unfilled shares.
- **CANCELLED** → REFUND the entire remaining hold.
- **DISPUTED** → hold (no settlement until resolved — the claw-back hook).
**Confidence:** HIGH (grounded in the jump/task states).
**Fixed:** the trigger-set is complete; no terminal state strands money. **Open (deferred):** the SUBMITTED-never-verified timeout policy.

### SV4 — Clarified Understanding

Four collapses land: (A1) exactly-once = unique-constraint + row-lock (both); (A2) the key is per-jump (settle once); (A3) commission is the user's pricing call, with the invariant fixed regardless; (A4) the trigger-set is enumerated and complete. What's clear: **the engine is a structurally-enforced, per-jump, conservation-checked release that always settles — and the only open product knob is commission.**

---

## Phase 4 — Degrees-of-Freedom Reduction

**Now fixed:**
- **Exactly-once** = a per-jump unique settlement key (DB constraint) + a row-lock. (schema change)
- **Unit** = per-jump release from the per-task hold; **conservation** = Σreleases ≤ hold, checked per-task under the lock.
- **Refund** = a new `REFUND` (+1) type. (schema change)
- **Atomicity** = one DB transaction per settlement (rides the existing discipline).
- **Completeness** = the enumerated trigger-set; no terminal state strands money.
- **Finality** = one-way at launch; DISPUTED = the claw-back hook (deferred).
- **The invariant** held-per-jump = net + commission holds for any commission model.

**Eliminated:** Python-only idempotency; per-(jump,outcome) keys; reusing DEPOSIT for refunds; a settlement that can pay-and-refund; any terminal state with no settlement path.

**Open (for the user / deferred):** the **commission model** (rate, on-top-vs-off-top — USER); the **SUBMITTED-never-verified timeout** (deferred); the **crypto send-vs-ledger ordering** (deferred — the rail).

### SV5 — Constrained Understanding

The engine reduces to one well-defined operation — `settle(jump | task-closure)` — that, under a row-lock, idempotently (DB-enforced) releases the correct share, never exceeding the hold, in one transaction, for every terminal path. Two schema additions (the unique key + the REFUND type) and one product decision (commission) are all that's genuinely open.

---

## Phase 5 — Conceptual Stabilization

### SV6 — Stabilized Model

**The settlement engine is a structurally-enforced, per-jump, conservation-checked release that settles every terminal path exactly once — and the database, not the application, is the guarantee.**

- **The should-be (three invariants + two properties):**
  1. **Exactly-once** — a **per-jump unique settlement key** (a DB constraint the database refuses to double-insert) + a **row-lock** at release. The key is per-jump, so a jump settles **once — pay *or* refund, never both.**
  2. **Conservation** — Σ(releases for a task) ≤ the task's hold; checked per-task under the lock (no stored field — computed from the ledger).
  3. **Completeness** — every terminal state settles: VERIFIED→pay; REJECTED/FORFEITED/submission-expiry/unfilled-slots→refund; CANCELLED→refund-remaining; DISPUTED→hold. **No money is ever stranded.**
  - **Atomicity** — one settlement = one DB transaction (write PAYOUT+COMMISSION or REFUND + the unique key together; rides the existing per-request commit). On points the `send` is a no-op, so the ledger row *is* the settlement.
  - **Finality** — one-way at launch; a wrong verdict → DISPUTED → claw-back (deferred).

- **The shouldn't-be (each a violated invariant):** pay-twice (no unique key → the #1 gap); pay-AND-refund (key not per-jump); over-release (no conservation check); non-atomic (multi-transaction, partial write); money-stuck (a terminal path with no settlement); float money math (already avoided — Numeric); Python-only idempotency (a race slips past).

- **The gaps, resolved:**
  - **Schema (engineering, do it):** add a **per-jump unique settlement key** + a **`REFUND` (+1) type** (one migration).
  - **Mechanism (engineering):** the conservation query + the row-lock; the enumerated trigger-set.
  - **Product (the ONE user decision):** the **commission model** — recommend off-the-top with a configurable rate; the invariant `held-per-jump = net + commission` holds regardless.
  - **Deferred:** the SUBMITTED-never-verified timeout; the crypto send-vs-ledger ordering.

**How SV6 differs from SV1:** SV1 saw "pay/refund, exactly once." SV6 makes it precise and **structural**: exactly-once is *two* DB mechanisms (a per-jump unique constraint + a row-lock), the unit is the jump drawing from the per-task hold under a conservation check, completeness is an enumerated obligation (no stranded money), and the only genuinely-open thing is the commission *pricing* model — everything else is engineering you can default. The headline correction: **the database enforces exactly-once, not the code.**

---

## Telemetry

- SV1→SV6 delta: large (pay-once → structurally-enforced per-jump conservation engine with a DB-level guarantee).
- Perspective saturation: 6 perspectives; Risk (the anti-patterns), Technical (the two-mechanism exactly-once), Strategic (the crypto send ordering) each produced new anchors. Reached.
- Ambiguity resolution: 4 collapsed; 3 explicit OPENs (commission rate/model = USER; submitted-timeout + crypto-ordering = deferred).
- Failure modes checked: Clean-resolution (A1 exactly-once resisted the "row-lock is enough" easy answer on structural grounds — retry-after-commit); Status-quo bias (did not assume the existing SIGN map's COMMISSION=−1 settles the commission question — flagged it as the user's pricing call); Anchor-dominance (the conservation anchor was stress-tested by the per-(jump,outcome)-key counter).
