# Innovation — Admin Dashboard (structural layer)

## User Input

> Consume sensemaking.md + decomposition.md + surfacing.md. STRUCTURAL layer — non-obvious MOVES/REFRAMES on the structural design (4 schema-deltas + the verdict→release recoupling + the seams), grounded in the codebase. Push on: the `_SIGN` landmine (make the sign intrinsic); the double-entry generalization (record_transfer as the general money primitive); named accounts (escrow/revenue/system as real reserved Users); dedicated-vs-reused dispute types; release-config right-sizing (always-manual vs bool vs policy); the recoupling as a state machine. Leverage double-entry accounting, enum-carries-its-metadata, + the codebase's own primitives. 7 mechanisms × generic/focused/contrarian; assembly check.

## Seed + Methodology-Mode

- **Seed (dissatisfaction + collision):** the sensemaking design is sound but has one sharp landmine (the `_SIGN` desync) and one big shadow (the double-entry generalization lurking behind the dispute transfer) — is there a cheap hardening and a right-sized line between NOW and the eventual accounting architecture?
- **Inherited mode:** Standard default (full 7, balanced). **Alternative:** Contrarian-rethink (the task seeds several contrarians). **What follows under the alternative:** more aggressive challenges to the sensemaking deltas — useful, but the deltas are code-grounded and the task wants generic+focused too. **Decision:** DEFAULT (Standard, full 7 — generic/focused/contrarian each).

---

## Phase 2 — Generate (7 mechanisms × generic / focused / contrarian)

### 1. Combination (G)
- **generic:** Dispute + the existing `close_out` → both are "the operator resolves a task's money off the happy path" → a unified operator-money-correction service.
- **focused:** `record_transfer(from, to, amount)` + the named accounts → a core where **settle = transfer(escrow→jumper)**, **refund = transfer(escrow→launcher)**, **commission = transfer(jumper→revenue)**, **dispute = transfer(loss-bearer→beneficiary)**. One primitive, every case.
- **contrarian:** operator + a generic adjustment → the dispute-resolve is just ONE button on a general "operator adjustment" tool (move money X→Y, reason=R); disputes aren't special — they're a reason-tag.

### 2. Absence Recognition (G)
- **patch-level:** `ledger._SIGN` is a SEPARATE dict from `PaymentType` — the absent thing is "the sign living WITH the type." A new type can be added with no sign → silent breakage (the I-3 landmine).
- **redesign-level:** designed from scratch, money rows would be DOUBLE-ENTRY — the sign is the *direction of a leg* (debit/credit), not a per-type constant; the `_SIGN` dict wouldn't exist.
- **already-present-in-different-form:** the codebase ALREADY has the double-entry test oracle (`test_settlement`) asserting conservation — the invariant EXISTS in tests; what's absent is the *structural* enforcement (intrinsic sign would catch the omission at definition, not just in a test run).

### 3. Domain Transfer (G)
- **native (the codebase's own patterns):** `commission_rate` per-task stamp → `auto_release` stamps identically; `require_operator` → `require_operator(action)` — both already in the design (native reuse).
- **focused (double-entry accounting):** every money event is a balanced TRANSFER between two accounts. Import: model escrow/revenue/system as accounts → settle/refund/commission/dispute all become transfers; **conservation becomes STRUCTURAL** (every txn balances) instead of a derived check (Σ ≤ hold).
- **contrarian (event-sourcing):** the ledger is already an append-only event log; balances are projections; a dispute is a compensating event → reinforces append-only but adds no NEW structure (convergence with the existing model).

### 4. Extrapolation (G)
- **generic:** as disputes scale + go multi-party, a general transfer/adjustment primitive pays off vs N bespoke flows.
- **focused:** as money-event types multiply (withdrawals, crypto deposits, fees, chargebacks), the `_SIGN` dict grows and the landmine recurs EACH time → intrinsic-sign's value compounds.
- **contrarian:** extrapolated forward, `record_transfer` + named accounts IS standard double-entry bookkeeping — the design's endpoint is the accounting architecture (so it's the eventual target, maybe not now).

### 5. Lens Shifting (F)
- **generic:** under "real money + an auditor reads the ledger," **dedicated** `DISPUTE_DEBIT/CREDIT` types win (a dispute reversal is legible as such, not masked as a withdrawal/deposit).
- **focused:** under "minimize change to the just-built engine," **reuse + the reserved-system-User** (no engine edit) wins; the double-entry refactor loses (too invasive now).
- **contrarian:** under "the engine gets rewritten for the TON crypto rail anyway (step 9)," the double-entry refactor is cheap *relative to the coming rewrite* — do it then, while bundling.

