# Route-Map — Task Funding + Escrow-Hold

## User Input

territory: `/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_02-26__task-funding-escrow-hold/` (this inquiry's artifacts — `_branch.md` + the six discipline outputs: articulate_simple, surfacing, sensemaking, decomposition, innovation, critique). goal: "a deep design spec of task funding + escrow-hold (the inbound side — how a Launcher's budget is deposited, matched to a specific task, and held until settlement) within the settled public-real-money / off|points|real_crypto / custodial / single-rail-per-task / TON-first / two-phase-hold frame — the deposit→task reconciliation mechanism, the escrow-hold state model, the Launcher funding flow on bot+web, points-vs-crypto, and the integrity/refund/expiry edge cases — serving ship-readiness / money-integrity / conversion / de-risk-reconciliation." Save the route-map to `…/routelister.md`; the persistent index lives at `…/_route.md` (fresh — created this run).

---

## Map Header

- **Mode:** root / project-space (breadth) · **Entry:** fresh
- **Identities enumerated:** 14 · **High-priority:** 8 · **Excluded:** 6
- **At-a-glance:** the onward field is **8 build-routes** (DEVELOP/DEEPEN/PURSUE-SEED — the 7 decomposition pieces + the invoice object) and **5 sharpen-routes** (TEST/REFINE — the quarantined API, the integrity-chain validation, the funding-mix, the finality threshold, commission-in-escrow), plus **1 deferred graduation** (per-task addresses). The critical path the inquiry settled: **R8 → R4 → R3 → R2** (model → escrow → watch → reconcile-and-gate); **R7 (points)** is the recommended de-risking first build; **R10 (TON-Connect validation)** gates R5's primary path.

---

## Route Index

| # | Direction | grain | kind | engagement-type | Priority | Conf |
|---|---|---|---|---|---|---|
| R1 | the invoice / expected-deposit object | project-space | teleological | DEVELOP | HIGH | MED-HIGH |
| R2 | the reconciler + funded-gate (the integrity core) | project-space | teleological | DEVELOP | HIGH | HIGH |
| R3 | the deposit watcher (two-mode, native TON + jetton) | project-space | teleological | DEVELOP | HIGH | MED-HIGH |
| R4 | the escrow ledger ops (`escrow_hold` + refund + settlement-transfer interface) | project-space | teleological | DEEPEN | HIGH | HIGH |
| R5 | the funding flow / UX (TON-Connect-primary + fallback, bot+web) | project-space | teleological | DEVELOP | HIGH | MED |
| R6 | the operator queue (unmatched-deposit backstop) | project-space | teleological | DEVELOP | MED | HIGH |
| R7 | the points-funding path (the mock-money build/test backend) | project-space | teleological | DEVELOP | MED-HIGH | HIGH |
| R8 | the Task lifecycle + funding-gate model change | project-space | teleological | DEVELOP | HIGH | HIGH |
| R9 | per-task deposit addresses (the no-comment graduation) | project-space | teleological | PURSUE-SEED | LOW | LOW-MED |
| R10 | the TON-Connect funding API validation (the quarantine) | project-space | epistemic | TEST | HIGH | LOW |
| R11 | the money-integrity chain (no false-funded path) | project-space | epistemic | TEST | HIGH | HIGH |
| R12 | the funding-mix ratio (TON-Connect-capable vs exchange-originated) | project-space | epistemic | TEST | MED | LOW |
| R13 | the finality / confirmation threshold | project-space | epistemic | REFINE | MED | MED |
| R14 | commission-in-escrow (held=budget vs +commission upfront) | project-space | epistemic | REFINE | MED | MED |

---

## Per-Route Records

