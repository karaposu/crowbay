# Decomposition — Admin Dashboard (structural layer build)

## User Input

> Consume sensemaking.md + surfacing.md. STRUCTURAL layer. Decompose the BUILD of the stabilized surface (SV6) into coupling map / question-tree / interface map / dependency order. Candidate pieces: RELEASE thread (G1), SYSTEM ACCOUNT (G3), TRANSFER PRIMITIVE (G2), DISPUTE entity+lifecycle (G2), READ DETAIL VIEWS, SEAMS. Surface the hidden coupling (transfer⟂_SIGN; dispute⟂system-account; release-default⟂existing-tests; commission-ripple⟂oracle). Distinguish BUILT / NEW / FLAGGED. Order by dependency.

**Decomposing a BUILD** (not a meaning). Pieces are buildable units (model/service/router/migration). Verification = "this piece is done when…".

---

## Step 1 — Coupling Topology (the coupling map)

**Candidate pieces:** P1 release-thread · P2 system-account · P3 transfer-primitive · P4 dispute-entity+lifecycle · P5 read-detail-views · P6 seams.

**Coupling readings (change-A → change-B?):**

| Pair | Strength | Why |
|---|---|---|
| **P3 transfer-primitive ↔ `ledger._SIGN` (BUILT)** | **STRONG — the landmine** | Every `PaymentType` MUST have a `_SIGN` entry, or `balance()` silently omits it and money math breaks. Adding `DISPUTE_DEBIT/CREDIT` without `_SIGN` entries = a silent balance-correctness bug. Intra-P3, but the coupling is to the *built* ledger. |
| **P4 dispute ↔ P3 transfer-primitive** | **STRONG** | `resolve_dispute` IS an operator-directed transfer — it calls P3's balanced-pair function. P4 cannot resolve without P3. |
| **P4 dispute ↔ P2 system-account** | **STRONG (conditional)** | The "system eats the loss / pays" option references the reserved system `User`. The *system-party path* of P4 needs P2; the jumper↔launcher paths don't (see I-7). |
| **P1 release-default ↔ the EXISTING money-loop tests** | **MODERATE — the test ripple** | Making the global default MANUAL changes today's auto-settle behavior. The existing `test_money_loop`/`test_settlement` verdict-pays tests assume auto-settle → they break unless they set `auto_release=True` or the test default stays auto. |
| **commission-ripple (FLAGGED) ↔ P2 + `settle_jump` + the double-entry oracle** | **STRONG (cross-cutting, optional)** | Option (a) — commission credits the system account — edits the *just-built* `settle_jump` and the oracle test. This is a flagged option ON P2, not a piece. |
| **P5 system-account-view ↔ P2** | **MODERATE** | The system-account position reads the reserved User's balance → needs P2. The user-detail/task-detail sub-views are independent. |
| **P1 ↔ P4** | **NONE** | The release thread (G1) and the dispute cluster (G2) are independent subsystems. |
| **P6 seams ↔ everything** | **WEAK** | Audit-face reads existing `AuditEvent` (independent); `require_operator(op, action)` is a signature refactor (touches every gated endpoint cosmetically, but the `action` is ignored now). |

**Clusters & valleys:**
- **The dispute cluster (peak):** P2 + P3 → P4 — internally tight (P4 needs both), externally separable. The big new subsystem.
- **The release thread (peak):** P1 — self-contained (G1), coupled outward only to the built verdict + the test suite.
- **The additive reads (low):** P5 — mostly independent (system-account-view → P2).
- **The seams (low):** P6 — independent / design-only.
- **Clean cuts:** P1 | {P2,P3,P4} | P5 | P6.

---

## Step 2 — Boundaries (top-down)

Six pieces:
- **P1 · Release thread** (G1): `Task.auto_release` + global default + `rule_jump` caller-branch + `release_jump` + release endpoint + release queue + migration.
- **P2 · System account** (G3): `SYSTEM_USER_ID` config + seeded reserved `User` + a getter.
- **P3 · Transfer primitive** (G2): `DISPUTE_DEBIT/CREDIT` types (+ `_SIGN` entries) + `Payment.dispute_id` + a balanced-pair record function + migration.
- **P4 · Dispute entity + lifecycle** (G2): `Dispute` model + migration + open/resolve services + dispute endpoints + dispute queue.
- **P5 · Read detail views**: user-detail + task-detail + system-account position.
- **P6 · Seams**: audit-face endpoint shape + `require_operator(op, action)`.

The FLAGGED user-decisions are LOCATED on pieces: commission-ripple @ P2; DB-backstop @ P3; refund-gate @ P1; partial-amount + user-opened @ P4.

---

## Step 3 — Validate Boundaries (bottom-up)

