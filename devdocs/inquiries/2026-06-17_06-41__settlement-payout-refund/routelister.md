# Route-Map — Settlement (Payout + Fee, or Refund)

## User Input

territory: `/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_06-41__settlement-payout-refund/` (this inquiry's artifacts — `_branch.md` + the six discipline outputs: articulate_simple, surfacing, sensemaking, decomposition, innovation, critique). goal: "a deep design spec of settlement (the release side — releasing a held `escrow_hold` as payout-minus-commission on a verified verdict, or refund on rejected/expiry, safely and exactly once) within the settled public-real-money / off|points|real_crypto / custodial / single-rail-per-task / TON-first / two-phase-hold frame — the release state-machine, the ledger ops, the refund-send, the no-double-release/exactly-once mechanism, the operator→auto authorization, points-vs-crypto, and the integrity/dispute/expiry edge cases — serving money-safety / ship-readiness / trust-fairness / operational-simplicity." Save the route-map to `…/routelister.md`; the persistent index lives at `…/_route.md` (fresh — created this run).

---

## Map Header

- **Mode:** root / project-space (breadth) · **Entry:** fresh
- **Identities enumerated:** 11 · **High-priority:** 5 · **Excluded:** 6
- **At-a-glance:** the onward field is **6 build-routes** (DEVELOP/DEEPEN — the 6 decomposition pieces) and **5 sharpen-routes** (REFINE/TEST/CONSOLIDATE — the DB-level exactly-once mechanism, the verdict-reliability signal, the unified ledger, the outbound-send-seam validation, the dispute/window handling). The critical path the inquiry settled: **R6 → R2 → R1** (model → ledger → release-and-gate); **R7 (pin the exactly-once mechanism)** is the one load-bearing sharpening; **R3/R10 (refund-send + its outbound seam)** are the only irreversible / external-dependency surface.

---

## Route Index

| # | Direction | grain | kind | engagement-type | Priority | Conf |
|---|---|---|---|---|---|---|
| R1 | the release engine + exactly-once gate (the integrity core) | project-space | teleological | DEVELOP | HIGH | HIGH |
| R2 | the settlement ledger ops (`PAYOUT`+`COMMISSION` / refund; commission-at-payout) | project-space | teleological | DEEPEN | HIGH | HIGH |
| R3 | the refund-send (the one outbound act settlement owns) | project-space | teleological | DEVELOP | HIGH | MED |
| R4 | the release authorization + operator UX (operator→auto) | project-space | teleological | DEVELOP | MED-HIGH | HIGH |
| R5 | the points-settlement path (the mock-money build/test backend) | project-space | teleological | DEVELOP | MED-HIGH | HIGH |
| R6 | the Task settle-status + per-slot lifecycle | project-space | teleological | DEVELOP | HIGH | HIGH |
| R7 | the DB-level exactly-once mechanism (pin it) | project-space | epistemic | REFINE | HIGH | MED |
| R8 | the verdict-reliability signal (gates auto-release) | project-space | epistemic | TEST | MED | LOW |
| R9 | the one unified money ledger (funding-in / settlement-across / withdrawal-out) | project-space | epistemic | CONSOLIDATE | MED-HIGH | MED |
| R10 | validate the outbound send seam (shared with withdrawal) | project-space | epistemic | TEST | MED | LOW |
| R11 | the dispute / re-verdict handling + the hold-window constraint | project-space | epistemic | REFINE | MED | MED |

---

## Per-Route Records

### R1 — the release engine + exactly-once gate (the integrity core)
- **Goal:** the settlement spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build the piece that, given a resolved `Jump`, decides the branch (payout vs refund) and releases its slot exactly once — the state-guard + Jump-keyed idempotency + concurrency lock + err-toward-not-released.
- **WHY:** decomposition's P1 (the integrity core + the heaviest piece); the critique's D1 Money-Safety is the top-weighted dimension; the user named "no double-release" as the dominant concern.
- **Priority:** HIGH · **Confidence:** HIGH (the gate rule + the err-not-released default are precisely specified)
- **Guidance Mode:** compact
  - · "make the release a terminal, one-way state transition (the transition IS the guard), not a read-then-act check" (bc a vigilant check races; the state machine is the integrity primitive — innovation E2)
  - · "err toward NOT-released on any doubt" (bc a false-release is unrecoverable, a false-hold is a recoverable operator action — the release-side mirror of funding's err-not-funded)
  - **Meaning-gaps:**
    - the verdict→branch decision (verified→payout / rejected/expiry→refund) — mid — couples to the verdict seam (R8)
    - the concrete exactly-once mechanism — high — pinned in R7 (the load-bearing gap)

### R2 — the settlement ledger ops
- **Goal:** the settlement spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEEPEN
- **Movement:** extend the existing `Payment` ledger so a verified release writes `PAYOUT`+`COMMISSION` (the Jumper's `you_earn` + the platform's cut) into the Jumper's internal balance, and a refund writes the escrow debit.
- **WHY:** decomposition's P2 + innovation's E4; **VALIDATED against the codebase** — `PaymentType.PAYOUT`/`COMMISSION`/`WITHDRAWAL` already exist with a derived balance (DEEPEN of established types, not a from-scratch build); resolves task-funding's blocked **commission-at-payout** (held=budget).
- **Priority:** HIGH · **Confidence:** HIGH
- **Guidance Mode:** compact
  - · "commission-at-payout: `PAYOUT`+`COMMISSION` sum to the slot budget (held=budget)" (bc it resolves the task-funding finding's blocked question; the `COMMISSION` type already exists)
  - · "balance is derived (no balance column); a `PAYOUT` is a credit, a `WITHDRAWAL` is the send — keep them distinct" (bc the schema proves settlement ≠ withdrawal)
  - **Meaning-gaps:**
    - the commission *rate/who-bears-it* (`you_earn`-net vs the budget slack) — mid — set elsewhere (out of scope), but the ledger shape must accommodate the chosen policy

### R3 — the refund-send (the one outbound act settlement owns)
- **Goal:** the settlement spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build the refund branch's on-chain send — a `WITHDRAWAL`-type outflow to the captured funding sender, with the exchange-override, resumable on failure.
- **WHY:** decomposition's P3; innovation's E1/E3 marked it **the ONLY irreversible, key-touching act settlement owns** — so it concentrates the custodial risk and deserves the most-guarded treatment.
- **Priority:** HIGH · **Confidence:** MED (rests on the rail's outbound seam — R10)
- **Guidance Mode:** compact
  - · "refund-to-the-captured-funding-sender (+ exchange-override / Launcher-confirmed address)" (bc inherited from wallet-linkage; the Launcher has no internal balance to credit)
  - · "operator-signs at launch; the last thing to auto-release; resumable on a failed send (a failed send must not lose the held balance)" (bc it is the sole irreversible act — `Payment.status` pending→completed/failed)
  - **Meaning-gaps:**
    - the outbound send seam (the rail's send side) — high — the one external dependency; validated in R10, shared with withdrawal

### R4 — the release authorization + operator UX
- **Goal:** the settlement spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build what authorizes a release at launch and how it graduates — the operator pay/refund surface (operator-clicks-platform-signs / operator-sends-from-wallet-and-marks), and the auto-release-on-verdict graduation.
- **WHY:** decomposition's P4; reuses `OPERATOR_USER_IDS` + the clarifier's operator-gated pattern. The critique (E6) confirmed auto-release is a **trigger-flip on the same gate** — but its graduation is a risk decision (see R8).
- **Priority:** MED-HIGH · **Confidence:** HIGH (the operator substrate exists)
- **Guidance Mode:** compact
  - · "operator-in-the-loop for each release at launch (money-safety over throughput); admin surface of settle-eligible resolved Jumps; notify the Jumper/Launcher" (bc the conservative launch form)
  - · "auto-release graduation gates on **verdict-reliability**, not just trust/volume" (the critique's E6 caveat — a bad verdict auto-loses money; see R8)

### R5 — the points-settlement path (the mock-money build/test backend)
- **Goal:** the settlement spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build the `points`-backend settlement — an internal points transfer escrow→balance on a verified slot, an internal points refund on a rejected slot; reuses the gate + ledger + status, with no send and no finality.
- **WHY:** decomposition's P5; innovation's E5. The release lifecycle is **identical** in points and crypto — **`real_crypto` adds ONLY the refund-send (R3) on top of the points release engine** — so points-first ships the whole release engine + gate + operator UX with zero send (consistent with the funding finding's points-as-build/test-backend, NOT a real-money-launch deferral).
- **Priority:** MED-HIGH (the recommended de-risking first build) · **Confidence:** HIGH (trivial internal transfer)
- **Guidance Mode:** compact
  - · "mirror the `CLARIFIER_BACKEND=off|mock|real` mock-first pattern; exercise verdict→release→ledger→status end-to-end before lighting up the refund-send" (bc it de-risks the release engine independently of the chain)

### R6 — the Task settle-status + per-slot lifecycle
- **Goal:** the settlement spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** change the `Task` model to track per-slot settlement and roll up to settled — per-slot accounting (paid/refunded/open), a settle-status (funded → settling → settled), a migration.
- **WHY:** decomposition's P6 (Tier-0 substrate); sensemaking's per-slot catch (grounded in the `Jump` model — settlement is per-Jump, partial settlement is the norm).
- **Priority:** HIGH · **Confidence:** HIGH
- **Guidance Mode:** compact
  - · "account the held escrow **per-slot**; partial-settle is the normal mid-life state" (bc the `Jump` model carries per-slot verdicts)
  - · "settle-status is derived from the ledger + Jump states; couple to funding_status without duplicating money truth" (bc the ledger is the source of truth)
  - **Meaning-gaps:**
    - the unfilled-slots-at-expiry remainder (refund the remainder) — mid — couples to R1/R3

### R7 — the DB-level exactly-once mechanism (pin it)
- **Goal:** the settlement spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** REFINE
- **Movement:** pin the concrete database mechanism that makes the release idempotent-by-construction — name HOW the terminal transition is enforced.
- **WHY:** **the critique's one load-bearing refinement** (E2) — innovation said "idempotent-by-construction" without specifying HOW; under the wrong isolation two concurrent releases double-pay. The user's stated dominant concern ("no double-release") lives exactly here.
- **Priority:** HIGH · **Confidence:** MED (the principle is settled; the exact mechanism is a build decision)
- **Guidance Mode:** compact
  - · "a **unique constraint on the release ledger key** (e.g. `(jump_id, payment_type)`) so the DB itself rejects the second release insert" (bc this is exactly-once by the database, not by vigilance)
  - · "**plus** a `SELECT FOR UPDATE` row-lock on the slot's escrow_hold for the read-decide-write" (bc it serializes the branch decision under concurrency)
  - · "this REFINES R1 (the release engine) — it is the mechanism R1's correctness rests on" (bc R1's 'state-guard' is only real once this is pinned)

### R8 — the verdict-reliability signal (gates auto-release)
- **Goal:** the settlement spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** TEST
- **Movement:** measure/validate how trustworthy the verdict (the verification component's verified/rejected) is — the false-verified rate — which determines when auto-release (R4) is safe.
- **WHY:** the critique's frame-premise **FP-d** (quarantined) — auto-releasing on a verdict means a wrong/gamed verdict auto-loses money; the graduation from operator→auto is a **risk** decision gated on this signal, not a volume threshold. Currently **unmeasured** (the verification component is upstream/out of scope).
- **Priority:** MED · **Confidence:** LOW (an empirical/upstream property, no data yet)
- **Guidance Mode:** compact
  - · "operator-gated release is the safe default until the false-verified rate is known" (bc err-toward-not-auto-releasing on an untrusted verdict)

### R9 — the one unified money ledger
- **Goal:** the settlement spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** CONSOLIDATE
- **Movement:** aggregate the three money concepts into one coherent ledger model — funding writes `escrow_hold` (in), settlement folds it into `PAYOUT`/`COMMISSION` or a refund (across), withdrawal sends out (out) — on one `Payment` table, sharing the err-toward-not-X integrity discipline.
- **WHY:** innovation's E4; the critique **split the claim** — "one unified ledger" SURVIVEs (schema-grounded: all types on one table), but "one shared gate *primitive*" downgrades to a **shared integrity *discipline*** (err-not-X + idempotency) with concept-specific predicates.
- **Priority:** MED-HIGH · **Confidence:** MED (the ledger is grounded; the cross-concept consolidation spans funding + settlement + withdrawal)
- **Guidance Mode:** compact
  - · "consolidate funding + settlement + withdrawal as one ledger with three operations; share the integrity discipline, NOT one literal gate function" (bc the predicates differ — funding checks chain facts, settlement checks ledger facts)

### R10 — validate the outbound send seam (shared with withdrawal)
- **Goal:** the settlement spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** TEST
- **Movement:** validate the rail's outbound on-chain send primitive (sign a tx to an address for an amount on a rail) — the one external dependency the refund-send (R3) rests on, shared with the withdrawal-send.
- **WHY:** the refund-send is settlement's only irreversible, key-touching act (R3); its outbound seam is the same quarantine shape as the funding inquiry's @wallet/TON-Connect dependencies. The critique (E7′) noted refund-send + withdrawal-send share this one signing path → one place to secure the key.
- **Priority:** MED · **Confidence:** LOW (the point of the route is that it is unvalidated / shared / key-touching)
- **Guidance Mode:** compact
  - · "validate against the rail's send API + a testnet round-trip; secure the one signing path (refund + withdrawal share it)" (bc structural argument can't lift the quarantine; the custodial key concentrates here)
  - · "off the critical path for a points launch (no send) and for the payout branch (no send)" (bc only the refund branch + withdrawal need it)

### R11 — the dispute / re-verdict handling + the hold-window constraint
- **Goal:** the settlement spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** REFINE
- **Movement:** sharpen how a verdict that flips after a slot settled is handled — a compensating ledger entry (not an un-pay) — and the constraint that makes it recoverable.
- **WHY:** innovation's E8 + the critique caveat — settled is terminal; a reversal is a compensating entry, **clean only within the two-phase-hold window** (before the Jumper withdraws). After withdrawal it is a debt.
- **Priority:** MED · **Confidence:** MED
- **Guidance Mode:** compact
  - · "a reversed verdict → a compensating balanced entry, not an un-pay; recoverable only pre-withdrawal" (bc the credit is still internal during the hold)
  - · "the **two-phase-hold window must be ≥ the dispute window**" (bc otherwise a reversal after withdrawal is an unrecoverable debt — couples to the two-phase-hold concept, out of scope but a constraint ON it)

---

## Excluded (candidate-concepts considered + rejected, with reasons)

| Candidate | Why excluded |
|---|---|
| **The verdict / verification mechanism** (how "verified"/"rejected" is produced) | Upstream + `_branch` NOT-list — settlement *consumes* a resolved `Jump`; producing the verdict is the verification component's. (Its *reliability* is the in-scope concern R8 / FP-d, not its mechanism.) |
| **The withdrawal / cash-out** (the payout's on-chain send; the Jumper moving their balance off-platform) | `_branch` NOT-list — wallet-linkage's concept (downstream). Settlement STOPS at the `PAYOUT` balance credit; R10 validates the *shared seam*, but the withdrawal policy is out. |
| **The two-phase-hold** (the hold duration/mechanism) | Settled elsewhere (the launch finding). Settlement *feeds* it (credits the held balance); R11 flags the window constraint *on* it, but its design is out. |
| **The rail's on-chain send internals** (the rail adapter) | `_branch` NOT-list — the refund-send (R3) *emits* to it and R10 *validates the seam*, but the send internals are the rail's concept. |
| **Re-deciding the commission rate / policy** | `_branch` NOT-list — out of scope. The *mechanism* (a distinct `COMMISSION` row, commission-at-payout) is in R2; only the rate / who-bears-it is excluded (set elsewhere; flagged OPEN). |
| **Funding / escrow-creation** (the inbound side) | The task-funding concept (already deep-dived). Settlement *consumes* the `escrow_hold` it produces. |

---

## Telemetry

- **Mode:** root / project-space (breadth) · **Entry:** fresh (created `_route.md` this run)
- **Identities enumerated:** 11 · **Routes by kind:** teleological 6 (R1–R6) / epistemic 5 (R7–R11) · **High-priority:** 5 (R1, R2, R3, R6, R7)
- **Engagement-type distribution:** DEVELOP 5 · DEEPEN 1 · REFINE 2 · TEST 2 · CONSOLIDATE 1
- **Individuations made:** kept R1 (release engine) / R7 (the DB-level exactly-once mechanism) **split** (lean-to-split — the critique singled R7 out as THE load-bearing refine, so it earns its own visible route even though it is R1's internal mechanism); kept R3 (the refund-send policy) / R10 (the rail's outbound seam validation) split (settlement's refund logic vs the external rail primitive); merged the dispute-handling + the hold-window constraint into R11 (same concern); routed the commission *rate* to Excluded (the *mechanism* is R2).
- **Uncertain individuations flagged:** R1 vs R7 (mechanism-inside-the-engine — review on a depth run if they prove inseparable); R3 vs R10 (policy vs primitive).
- **Stale entries:** none (fresh).
- **Convergence:** swept at identity resolution; a second sweep yielded no new goal-relevant identities. Frontier flags: none (a single bounded inquiry).
- **Failure modes checked** — LAYER 1: Over-merge (guarded — R7 split out as the load-bearing refine) · Under-coverage (all 6 pieces + the 4 critique corrections + the open flags covered) · Wrong-grain (identities, not manifestations) · Goal-loss (every route biased to the settlement-spec goal) · Type-misassignment (each verb partitioned by kind + checked) · Index-drift (fresh) — none fired. LAYER 2: Selection-creep (no winner chosen — Priority is attributive) · Process-coupling (no control-flow/build-sequence routes — the critical path R6→R2→R1 is reported as a header signal, not a route) · Description-collapse (routes are prescriptive directions) · Manifestation-dump (one route per identity) — none fired.
- **Self-assessment verdict: PROCEED** — the onward route-field is enumerated, typed, and guided; ready for the consumer (the between-inquiry / next-step layer).