### R1 — the invoice / expected-deposit object
- **Goal:** the funding spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build the central data structure innovation surfaced — an expected-deposit `{task, amount, rail, comment, deadline}` the platform issues and the Launcher pays.
- **WHY:** innovation's headline (E1, the convergent finding) — the invoice unifies matching (a join on it), the gate (its amount), idempotency (tx-hash key), expiry (its deadline), and stray/refund (no-invoice = stray) into one object; the critique validated it as the grounded core's organizing structure.
- **Priority:** HIGH · **Confidence:** MED-HIGH (the reframe is clear; the exact schema is sketched, not built)
- **Guidance Mode:** compact
  - · "model it as the inbound parallel to a Stripe payment-intent" (bc the battle-tested pattern tells you the states: created → paid → confirmed → expired)
  - · "keep it DISTINCT from the `escrow_hold` row and from `Task.funding_status`" (bc those are three lifecycle stages — expected vs confirmed-held vs gate-flag — and merging them is the rework risk)
  - **Meaning-gaps:**
    - the invoice↔`escrow_hold`↔`Task.funding_status` boundary (3 structures) — high — building the wrong boundary causes cross-table rework
    - the invoice lifecycle + expiry-vs-finality-latency race — mid — a deposit in-flight at expiry must not become a stray (couples to R13)
    - per-rail comment/correlation field shape (native-TON comment vs jetton forward-payload) — mid — couples to R3