Irreducible atoms and where they land:
- "a payment type has a sign" → P3 (the `_SIGN` entry is part of adding the type) ✓.
- "a balance is a user's signed-sum" → reused; the system account is just a User (P2) ✓.
- "money moves exactly once" → P4's resolve reuses the status-lock pattern; P1's release reuses the Settlement-unique anchor ✓.
- "a jump is paid iff a Settlement exists" → P1's "unreleased" query ✓.

**Disagreement check:** Does any boundary split a tight atom? The P3↔P4 boundary is the one to watch — the transfer primitive and the dispute resolution are nearly one flow. Validation: they answer different build-questions (P3: "what's the conservation-safe transfer mechanism?" — a ledger concern, reusable beyond disputes; P4: "what's the dispute lifecycle + the operator's resolve action?" — an entity/endpoint concern). Splitting them keeps P3 a clean, testable ledger primitive (conservation tested in isolation) that P4 consumes. Confidence: HIGH. All other boundaries: top-down & bottom-up agree.

---

## Step 4 — Question Tree (pieces as questions + verification)

**P1 — Release thread.** *How does configurable release work structurally?*
- ✓ Verify: [ ] `Task.auto_release` (bool) + global `SETTLEMENT_AUTO_RELEASE` (default False/manual at launch), stamped at funding; [ ] `rule_jump` branches — auto → `settle_jump` inline (today), manual → mark VERIFIED + defer; [ ] `release_jump(jump)` settles a VERIFIED jump with no Settlement; [ ] `GET /admin/worklist/releases` (VERIFIED-no-Settlement) + a release endpoint; [ ] **the existing auto-settle tests still pass** (updated to set `auto_release` or the test default kept auto). [ ] `settle_jump` UNCHANGED.
- ◐ FLAG (refund-gate): does `auto_release` gate refunds too, or only payouts? (lean: payouts only.)

**P2 — System account.** *What is the system account structurally?*
- ✓ Verify: [ ] `SYSTEM_USER_ID` config; [ ] a seeded reserved `User` (seed/migration); [ ] a `system_user(db)` getter; [ ] `ledger.balance(system_id, coin)` works unchanged.
- ◐ FLAG (commission-ripple): does COMMISSION credit this account (revenue real; touches `settle_jump`+oracle) or stay virtual (account goes negative on absorption)? (recommend virtual-first.)

**P3 — Transfer primitive.** *What is the conservation-safe operator-directed transfer?*
- ✓ Verify: [ ] `PaymentType += DISPUTE_DEBIT (−1), DISPUTE_CREDIT (+1)` **AND both in `ledger._SIGN`**; [ ] `Payment.dispute_id` (nullable FK) + migration; [ ] a `record_transfer(db, *, from_user, to_user, amount, dispute_id, coin)` that writes the balanced pair in one txn; [ ] a test: debit+credit sum to zero (conservation) + the two parties' balances move by ∓amount.
- ◐ FLAG (DB-backstop): add a partial-unique constraint "one transfer per dispute_id" as a backstop to P4's status-lock? (lean: yes — money code.)

**P4 — Dispute entity + lifecycle.** *What is the Dispute and how is it resolved exactly once?*
- ✓ Verify: [ ] `Dispute` model (id, jump_id, task_id, opened_by, status, amount, reason, loss_bearer, beneficiary, timestamps) + migration; [ ] `open_dispute` (operator) ; [ ] `resolve_dispute(operator, dispute, loss_bearer, beneficiary)` — row-lock + status guard (open→resolved) + `record_transfer` (P3) with the system party resolved via P2; [ ] `GET /admin/worklist/disputes` + `POST /admin/disputes/{id}/resolve`; [ ] double-resolve → 409 (exactly-once).
- ◐ FLAG (partial / user-opened): partial amounts + launcher/jumper-opened disputes = FORWARD.

