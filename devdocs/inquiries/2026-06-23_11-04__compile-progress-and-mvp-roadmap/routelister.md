# Routelister — compile progress + MVP roadmap (onward route-field)

## User Input

territory: `devdocs/inquiries/2026-06-23_11-04__compile-progress-and-mvp-roadmap/` (this inquiry's artifacts — `_branch.md` + the six discipline outputs). goal (from `_branch.md`): turn the compile + the launchable-MVP roadmap into onward directions — the roadmap steps as actionable routes, the compile (status), the one founder decision, the deferred graduations, and the consolidation. (Full post-critique model + the 14 candidate routes + RELATES-TO supplied.)

**Mode:** root / project-space (breadth). **Entry point:** fresh. **Individuation note:** for a roadmap inquiry the STEPS are the natural routes (one route per step is the right grain). The M1 activations are kept distinct (each is a separate founder action); the real-money floor folds the legal-floor + dispute system (R11) and the safety-gate + capped-launch (R12) where they are one move; the deferred clusters fold into one frontier route (R13) — none is an MVP step.

---

## Map Header

- **Identities (routes):** 14
- **High-Priority:** 8 (R1 compile · R2 activate · R3 leaner-pilot · R4 enable+verify · R5 dogfood · R6 invited-pilot · R8 launch-stance · R14 consolidate)
- **Essential-count (`core`):** 12 — 7 core@now (R1/R2/R3/R4/R5/R6/R8) + 4 core·@real-money (R9/R10/R11/R12) + R14; (R7 harden = supporting; R13 deferred = peripheral)

## Route Index

| # | Direction | engagement-type | Priority | Essentiality | ✓ |
|---|---|---|---|---|---|
| R1 | Publish the inversion-reconciliation compile | CONSOLIDATE | HIGH | core | |
| R2 | Activate the points money loop | DEVELOP | HIGH | core | |
| R3 | Run the first pilot on native Telegram (defer the gateway) | DEVELOP | HIGH | core | |
| R4 | Enable upload + verify the verdict console | DEVELOP | HIGH | core | |
| R5 | The solo founder dogfood run (technical proof) | DEVELOP | HIGH | core | |
| R6 | The invited points pilot (the proving milestone) | DEVELOP | HIGH | core | |
| R7 | Harden from the pilot | DEVELOP | MED | supporting | |
| R8 | Decide the launch-stance (the gate + the fork) | CONSOLIDATE | HIGH | core | |
| R9 | Wallet-linkage (parallelizable) | DEVELOP | MED | core · @real-money | |
| R10 | The TON rail runbook | DEVELOP | MED | core · @real-money | |
| R11 | The legal floor + the operator-reversal dispute system | DEVELOP | MED | core · @real-money | |
| R12 | The safety gate + the capped real-money launch | DEVELOP | MED | core · @real-money | |
| R13 | The deferred graduations (post-MVP) | INVESTIGATE-FRONTIER | LOW | peripheral · @scale | |
| R14 | Consolidate the finding | CONSOLIDATE | HIGH | core | |

---

## Route Records

### R1 — Publish the inversion-reconciliation compile
- **engagement-type:** epistemic / CONSOLIDATE
- **Move:** aggregate the live build-state into the compile — the inversion headline + a subsystem build-state table + the prior-step reconciliation.
- **Lands:** an accurate "where am I" that corrects the two stale priors: the money loop is built+wired+tested-but-off (WIRED-NOT-RUN), not the gap.
- **WHY:** the founder may still believe the loop is the gap (the priors say so), so the end goal gains an accurate self-location that makes the whole roadmap credible (without it the roadmap reads as re-listing built work).
- **Priority:** HIGH **Confidence:** HIGH **Essentiality:** core
- **Guidance Mode:** compact · "precise 'stale' to the loop-is-the-gap claim — credit the priors' real-money tail (it's inherited by M2)" (bc Critique Claim 1)
- **Depth-link:** none

### R2 — Activate the points money loop
- **engagement-type:** teleological / DEVELOP
- **Move:** flip `SETTLEMENT_BACKEND` off→points so the built loop writes through the points backend.
- **Lands:** a funded task can hold + settle points end-to-end in a dev run; the loop is ON.
- **Touches:** `config.py` `SETTLEMENT_BACKEND` · (optional/OPEN) `COMMISSION_RATE`.
- **WHY:** the loop is built but switched off, so the end goal gains the first activation — nothing downstream (pilot, real-money) can run until the loop is on.
- **Priority:** HIGH **Confidence:** HIGH **Essentiality:** core
- **Guidance Mode:** compact · "0% commission is a valid pilot — defer the rate" (bc Critique/SV6 right-sizing)
- **Depth-link:** none

### R3 — Run the first pilot on native Telegram (defer the gateway)
- **engagement-type:** teleological / DEVELOP
- **Move:** scope the first pilot's tasks short + modest-resolution so recordings fit Telegram's native 20MB cap — running the pilot WITHOUT booting the never-booted gateway.
- **Lands:** the biggest M1 external risk (the gateway) is off the first pilot's critical path; the gateway is deferred to when recordings grow.
- **WHY:** the gateway is the one flaky never-booted dependency, so the end goal gains a de-risked first pilot — proving the loop before taking on the gateway.
- **Priority:** HIGH **Confidence:** MED **Essentiality:** core
- **Guidance Mode:** full
  · "BOUND: short/modest-res tasks only — the gateway RETURNS to the path the moment tasks need HD or long recordings" (bc Critique Claim 3 — not 'gateway eliminated')
  · "smoke-test the gateway in isolation BEFORE it's on the path, for when it's needed" (bc the boot has never happened)
- **Depth-link:** none

### R4 — Enable upload + verify the verdict console
- **engagement-type:** teleological / DEVELOP
- **Move:** set `PROOF_UPLOAD_ENABLED=True`; confirm the fe-admin verdict console plays a real recording (`/worklist/verdicts/{jump_id}/recording`) and posts a verdict to the wired endpoint.
- **Lands:** real recordings flow to the operator's queue; the operator can watch + rule → settlement triggers.
- **Touches:** `PROOF_UPLOAD_ENABLED` · the fe-admin verdict console · the wired `POST /tasks/{id}/jumps/{jid}/verdict`.
- **WHY:** the verdict console backend exists but has never had real proof, so the end goal gains the verified human-in-the-loop that moves money — VERIFY, not build (the backend is wired).
- **Priority:** HIGH **Confidence:** MED **Essentiality:** core
- **Guidance Mode:** compact · "this is VERIFY (the queue/recording endpoints exist) — confirm the UI wiring, don't rebuild" (bc WIRED-NOT-RUN)
- **Depth-link:** none

### R5 — The solo founder dogfood run (technical proof)
- **engagement-type:** teleological / DEVELOP
- **Move:** the founder runs the whole loop solo (Launcher + Jumper + operator) — one pass end-to-end.
- **Lands:** the technical seams (gateway/native file flow, the verdict→settle path, the ledger math, notifications) are exercised live at zero coordination cost; the bugs surface before any invite.
- **WHY:** unit tests prove the engine but not the live seams, so the end goal gains the cheapest possible seam-proof before real users see it.
- **Priority:** HIGH **Confidence:** MED **Essentiality:** core
- **Guidance Mode:** compact · "the dogfood catches TECHNICAL seams but NOT the multi-user reality — it does not replace R6" (bc Critique Claim 4)
- **Depth-link:** none

### R6 — The invited points pilot (the proving milestone)
- **engagement-type:** teleological / DEVELOP
- **Move:** a few invited users run real tasks: operator grants points → Launcher funds → Jumper records+submits → operator rules verdict → points settle exactly-once → notifications.
- **Lands:** the loop is PROVEN live in the multi-user reality (two distinct people, real cross-notifications, the operator as a third party) at zero money risk — WIRED-NOT-RUN → proven. M1 is done.
- **WHY:** the end goal gains the milestone that turns "built" into "proven" — and a preliminary read on demand — the cheapest product experiment available.
- **Priority:** HIGH **Confidence:** MED **Essentiality:** core
- **Guidance Mode:** full
  · "verify ≥1 paid AND ≥1 refunded (the reject path) with correct ledger balances" (bc the done-definition)
  · "the demand signal is PRELIMINARY — friendly users ≠ market" (bc Critique Claim 4)
- **Depth-link:** none

### R7 — Harden from the pilot
- **engagement-type:** teleological / DEVELOP
- **Move:** fix the integration-seam bugs the live pilot surfaced + add a live can't-double-pay / can't-double-submit check.
- **Lands:** the loop is hardened against the real-concurrency edge cases the pilot exposed.
- **WHY:** the end goal gains a loop that survives the live edges before real money touches it — the cheap fix-pass right after the cheap proof.
- **Priority:** MED **Confidence:** MED **Essentiality:** supporting
- **Guidance Mode:** compact · "the exactly-once is unit-proven; harden the SEAMS the pilot found" (bc Critique Claim 2)
- **Depth-link:** none

### R8 — Decide the launch-stance (the gate + the fork)
- **engagement-type:** epistemic / CONSOLIDATE
- **Move:** the founder commits one stance — controlled-capped-invite-only (recommended) / fully-public / points-only-for-now.
- **Lands:** the M2 scope is set (and the legal-floor weight sized); the roadmap's length is selected — points-only ENDS at M1; controlled real-money runs M2.
- **WHY:** this one decision gates the entire real-money half and selects the roadmap length, so the end goal gains its pivotal fork — decidable DURING M1, informed by M1's demand-signal.
- **Priority:** HIGH **Confidence:** HIGH **Essentiality:** core
- **Guidance Mode:** compact
  · "decide during M1; it's informed by R6's demand-signal, not blind" (bc Innovation S4)
  · "the CHOICE is the founder's — this roadmap presents it, doesn't make it"
- **Depth-link:** none

### R9 — Wallet-linkage (parallelizable)
- **engagement-type:** teleological / DEVELOP
- **Move:** capture where a Jumper RECEIVES TON — a pasted address is the lean form (no TON address field exists today).
- **Lands:** a payout has a destination; readable at send-time.
- **Touches:** a TON-address field on the user model + a capture flow.
- **WHY:** the TON send (R10) needs a destination, so the end goal gains the payout target — and it has no code dependency on M1, so it's prep-able in parallel.
- **Priority:** MED **Confidence:** HIGH **Essentiality:** core · @real-money
- **Guidance Mode:** compact · "PARALLEL — prep during M1 to keep it off the M2 critical path" (bc decomposition)
- **Depth-link:** none

### R10 — The TON rail runbook
- **engagement-type:** teleological / DEVELOP
- **Move:** stand up a custodial hot-wallet + an operator send-runbook; flip `SETTLEMENT_BACKEND=real_crypto`; the send is operator-by-hand recording `tx_ref`.
- **Lands:** real crypto pays out — the same settlement engine on crypto (zero on-chain platform code at launch).
- **WHY:** the end goal (controlled real-money) gains its payout rail — a runbook (days), not a rebuild (weeks), because the engine is backend-agnostic.
- **Priority:** MED **Confidence:** MED **Essentiality:** core · @real-money
- **Guidance Mode:** compact · "verify the backend-agnostic property holds before starting — else this balloons into an on-chain build" (bc the prior + decomposition H-3)
- **Depth-link:** none

### R11 — The legal floor + the operator-reversal dispute system
- **engagement-type:** teleological / DEVELOP
- **Move:** platform terms + a crypto-risk disclosure accepted at funding + payout-approval over a threshold + an N-day claw-back hold + an operator-mediated reversal within the window (reusing the built flag pattern).
- **Lands:** the irreversible-money legal floor + the right-sized dispute system for the controlled launch.
- **WHY:** irreversible crypto has no chargeback, so the end goal gains its only protection — and the operator-reversal is the dispute system at controlled-launch scale.
- **Priority:** MED **Confidence:** MED **Essentiality:** core · @real-money
- **Guidance Mode:** full
  · "the operator-mediated reversal IS the dispute system for the CONTROLLED launch — scope-bound; the full system graduates on volume" (bc Critique Claim 6)
  · "the floor's WEIGHT is sized by R8's stance — lighter for capped/invite-only" (bc decomposition H-4)
  · "reuse the verification flag pattern for the claw-back-window flag" (bc Innovation S5)
- **Depth-link:** none

### R12 — The safety gate + the capped real-money launch
- **engagement-type:** teleological / DEVELOP (with an epistemic CONSOLIDATE node)
- **Move:** consolidate one before-real-money checklist (a spending hot-cap + the claw-back + payout-approval + the built exactly-once); cross it; then turn on first capped, invite-only real funds.
- **Lands:** the controlled real-money MVP is LIVE — a real task completes paid in real TON within the cap, safety gate satisfied.
- **WHY:** the end goal IS this — the capped controlled real-money launch; the gate ensures real money never turns on with a safeguard missing.
- **Priority:** MED **Confidence:** MED **Essentiality:** core · @real-money
- **Guidance Mode:** compact · "the gate is a CONSOLIDATION of R9+R10+R11 + the built exactly-once — a checklist, not a new build" (bc decomposition)
- **Depth-link:** none

### R13 — The deferred graduations (post-MVP)
- **engagement-type:** teleological+epistemic / INVESTIGATE-FRONTIER
- **Move:** open, when triggered, the named post-MVP directions — the full dispute system (volume-gated), the gateway boot (when recordings get large), the clarifier, the AI verdict pre-screen, niche verifications, face-match.
- **Lands:** a parked frontier list, each with a named trigger; none is an MVP step.
- **WHY:** the end goal (a launchable MVP) gains them only LATER — naming them keeps the MVP right-sized while preserving the growth path, hence peripheral · @scale.
- **Priority:** LOW **Confidence:** MED **Essentiality:** peripheral · @scale
- **Guidance Mode:** compact · "NOT steps — post-MVP; each graduates on a trigger (volume / HD-recordings / demand)" (bc SV6 + Critique Claim 7)
- **Depth-link:** none

### R14 — Consolidate the finding
- **engagement-type:** epistemic / CONSOLIDATE
- **Move:** aggregate the six discipline outputs into the finding — the inversion-reconciliation compile + the ONE numbered phased-conditional roadmap (M1 always / M2 stance-conditional) + the critique bounds + the inherited-commitments re-test.
- **Lands:** a single `finding.md` the founder reads to know where they are and what the next ~13-14 moves are.
- **Touches:** `finding.md` · the `## Inherited Commitments Re-test` section.
- **WHY:** the investigation's deliverable IS this consolidation, so the end goal gains its terminal artifact — the compile + roadmap the user asked for.
- **Priority:** HIGH **Confidence:** HIGH **Essentiality:** core
- **Guidance Mode:** full
  · "present ONE numbered ~13-14-step list (satisfy the literal ask), grouped M1/M2 + the launch-stance fork" (bc Critique Claim 5)
  · "carry the critique bounds: precise-stale / engine-proven-seams-unproven / the 20MB bound / dogfood≠invited / dispute-scope-bound"
- **Depth-link:** none

---

## Excluded (candidate-concepts considered + rejected, with reasons)

- **Re-list the money-loop builds as roadmap steps** — not a route: the loop is built (the inversion); listing "build settlement / verdict / funding" re-lists done work. The live routes are R2-R6 (activate + prove), not build.
- **Skip the points pilot, launch straight on capped real-money** — rejected (Innovation M6a + the prior): irreversible money against an unproven loop; only a caveat-bound founder choice (safety gate + low cap), never a default route.
- **Build the full dispute system pre-launch** — rejected (Critique Claim 6): over-scoping; the operator-reversal (R11) is right-sized for the controlled launch; the full system is the volume-gated graduation (folded into R13).
- **Scaling features (USDT / smart-contract escrow / auto-release-default / HA)** — out of MVP scope per the MVP definition; not onward routes for a launchable MVP.

---

## Telemetry

- **Mode:** root / project-space (breadth); **entry point:** fresh.
- **Identities enumerated:** 14 (+ 4 excluded with reasons). **By kind:** teleological 9 (R2-R7/R9-R12 DEVELOP, R13 INVESTIGATE-FRONTIER) · epistemic 5 (R1/R8/R14 CONSOLIDATE; R13 is teleological+epistemic; R8 CONSOLIDATE).
- **High-priority:** 8. **Essential-count (`core`):** 12 (7 core@now + 4 core·@real-money + R14). **Essentiality spread:** core 12 · supporting 1 (R7) · peripheral 1 (R13).
- **Individuations made:** the roadmap STEPS are the routes (the right grain for a roadmap); the M1 activations kept distinct; R11 folds legal-floor+dispute (one real-money-floor move), R12 folds safety-gate+launch (the gated endpoint), R13 folds the deferred clusters (one frontier — none an MVP step). **Uncertain individuations:** R3 (the leaner-pilot) is a strategy over R4-R6 rather than a separate step — kept distinct as the load-bearing de-risk decision (lean-to-split). **Stale entries:** none (fresh index).
- **Convergence:** reached — territory swept at identity resolution; a re-sweep yields no new identities (the roadmap steps are enumerated). **Frontier flags:** none (the deferred graduations are listed as R13, not drilled).
- **Failure modes checked:** LAYER 1 (Over-merge — avoided by keeping the M1 steps distinct; Under-coverage — all 14 candidates + the compile covered; Wrong-grain — step-grain is correct for a roadmap; Goal-loss — goal-biased throughout; Type-misassignment — all verbs checked; Index-drift — fresh) · LAYER 2 (Selection-creep — attributive only, no winner/sequence picked beyond the dependency the steps inherently carry; Process-coupling — no control-flow state; Description-collapse — routes are prescriptive directions; Manifestation-dump — the deferred clusters folded, not dumped). None observed.
- **Self-assessment verdict: PROCEED.**