### R2 — the reconciler + funded-gate (the integrity core)
- **Goal:** the funding spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build the piece that, given a finalized deposit, decides which task it funds and whether the task is now truly funded — match + apply-gate + write-escrow + flip-status.
- **WHY:** decomposition's P2 (the integrity core + the heaviest piece); the critique's D1 Money-Integrity is the top-weighted dimension — this is where false-funded is prevented.
- **Priority:** HIGH · **Confidence:** HIGH (the gate rule is precisely specified)
- **Guidance Mode:** compact
  - · "encode the gate as: finalized ✓ + amount ≥ budget + matched-to-task + recorded-once + rail-matches" (bc that's the sensemaking-settled rule)
  - · "err toward NOT-funded on any doubt → the operator queue, never a false-funded" (bc false-funded is unrecoverable loss; false-unfunded is recoverable delay — the decisive asymmetry)
  - · "for invoice-paid deposits, matching is invoice-confirmation, not a search" (E2 — the genuine search only remains for the exchange/manual segment)
  - **Meaning-gaps:**
    - over-budget vs under-budget disposition (≥budget funds + refund excess; <budget queues) — mid — affects the queue rules
    - task-level idempotency (double-deposit for one task) distinct from tx-level (R3) — mid — both must be enforced

### R3 — the deposit watcher (two-mode, native TON + jetton)
- **Goal:** the funding spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build the piece that learns, reliably and once, that a finalized deposit arrived — emitting a deposit event `{sender, amount, comment, tx-hash, rail}`.
- **WHY:** decomposition's P1 (the other heaviest piece — chain I/O); the critique confirmed it is **two-mode** (E3): a targeted per-invoice finality poll for TON-Connect-paid deposits, AND a chain-watch on the platform wallet for the comment/exchange segment — the chain-watch mode is **not optional**.
- **Priority:** HIGH · **Confidence:** MED-HIGH (jetton detection + finality have unknowns)
- **Guidance Mode:** compact
  - · "launch on a TON-API poll for finalized incoming txs + parse the native comment; jetton-watch (USDT-on-TON) is the fast-follow" (bc TON-first / USDT-fast-follow)
  - · "idempotent per tx-hash; emit only on finalized, never mempool-seen" (bc the integrity chain's first two links)
  - **Meaning-gaps:**
    - native-TON comment vs USDT-jetton forward-payload comment parsing — mid — two code paths
    - the finalized-block threshold — couples to R13 — mid

### R4 — the escrow ledger ops
- **Goal:** the funding spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEEPEN
- **Movement:** extend the existing `Payment` ledger so held money is represented, refunded, and handed to settlement — an `escrow_hold` row earmarked to the task + carrying the sender; a refund path; the escrow→balance transfer interface.
- **WHY:** decomposition's P3 + innovation's E6 (one unified ledger); the critique **VALIDATED this against the codebase** — `src/db/models/payment.py:14 PaymentType.ESCROW_HOLD` already exists (this is DEEPEN of an established concept, not a from-scratch build).
- **Priority:** HIGH · **Confidence:** HIGH
- **Guidance Mode:** compact
  - · "reuse the `escrow_hold` `PaymentType`; keep escrow-hold a DISTINCT entry kind from the outbound two-phase-hold" (bc the frame-exit catch — they are sequential, differently-earmarked holds)
  - · "refund-to-sender is the default, with an operator-override (or Launcher-confirmed address) for exchange-originated senders" (bc refund-to-sender is unsafe when the on-chain sender is an exchange hot-wallet)
  - · "enforce the earmark invariant: a task's escrow moves only via the settlement transfer — never double-spent, never leaked to a user balance" (the critique's E6 caveat)
  - **Meaning-gaps:**
    - the escrow→balance settlement-transfer interface shape (seam to C3) — mid — it is the seam, defined here, called by settlement
    - who-pays-gas on a refund (the Launcher's mistake) — mid — an unresolved cost-ownership question

### R5 — the funding flow / UX
- **Goal:** the funding spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build how the Launcher pays with the least chance of error — a TON-Connect payment request (to+amount+comment pre-set) the Launcher approves, with comment/deep-link as the manual fallback, a pending→funded state, on bot + web.
- **WHY:** decomposition's P4; the _branch's conversion motivation (the Launcher's first money action). The critique **REFINED "primary"**: keep TON-Connect preferred but architect comment-fallback + operator-queue as first-class, since the exchange segment can't TON-Connect (depends on R10 + R12).
- **Priority:** HIGH · **Confidence:** MED (rests on the quarantined TON-Connect API)
- **Guidance Mode:** compact
  - · "server-driven, on the clarifier-card pattern; pin the rail in the request (no cross-rail)" (bc consistency + single-rail-per-task)
  - · "treat the comment/deep-link fallback as a first-class path, not the rare exception" (the critique's E7/E2 correction)
  - **Meaning-gaps:**
    - the TON-Connect `sendTransaction` request + proof shape — high — gates the primary path; quarantined (see R10)
    - bot vs web client parity for the approve flow — low — safely deferrable

### R6 — the operator queue
- **Goal:** the funding spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build the admin backstop for deposits the system can't auto-resolve — unmatched / under / over / wrong-rail / late — with match-to-task, refund, and resolve actions.
- **WHY:** decomposition's P5; sensemaking's KI3 (the operator queue is the irreducible backstop — the mechanism changes how many land there, never whether it exists). The critique made it first-class (the exchange segment routes here).
- **Priority:** MED · **Confidence:** HIGH (reuses `OPERATOR_USER_IDS` + the existing `held → operator → resolve` pattern)
- **Guidance Mode:** compact
  - · "reuse the operator role + the clarifier's operator-gated resolution shape" (bc it already exists in the codebase)
  - · "filter dust/spam out of the queue" (bc tiny junk deposits would clog it)

### R7 — the points-funding path (the mock-money build/test backend)
- **Goal:** the funding spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build the `points`-backend funding — an internal debit of the Launcher's points balance → an `escrow_hold` (in points) → instant-funded, with no watcher and no reconciler.
- **WHY:** decomposition's P6; innovation's E5. The critique **REFRAMED its role** (the load-bearing correction): `points` is the **mock-money build/test backend** that ships the lifecycle + ledger early and de-risks everything EXCEPT the reconciler — it is **NOT** a real-money-launch deferral (the user wants real money at launch, so the crypto reconciler stays on the launch critical path).
- **Priority:** MED-HIGH (the recommended FIRST build — it exercises the whole loop with zero chain risk) · **Confidence:** HIGH (trivial internal debit)
- **Guidance Mode:** compact
  - · "mirror the existing `CLARIFIER_BACKEND=off|mock|real` mock-first pattern" (bc `off|points|real_crypto` is the same shape — `points` is the mock rail for money)
  - · "use it to exercise create→fund→open→settle end-to-end before lighting up `real_crypto`" (bc it de-risks the lifecycle + ledger independently of the chain)

### R8 — the Task lifecycle + funding-gate model change
- **Goal:** the funding spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** change the `Task` model + launch path so funding precedes go-live — a `funding_status` (unfunded → funding_pending → funded → settled/refunded), the gated launch path, an unfunded-task expiry, a migration.
- **WHY:** decomposition's P7 (Tier-0 substrate); sensemaking's KI5 (the funded-gate is the real product change). The critique **VALIDATED the premise** — `src/schemas/task.py` has no funding fields and `bot/texts.py:150` confirms "tasks launch unfunded" today.
- **Priority:** HIGH · **Confidence:** HIGH
- **Guidance Mode:** compact
  - · "`funding_status` is a DERIVED gate flag, not the money source-of-truth (the ledger is)" (bc the wallet-linkage derived-ledger principle)
  - · "insert funding between create and open: create → funding_pending (not visible) → funded (visible to Jumpers) only when R2 confirms" (bc funding-precedes-visibility, the lifecycle change)
  - **Meaning-gaps:**
    - the funding-deadline / expiry value + the in-flight-at-expiry race — mid — couples to R1/R13
    - `is_funded` bool vs a full status enum — low — safely start minimal

### R9 — per-task deposit addresses (the no-comment graduation)
- **Goal:** the funding spec · **grain:** project-space · **kind:** teleological · **engagement-type:** PURSUE-SEED
- **Movement:** develop the surfaced-but-deferred alternative where a unique deposit address per task identifies the task (no comment needed) — HD/sub-wallet derivation.
- **WHY:** surfacing's M-PERTASK-ADDR; innovation's E9 (DEFERRED). The no-comment mechanism for chains/wallets that strip comments.
- **Priority:** LOW · **Confidence:** LOW-MED (HD-wallet derivation has unknowns)
- **Guidance Mode:** compact
  - · "watch the revival trigger from launch — if the exchange/comment-stripped segment (R12) is large, this graduates EARLY, not 'later'" (the critique's E9 caveat)

### R10 — the TON-Connect funding API validation (the quarantine)
- **Goal:** the funding spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** TEST
- **Movement:** validate the single load-bearing external dependency — that TON-Connect `sendTransaction` can carry a platform-constructed payment request (address + amount + immutable/defaulted comment) AND return a sender proof.
- **WHY:** the critique's D4 + frame-premise FP-b — the whole "matching becomes confirmation" (E2) + sender-capture-for-refund (C5) rests on this, and it is **un-citable from inside the inquiry** (no API access) → a quarantine, same shape as the outbound @wallet one.
- **Priority:** HIGH · **Confidence:** LOW (the point of the route is that it is unvalidated)
- **Guidance Mode:** compact
  - · "validate against the TON Connect SDK docs + a testnet round-trip" (bc structural argument can't lift the quarantine — only external evidence can)
  - · "the comment/deep-link fallback is the un-quarantined floor if it fails" (bc the design degrades gracefully — R5 isn't blocked)

### R11 — the money-integrity chain (no false-funded path)
- **Goal:** the funding spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** TEST
- **Movement:** validate the assembled integrity invariant end-to-end — that no deposit scenario can produce a false-funded task — against adversarial cases.
- **WHY:** sensemaking's KI6 (finalized + exact-amount + idempotent + earmarked) + the critique's D1 (top-weighted) + the false-funded-is-unrecoverable asymmetry — the invariant spans R2/R3/R4 and must be tested as a whole.
- **Priority:** HIGH · **Confidence:** HIGH (the invariant is well-specified)
- **Guidance Mode:** compact
  - · "build the adversarial test set: seen-not-final, under-budget, double-tx, wrong-rail, wrong-task, post-expiry-finalize" (bc each link prevents one specific corruption)
  - · "this is the regression suite the err-not-funded gate (R2) is verified against" (bc money-integrity-first is the house principle)

### R12 — the funding-mix ratio
- **Goal:** the funding spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** TEST
- **Movement:** measure how Launchers actually fund — TON-Connect-capable personal wallets vs exchange-originated deposits (comment-stripped, sender = exchange) — which decides whether "primary/fallback" is correctly assigned.
- **WHY:** the critique's Open flag + innovation's E7 — if the exchange segment dominates, the "fallback" (R5/R6/R9) carries the most volume and the architecture's emphasis inverts; it is currently **unmeasured**.
- **Priority:** MED · **Confidence:** LOW (an empirical question, no data yet)
- **Guidance Mode:** compact
  - · "the answer re-weights R5 (primary vs fallback) and pulls R9's graduation earlier or later" (bc it sizes the load-bearing fallback)

### R13 — the finality / confirmation threshold
- **Goal:** the funding spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** REFINE
- **Movement:** sharpen the exact confirmation depth before a deposit counts as final/funded (the calibration knob in R3/R2).
- **WHY:** sensemaking's Open item — TON finality is fast (~5s) but not instant; the threshold trades funding latency against reorg-safety, and an in-flight-at-expiry deposit depends on it.
- **Priority:** MED · **Confidence:** MED (the concept is clear; the exact value isn't)
- **Guidance Mode:** compact
  - · "calibrate against TON masterchain finality + a confirmations buffer; conservative at launch (low volume, small amounts)" (bc money-integrity-first; err toward not-funded)

### R14 — commission-in-escrow
- **Goal:** the funding spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** REFINE
- **Movement:** sharpen whether the held escrow amount = the budget (commission taken at payout) or budget + commission upfront.
- **WHY:** sensemaking's Open item — it sets the exact held amount (R1/R4) and **must agree with the settlement side** (C3, out of scope here); leans to held = budget, commission-at-payout.
- **Priority:** MED · **Confidence:** MED (leans one way, but the settlement side that must agree isn't built)
- **Guidance Mode:** compact
  - · "decide jointly with settlement (C3) so the held amount and the payout deduction agree" (bc a mismatch corrupts the escrow↔settlement seam)

---

## Excluded (candidate-concepts considered + rejected, with reasons)

| Candidate | Why excluded |
|---|---|
| **Re-deciding the settlement-backend shape / launch stance** | Settled upstream + explicit `_branch` NOT-list; engaging it advances nothing toward THIS goal (the funding spec). Routelister also excludes process/control-flow re-decisions (§1.3). |
| **The settlement / payout side (escrow→balance transfer, C3)** | The outbound seam; `_branch` NOT-list. R4 *exposes* the transfer interface, but settlement itself is C3's concept, not this inquiry's route. |
| **Wallet-linkage / withdrawal (the Jumper's payout destination)** | The prior inquiry's concept (the OUTBOUND side); this inquiry is INBOUND. Out of scope. |
| **The rail's on-chain SEND internals (the rail adapter)** | `_branch` NOT-list — funding consumes the rail's *receive/confirm* side; R4's refund *emits* to the send side, but the send internals are the rail's concept. |
| **KYC / identity (concept C8)** | `_branch` NOT-list — a separate concept. |
| **Dust/spam filtering** | Not a standalone identity — a sub-facet folded into R6 (the operator queue). |

---

## Telemetry

- **Mode:** root / project-space (breadth) · **Entry:** fresh (created `_route.md` this run)
- **Identities enumerated:** 14 · **Routes by kind:** teleological 9 (R1–R9) / epistemic 5 (R10–R14) · **High-priority:** 8 (R1, R2, R3, R4, R5, R8, R10, R11)
- **Engagement-type distribution:** DEVELOP 7 · DEEPEN 1 · PURSUE-SEED 1 · TEST 3 · REFINE 2
- **Individuations made:** merged E7 (exchange-hard-segment) into R12 (funding-mix) — same referent (how Launchers fund); merged the refund-to-sender + exchange-override into R4 (a facet of escrow ledger ops); merged the E5 reframe into R7's role-framing (a correction already made, not a pending route); kept the invoice object (R1), the `escrow_hold` row (R4), and `Task.funding_status` (R8) **split** as three distinct data structures (lean-to-split — different lifecycle stages).
- **Uncertain individuations flagged:** R1 vs R2 (invoice-object vs reconciler — split as data-structure vs logic; review on a depth run if they prove inseparable).
- **Stale entries:** none (fresh).
- **Convergence:** swept at identity resolution; a second sweep yielded no new goal-relevant identities. Frontier flags: none (the territory is a single bounded inquiry).
- **Failure modes checked** — LAYER 1: Over-merge (guarded — lean-to-split kept the 3 data structures separate) · Under-coverage (all 7 decomposition pieces + the 3 sensemaking Opens + the 2 critique corrections covered) · Wrong-grain (identities, not manifestations) · Goal-loss (every route biased to the funding-spec goal) · Type-misassignment (each verb partitioned by kind + checked) · Index-drift (fresh) — none fired. LAYER 2: Selection-creep (no winner chosen — Priority is attributive) · Process-coupling (no control-flow/build-sequence routes — the critical path is reported as a header signal, not cast as a route) · Description-collapse (routes are prescriptive directions) · Manifestation-dump (one route per identity) — none fired.
- **Self-assessment verdict: PROCEED** — the onward route-field is enumerated, typed, and guided; ready for the consumer (the between-inquiry / next-step layer).