**P5 — Read detail views.** *What additional reads does the seat expose?*
- ✓ Verify: [ ] `GET /admin/users/{id}` (their payments/jumps); [ ] `GET /admin/tasks/{id}` (its jumps/settlements); [ ] the system-account position in `/admin/overview` (reads P2's balance). All pure derived reads.

**P6 — Seams.** *What shape do the FORWARD seams take (design, not build)?*
- ✓ Verify: [ ] the audit-face contract (`GET /admin/audit` over existing `AuditEvent`, paginated/filterable) — specified, buildable now-or-forward; [ ] `require_operator(op, action="...")` signature (action ignored now = the role hook later); [ ] both documented explicitly as seams.

---

## Step 5 — Interface Map (what flows between pieces)

| Interface | Source → Target | What flows | Dir |
|---|---|---|---|
| **I-1** | P3 → P4 | the `record_transfer` balanced-pair function — P4's resolve calls it | one-way |
| **I-2** | P2 → P4 | the reserved system `User` (`SYSTEM_USER_ID`) — the "system" party | one-way |
| **I-3 (LANDMINE)** | P3 → `ledger._SIGN` (BUILT) | the *assumption* every PaymentType is in `_SIGN`. P3 MUST add both new types or `balance()` silently breaks. *Assumption-not-data coupling.* | one-way |
| **I-4 (TEST RIPPLE)** | P1 → the BUILT verdict service + the existing tests | `rule_jump` modified to branch; the global default flips to manual → existing auto-settle tests must set `auto_release`/keep an auto test-default. | bidirectional |
| **I-5** | P2 → P5 | the system-account balance — the overview/position view reads it | one-way |
| **I-6 (FLAGGED, optional)** | commission-ripple → P2 + `settle_jump` + the oracle | option (a) makes COMMISSION a transfer-to-system; touches settled code + the oracle test | bidirectional |
| **I-7 (CONDITIONAL)** | P4 (system-party path) → P2 | only the loss-bearer/beneficiary = "system" path needs P2; the jumper↔launcher paths are P2-independent. So P4-minus-system-option can ship before P2. | one-way (conditional) |

**Assumptions-not-data check (hidden coupling hunt):**
- I-3 is the load-bearing hidden coupling: a naive build adds the enum values + the migration and *forgets* `_SIGN` — the rows exist, the migration passes, the tests for the new types might pass, but **every other balance silently excludes the dispute rows**. The verification criterion "AND both in `_SIGN`" on P3 is the guard.
- I-4: the test ripple is hidden in "change the default" — flipping the global default to manual is not a no-op for the existing suite.

---

## Step 6 — Dependency Order

**Foundational → dependent:**

1. **P2 (system account) + P3 (transfer primitive)** — parallel; both small; independent of each other. (P3 carries the `_SIGN` landmine.)
2. **P4 (dispute)** — depends on P3 (the primitive, I-1) + P2 (the system party, I-2/I-7). *Build-order option:* P4-minus-system-party can ship after P3 alone (I-7), then add P2 + the system option.
3. **P1 (release thread)** — INDEPENDENT of the dispute cluster; depends only on the BUILT verdict/settlement; carries the test ripple (I-4). Parallel to everything.
4. **P5 (read detail views)** — independent; the system-account-view sub-part depends on P2 (I-5).
5. **P6 (seams)** — independent; design-only.

**No circular dependencies.** The one hard chain is **P2 + P3 → P4**. P1, P5, P6 run in parallel.

**Recommended build order (for the finding's Next Actions):** P1 (release — self-contained, unblocks the payment-release queue the user asked about, smallest) → then the dispute cluster (P3 → P2 → P4) → P5/P6 anytime. The **commission-ripple (I-6) is decided before P2 hardens** (it changes whether P2 also touches `settle_jump`).

---

## Step 7 — Self-Evaluation

| Dimension | Verdict | Note |
|---|---|---|
| **Independence** | PASS | Each piece buildable alone; cross-needs captured as I-1…I-7. P4 is the one piece needing two others (P2+P3), via explicit interfaces. |
| **Completeness** | PASS | P1–P6 cover the whole SV6 surface (release / system-account / transfer / dispute / reads / seams). The 4 flagged decisions are LOCATED on pieces (commission@P2, backstop@P3, refund-gate@P1, partial/user-opened@P4). |
| **Reassembly** | PASS | P1+P2+P3+P4+P5+P6 + interfaces reconstruct the exposed surface (endpoints + the 4 deltas + recoupling + seams). |
| **Determination-mechanism check** | PASS | The runtime determinations are owned: the auto/manual branch (P1, in `rule_jump`); "verified-unreleased" (P1, the VERIFIED-no-Settlement query); the dispute exactly-once (P4, the status-lock). None presupposed. |
| **Balance** | PASS | The dispute cluster (P2+P3+P4) is the bulk — but that's the genuine locus of new work (the one new subsystem), not imbalance-by-artifact. P1 medium; P5/P6 small. |
| **Interface clarity** | PASS | 7 interfaces explicit; the two hidden ones named (I-3 the `_SIGN` landmine, I-4 the test ripple) + the conditional I-7 (P4-minus-system can precede P2). |
| **Confidence** | HIGH (all boundaries top-down/bottom-up agree) | The P3↔P4 cut is the one watched; carried as I-1. |

**Self-assessment: PASS (3 minimum + 7 full).** The build cleanly separates the independent RELEASE thread (P1) from the DISPUTE cluster (P2+P3→P4) from the additive reads/seams (P5/P6), with the four flagged decisions located on their pieces. The headline findings: the **`_SIGN` landmine** (I-3 — adding a PaymentType without its sign silently breaks balances) and the **release-default test ripple** (I-4 — flipping to manual breaks existing auto-settle tests). Build order: P1 first (self-contained), then P3→P2→P4, decided after the commission-ripple flag.