### 6. Constraint Manipulation (F)
- **ADD "no PaymentType may exist without a sign":** forces intrinsic-sign — a single definition where type↔sign are inseparable, or a startup/test assertion that `_SIGN` is TOTAL over `PaymentType`.
- **ADD "every money txn must balance to zero":** forces named accounts — `ESCROW_HOLD` would CREDIT a real escrow account instead of vanishing as a −1 on the owner (the invasive double-entry generalization).
- **REMOVE "release must be configurable":** → always-manual at launch, no flag; add config when a trusted-task-type case actually appears (right-sizing contrarian).
- **REMOVE "the system is a single account":** → named accounts (escrow/revenue/reserve/system as distinct reserved Users) — the plural money-positions become real.

### 7. Inversion (F) — depth-checked
- **L1:** "add DISPUTE_DEBIT/CREDIT types" → "add NO types; reuse WITHDRAWAL/REFUND" (component workaround; loses audit-distinctness).
- **L2 (system):** "the sign is a property of the TYPE" → "the sign is a property of the LEG (debit/credit)" — a money row IS a debit or credit leg of a balanced transfer; the `_SIGN` dict disappears because direction is structural. (System-level: the ledger is double-entry; types become categories, not sign-carriers.)
- **L2 (release, existence-axis):** "release is configurable" → "release needs ZERO config at launch" (always-manual) — competes with the bool.
- **L2 (recoupling):** "the jump status implies paid" → "payment is a SEPARATE fact (the Settlement); the jump status is about WORK, not MONEY" → keep the jump state machine minimal; money is a parallel fact. (System-level: decouple work-state from money-state — the design's direction.)

---

## Inherited Frame Audit

- **Seed central assumption (from sensemaking):** "the 4 deltas are SMALL RECOMBINATIONS; reuse existing primitives."
- **Challenged in the set?** YES — the double-entry generalization (3-focused, 6-ADD-balance, 7-L2-system, 4-contrarian) challenges "small recombination" by proposing an invasive unification; the always-manual contrarian (6-REMOVE) challenges "auto_release is needed." → **audit does not fire.** The challenges are integrated below (right-sized into a NOW/GRADUATION split), not suppressed.

---

## Phase 3 — Test (survivors) + dispositions

**S1 — Intrinsic sign (kill the `_SIGN` landmine).** *Make the sign inseparable from the PaymentType — define it WITH the type, or assert at startup/test that `_SIGN` is total over `PaymentType`.*
- Novelty: yes (today `_SIGN` is a separate dict). · Scrutiny: survives — cheap; eliminates the entire I-3 bug class (the decomposition's highest-risk hidden coupling). · Fertility: high (every future money-type is safe). · Actionability: yes (small — a totality assertion is ~3 lines + a test). · Mechanism-independence: absence(patch+redesign) + constraint-ADD + inversion-L2 + extrapolation. **Converged (4).** → **ACTIONABLE (NOW)** — the cheapest high-value hardening; it should be ADDED to the sensemaking design.

**S2 — The double-entry generalization (record_transfer + named accounts).** *Every move is a balanced transfer between accounts (escrow/revenue/system real).*
- Novelty: high. · Scrutiny: survives as a TARGET but prosecution is STRONG — it rewrites the just-built single-entry-ish engine (`ESCROW_HOLD` is −1 on owner with no escrow credit; making it double-entry changes settle/fund/close_out + the oracle). · Fertility: very high (the eventual accounting architecture). · Actionability: yes but BIG/invasive. · Mechanism-independence: combination + domain-transfer + constraint-ADD + inversion-L2 + extrapolation. **Converged (5).** → **SPLIT:** **S2a** (`record_transfer` as a general `from→to` primitive, used NOW for disputes only — right-sized) = **ACTIONABLE (NOW)**; **S2b** (full double-entry refactor; escrow/revenue real; `_SIGN` retired) = **RESEARCH-FRONTIER / DEFERRED** (the target; cheapest to adopt at the TON-rail rewrite, step 9).

**S3 — Named accounts.** *escrow/revenue/system as real reserved-User accounts.*
- Scrutiny: SPLITS — the **system** account (disputes, G3) is right-sized NOW (forced); making **escrow + revenue** real accounts is the invasive part (= S2b). · Mechanism-independence: combination + constraint-REMOVE + domain-transfer. → **system account = ACTIONABLE (NOW, already in the sensemaking design)**; **escrow/revenue-as-accounts = DEFERRED** (with S2b).

**S4 — Dispute types: dedicated vs reused.** *DISPUTE_DEBIT/CREDIT pair vs reuse WITHDRAWAL/REFUND.*
- Scrutiny: under the real-money/auditor lens, dedicated wins (audit-distinct). The reuse contrarian loses (a dispute masked as a withdrawal corrupts the audit trail). · *Emergent:* with S2b's leg-model, the fork DISSOLVES into a single `TRANSFER` type with leg-signs — but that needs the leg-model (S2b). → **NOW: dedicated `DISPUTE_DEBIT/CREDIT` pair** (works with today's `_SIGN`-per-type) = **ACTIONABLE**; the unified-`TRANSFER`-type = **DEFERRED** (with S2b).

**S5 — Release right-sizing.** *always-manual vs bool `auto_release` vs policy-object.*
- Scrutiny: always-manual CONTRADICTS the user's resolved G1 ("configurable"); policy-object is premature (YAGNI). The **bool** honors configurable without a policy engine. · → **the bool `auto_release` is right-sized** = **ACTIONABLE** (confirms sensemaking; both contrarians killed — always-manual on the G1-contradiction, policy on YAGNI).

**S6 — Decouple work-state from money-state (the recoupling).** *The jump status is WORK; the Settlement is the MONEY fact — don't add money states to the jump.*
- Scrutiny: survives (it's the Settlement-as-marker insight, system-level). · Mechanism-independence: inversion-L2 + the sensemaking K-1. → **ACTIONABLE** — confirms/sharpens the recoupling: NO new jump status; the Settlement IS the money-state.

---

## Assembly Check — the two-tier architecture

The survivors assemble into a **NOW / GRADUATION** split that right-sizes the double-entry shadow:

> **NOW (this build — the sensemaking design + ONE hardening + ONE framing):**
> the 4 deltas as sensemaking resolved them, PLUS **S1 intrinsic-sign** (assert `_SIGN` total over `PaymentType` — kills the I-3 landmine), with the dispute transfer built as a **general `record_transfer(from, to, amount, reason)` primitive** (S2a) rather than a dispute-only hack — so the GRADUATION is incremental — and the **work-state / money-state decoupling** made explicit (S6: no money states on the jump). Release = the bool (S5); dispute types = the dedicated pair (S4-now); system = the reserved User (S3-system).
>
> **GRADUATION (deferred — the eventual accounting architecture, bundle with the TON-rail rewrite):**
> full **double-entry** (S2b): `record_transfer` becomes THE money primitive; escrow + revenue + system are all real accounts; a money row carries its leg-sign (debit/credit) so the `_SIGN` dict retires; settle/fund/refund/commission/dispute all unify as transfers (S3-full, S4-unified). Conservation becomes structural (every txn balances) instead of a derived check.

**Emergent value (beyond the sum):**
- The single highest-value NOW addition the sensemaking missed: **S1 intrinsic-sign** — ~3 lines that permanently close the decomposition's worst landmine (I-3).
- The key STRATEGIC framing: **build `record_transfer` as a general `from→to` primitive now (even for disputes only)** — it's the first brick of double-entry, so the eventual graduation is incremental, not a rewrite-from-scratch. A dispute-only hack would have to be thrown away.
- The double-entry generalization is correctly **named and deferred** (not silently dropped, not prematurely built) — its natural adoption point is the crypto-rail rewrite where the engine is touched anyway.

**The most leverage-rich reframe a plain reading misses:** *the dispute transfer is not a special case to bolt on — it's the marketplace's first `record_transfer`, and `record_transfer` is the seed of double-entry. Design it general, and every future money correction (and the eventual accounting rewrite) grows from it instead of around it.*

---

## Telemetry

- Generators: 4/4 (Combination, Absence, Domain-transfer, Extrapolation). Framers: 3/3 (Lens, Constraint [ADD+REMOVE both], Inversion [L2 on 3 axes]).
- Convergence: **YES** — S2 converges across 5 mechanisms; S1 across 4; the NOW/GRADUATION assembly is multi-mechanism. High confidence.
- Survivors tested: 6/6 (5-test each).
- Inherited Frame Audit: did not fire (the "small recombination" frame was challenged by the double-entry candidates and integrated as the GRADUATION tier).
- Failure modes observed: none — Survival-bias guarded (the uncomfortable invasive candidate, full double-entry, was NOT killed for discomfort; it survived as a named DEFERRED graduation).
- **Overall: PROCEED** — full coverage, strong convergence; one cheap NOW hardening (intrinsic-sign) added, the double-entry shadow right-sized into a named graduation, and the dispute primitive reframed as the general first brick.
