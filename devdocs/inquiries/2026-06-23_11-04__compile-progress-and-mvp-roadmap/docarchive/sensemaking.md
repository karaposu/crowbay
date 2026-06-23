# Sensemaking — compile progress + MVP roadmap

## User Input

`_branch.md` + CONSUME `surfacing.md` (38 facets / 12 regions A-L, build-state + C/R tagged; 6 frontier flags) + `articulate_simple.md` (count=2: I1 compile + I2 roadmap). STRUCTURAL + PROCESS — build the stable structure for BOTH I1 (the compile: the inversion + the build-state map) and I2 (the roadmap: the critical path from built-off to launch). SV1→SV6. LAND the code-settled facts; preserve openness only where genuinely open (granularity packaging; a deferred cluster named-out vs omitted). Synthesis Trigger — the priors are STALE, so the inherited-commitments re-test is load-bearing. (Full grounded substrate + the 6-flag resolutions + the 5 inherited commitments supplied.)

---

## SV1 — Baseline Understanding

The user wants two things: a compilation of what's built so far, and a 10-15-step roadmap to a launchable MVP. Initial read: survey the code, list what exists, then list the next ~12 steps to get to launch. The prior roadmap (2026-06-19) and progress review (2026-06-20) are the obvious starting points.

---

## Phase 1 — Cognitive Anchor Extraction

### Constraints
- **K1** — the MVP definition bounds the roadmap: launchable MVP = the smallest end-to-end money loop; **controlled real-money reached VIA a points-validated loop**; scaling features OUT (USDT / smart-contract escrow / auto-release-default / HA). (from `2026-06-17_01-21__minimal-launch-concepts` via the prior roadmap)
- **K2** — the deliverable is bounded to **10-15 steps**.
- **K3** — solo-founder / pre-launch / no real users yet.
- **K4** — the flags are OFF (`SETTLEMENT_BACKEND=off`, `PROOF_UPLOAD_ENABLED=False`, …) and the Telegram gateway has never been booted (`TELEGRAM_API_BASE=None`).

### Key Insights
- **I-INVERSION** — the money loop moved from GAP (the stale priors' framing) to **BUILT + WIRED + TESTED but OFF**. This is the compile's spine and corrects both priors. (settlement.py + verdict.py + the wired `POST …/verdict` endpoint + 343 tests; commit 8f3dfc1)
- **I-WIRED-NOT-RUN** — built + endpoint-wired + unit-tested ≠ **proven**. The missing proof is a real end-to-end run. The loop has never executed live. (test_money_loop.py exists, but no live pilot)
- **I-BUILT-NOT-ON** — the flags being off means the loop is built but not switched on. Activation is a distinct state from existence.
- **I-ACTIVATION-HEAVY** — because the loop is built, the roadmap is overwhelmingly **activate + run + floor**, NOT fresh builds. The only genuine remaining builds are the gateway boot, wallet-linkage, the TON rail, the legal floor, and the safety gate.
- **I-BACKEND-AGNOSTIC** — the settlement engine's points-vs-crypto difference is only the final send, so the TON rail is a **runbook (days)**, not a rebuild (weeks). (the Payment model already carries `tx_ref`)
- **I-GATEWAY-GATES-PILOT** — the gateway boot gates `PROOF_UPLOAD_ENABLED` gates real recordings flowing gates the verdict console having anything real to rule on gates the pilot. A dependency chain.

### Structural Points
- **S-TWO-MILESTONES** — M1 (activate + the points pilot: the loop proven at zero money) + M2 (the real-money floor + launch), with the launch-stance decision as the gate between.
- **S-CRITICAL-PATH** — the ordered spine: activate flags → boot gateway → enable proof-upload → run the points pilot → [launch-stance] → wallet-linkage + TON rail + legal floor + safety gate → controlled real-money launch.
- **S-ACTIVATE-VS-BUILD** — the roadmap's steps split into activations (cheap: flag flips + a gateway boot) and genuine builds (bounded: wallet/TON/legal/gate). Naming which is which is the roadmap's honesty.
- **S-COMPILE-FEEDS-ROADMAP** — I1 (what's built) DETERMINES I2 (what's left). The compile is not decoration; it is the substrate that makes the roadmap activation-heavy instead of build-heavy.

### Foundational Principles
- **P-POINTS-FIRST** — prove the loop at zero financial risk before real money; points is the build/test stage, not the destination.
- **P-RIGHT-SIZE** — don't over-scope; the solo-founder/pre-launch reality bounds "MVP."
- **P-RECONCILE-NOT-INHERIT** — ground in the live code and CORRECT the stale priors, rather than inheriting their "money loop is the gap" framing.

### Meaning-Nodes
the inversion · WIRED-NOT-RUN · the activation surface · the points pilot (the proving step) · the real-money floor · the launch-stance (the one founder call) · backend-agnostic settlement.

### Meta-Inspection after SV2 — H4 (concept names) + H5 (motivating examples)
- **H4:** "the inversion," "WIRED-NOT-RUN," "activation-heavy" — real structural distinctions or coined labels? Tested in Phase 3: all three are grounded in cited code (the loop IS built per 8f3dfc1; the endpoint IS wired; the flags ARE off; no live run exists). Not neologisms.
- **H5:** the motivating "examples" are the actual subsystems, not a sampled few — the compile spans all 12 regions, so no specific-vs-pattern over-fit risk; the roadmap is the whole launch path, not a slice.

### SV2 — Anchor-Informed Understanding
The inquiry is two COUPLED deliverables, and the coupling is load-bearing. The compile's spine is **the inversion**: the money loop — the thing the priors called "the largest gap" — is now built, wired, and unit-tested, but switched off and never run live. That single fact reorganizes the roadmap: the next moves are not building the loop (the priors' framing), they are **activating** it (flag flips + a gateway boot), **proving** it (a live points pilot), and then standing up the **real-money floor** (wallet-linkage + TON rail + legal/ToS + a safety gate) gated on one founder decision. The roadmap is activation-heavy, not build-heavy.

---

## Phase 2 — Perspective Checking

- **Technical / Logical.** The verdict→money path is closed in code: `POST /tasks/{id}/jumps/{jid}/verdict` → `rule_jump` → `settle_jump` (exactly-once: per-jump anchor in the same txn as the money rows + a task row-lock). The points faucet (`grant_points`) supplies money-in. So the loop is *complete and wired*; the gap is (a) the flags are off, (b) it has never run with real proof flowing, (c) the rail/floor are absent. *Surprise:* there is essentially no money-loop *building* left — only activating, running, and the real-money delta.
- **Human / Founder.** The founder needs an accurate "where am I" because the last two reviews mislead (they say "build the loop"). The activation-heavy reality is *good news* — far less work than the priors implied. The actionable next-sequence is short on the build side. *Surprise:* the honest compile is itself encouraging, not just informative.
- **Strategic / Long-term.** Points-first de-risks the scariest piece (irreversible money) by proving the loop where bugs cost nothing. The launch-stance (controlled vs public vs points-only) is the pivotal decision that sizes the entire real-money half + the legal floor.
- **Risk / Failure.** Three real risks: (1) the **dispute path is absent** everywhere and becomes load-bearing the moment real money flows; (2) **WIRED-NOT-RUN hides integration bugs** that only a live pilot surfaces (unit tests prove the engine, not the end-to-end seams — the gateway file flow, the bot, the operator console wiring); (3) the **gateway is a flaky external dependency** that has never booted. *New anchor* **R-LIVE-SEAMS:** the pilot's value is exactly catching the seam bugs the unit tests can't.
- **Resource / Feasibility.** Activations are near-free (flag flips). The gateway boot is bounded infra. The genuine builds (wallet-linkage = a pasted-address field; the TON rail = a runbook; the legal floor = terms + a few controls) are each small-to-moderate at the controlled-launch scale. The pilot is an event, not a build. *Feasibility ordering:* activate ≪ pilot ≪ the real-money floor.
- **Definitional / Internal-Consistency.** Does "the loop is built" contradict "never run"? NO — built/wired/tested is a real state distinct from proven; **WIRED-NOT-RUN** names exactly the honest middle. Does "controlled real-money via points-first" still hold? YES — the points faucet + the backend-agnostic engine are exactly that design, intact. No internal contradiction.
- **Definitional / Frame-exit Completeness.** GATING FIRES: the inquiry inherits "MVP" / "money loop" / "done" used across ≥2 distinct values.
  1. *Existence Enumeration* — "what's done" project-wide = money loop (WIRED-NOT-RUN) + verification (BUILT-OFF) + dashboard (BUILT) + backbone (BUILT) + rail/floor (ABSENT); "MVP" = the points pilot vs controlled real-money. The compile's frame includes all build-states; good.
  2. *Role Assessment* — the **points pilot** is load-bearing (the proving milestone that turns built→proven); the **launch-stance** is load-bearing (gates the real-money half). Both kept in-scope.
  3. *Verdict Rigor* — the verdict "the money loop is done" — counter: "done ≠ proven; it has never run." Tested on structural grounds: the loop is built+wired+unit-tested but has never executed end-to-end, so "done" overstates. → **refine "done" to WIRED-NOT-RUN**; the pilot is the owed proof. (This is the most important precision in the compile.)
  4. *Residual* — any frame-exit concern uncaught? The scaling features (USDT/HA/etc.) are project-wide "MVP"-adjacent but explicitly OUT per K1 — correctly excluded, named, terminate.
- **Phase / Calibration-State (REQUIRED — phase-dependent roadmap).** The roadmap depends on the project phase: pre-launch, no real users, no real proofs. The phase-appropriate next moves are activate + the points pilot (which need no external credentials); the real-money floor (TON credentials + legal input) is the NEXT phase, gated on the launch-stance. So the roadmap's two milestones map exactly to two project phases — M1 needs nothing external, M2 needs the founder decision + credentials + legal.

### Meta-Inspection after SV3 — H1/H2/H3/H7
- **H1 (candidate set):** the compile's subsystems + the roadmap's steps — any "the same"? The gateway boot appears in both the compile (F STUBBED) and the roadmap (an activation step) — same concept, two roles (state vs action). Noted.
- **H2 (frame scope):** in-scope = the compile + the ~12-14-step roadmap to controlled real-money; out = scaling features, re-building the loop, the deferred quality/trust clusters (named, not stepped).
- **H3 (question framing):** "compile + 10-15 steps" — the framing could bias toward listing builds; the inversion corrects it (most steps are activations). Not pre-biased away from the structural truth.
- **H7 (phase/calibration):** fired above — the two milestones map to two phases.

### SV3 — Multi-Perspective Understanding
The structure firms up around the inversion and one precision: **WIRED-NOT-RUN, not done.** The compile says the money loop, verification, dashboard, and backbone are built; the loop is wired and unit-tested but has never run live; the flags are off; and the rail + legal floor are genuinely absent. The roadmap follows mechanically: a short M1 (activate the flags, boot the gateway, run the live points pilot — proving the seams the unit tests can't) and a gated M2 (the launch-stance decision, then wallet-linkage + the TON runbook + the legal floor + the safety gate → controlled real-money). The deferred clusters (clarifier, AI pre-screen, niche, face-match) are post-MVP; the dispute path is the one absence that becomes load-bearing at real money.

---

## Phase 3 — Ambiguity Collapse (the 6 frontier flags)

### F-1 — Which prior steps are now DONE?
**Counter-interpretation:** the priors are recent enough to still describe the state; treat their steps as the roadmap.
**Why it fails (structural):** commit `8f3dfc1` (money loop — settlement engine, funding, verdict, completeness) + `cd326ea` (dashboard) landed AFTER both priors; the 2026-06-19 roadmap's steps 1-6 (the flag, funding, the verdict console backend, settlement, the state machine, the pilot-as-design) are now built in code. **Confidence:** HIGH (git-dated).
**Resolution:** the 2026-06-19 steps 1-5 are BUILT (settlement/funding/verdict/ledger + the flag + the dashboard verdict queue); step 6 (the pilot) is built-as-code but NOT RUN; the tail steps 7-11 (launch-stance, wallet, TON rail, legal floor, safety gate) REMAIN. The new roadmap STARTS at activation, not at "build the loop."

### F-2 — The endpoint: points pilot or controlled real-money?
**Counter-interpretation:** "launchable MVP" = the points pilot (it's a working loop; ship that).
**Why it fails (structural):** the MVP definition (K1) is explicit — points proves the *product/loop*, real-money is the *destination* (controlled real-money reached VIA points-first). The user said real money in the prior. **Confidence:** HIGH.
**Resolution:** the endpoint is **controlled real-money, reached via the points pilot**. The roadmap carries BOTH as milestones: M1 = activate + the points pilot (the proven loop, zero money); M2 = the real-money floor + launch. The points pilot is a milestone, not the endpoint. (Preserved sub-option: the founder MAY choose to stop at the points pilot — that's the launch-stance's "points-only-for-now" branch, F-4/K1.)

### F-3 — The true critical path
**Counter-interpretation:** the steps are mostly independent; order doesn't matter much.
**Why it fails (structural):** there's a hard dependency chain — the gateway boot gates proof-upload gates real proof flowing gates the verdict console having something to rule gates the pilot; and the launch-stance gates the entire real-money half. **Confidence:** HIGH.
**Resolution:** the spine is: **activate `SETTLEMENT_BACKEND=points` → boot the gateway → enable `PROOF_UPLOAD_ENABLED` → run the live points pilot → [launch-stance decision] → wallet-linkage + TON rail + legal floor + safety gate → controlled real-money.** Wallet-linkage (no code dependency on M1) is PARALLELIZABLE — prep it during M1. The clarifier/commission-rate are off-path (optional).

### F-4 — The deferred clusters: in or out?
**Counter-interpretation:** include the clarifier / dispute / AI pre-screen as roadmap steps for completeness.
**Why it fails (structural):** the clarifier (quality polish), AI pre-screen (the criterion swaps into the wired seam later), niche verifications, and face-match (trust-depth) are NOT loop-critical — including them as steps over-scopes the MVP (violates K1/P-RIGHT-SIZE). **Confidence:** HIGH for those four. The **dispute path** is different — it is ABSENT and becomes load-bearing the moment real money flows.
**Resolution:** clarifier / AI pre-screen / niche / face-match are **OUT of the 10-15 steps**, named as explicit post-MVP polish (not steps). The **dispute path** gets a **minimal form folded into the legal floor** (a manual operator-mediated reversal within the claw-back window) + named as a monitored gap that graduates to a real dispute system post-launch. (Confidence MED on the exact dispute form — it's a design choice for the floor step.)

### F-5 — The compile's form
**Counter-interpretation:** a plain status table is enough.
**Why it fails (structural):** a bare table buries the headline (the inversion) and doesn't correct the stale priors — which is the compile's load-bearing job (P-RECONCILE-NOT-INHERIT). **Confidence:** HIGH.
**Resolution:** a **reconciliation-led hybrid** — lead with the inversion (the priors are stale; the money loop is now built), then a build-state table (subsystem × {BUILT / BUILT-OFF / WIRED-NOT-RUN / STUBBED / ABSENT}), then the which-prior-steps-are-done reconciliation. (Form is a presentation choice; this is the lean, others viable.)

### F-6 — Granularity: 10 vs 15
**Counter-interpretation:** force exactly 10 (or pad to 15).
**Why it fails (structural):** the honest path has a fixed set of moves; forcing a number splits or merges artificially. **Confidence:** MED (a packaging judgment, genuinely open).
**Resolution:** aim **~12-14 steps** to honor the 10-15 band without padding — the activation-heavy reality has enough distinct moves (≈3 activation + 1 pilot + 1 decision + ≈4 floor builds + ≈2 gate/launch + ≈2 cross-cutting) to land naturally in the band. Granularity stays a packaging choice; the band is the constraint.

### Load-bearing concept tests
- **"the inversion"** — grounded (the loop IS built per git; the priors predate it). PASSES.
- **"WIRED-NOT-RUN"** — grounded (wired endpoint + unit tests, no live run). A real distinct state, not a hedge. PASSES.
- **"activation-heavy roadmap"** — grounded (the genuine builds are only gateway/wallet/TON/legal/gate; the rest is activate/run). PASSES.

### SV4 — Clarified Understanding
Settled: (F-1) the priors' loop-steps are built, the roadmap starts at activation; (F-2) the endpoint is controlled real-money via the points pilot (both as milestones); (F-3) the critical path is the gateway-gated activation→pilot spine then the launch-stance-gated floor, wallet-linkage parallel; (F-4) clarifier/AI/niche/face-match are out (named post-MVP), the dispute path gets a minimal floor form + a monitored-gap flag; (F-5) the compile is a reconciliation-led hybrid; (F-6) ~12-14 steps. No longer viable: re-listing the built loop as unbuilt; treating the priors as current; over-scoping with quality/trust clusters or scaling features.

---

## Phase 4 — Degrees-of-Freedom Reduction

**Now fixed:**
- The compile's spine = the inversion (loop: gap → WIRED-NOT-RUN). [F-1/F-5]
- The endpoint = controlled real-money via the points pilot (two milestones). [F-2]
- The roadmap is activation-heavy (activate + run + floor, not build). [I-ACTIVATION-HEAVY]
- The critical path spine + the gateway dependency chain + the launch-stance gate. [F-3]
- WIRED-NOT-RUN ≠ proven; the pilot is the owed proof (catches the live seams). [I-WIRED-NOT-RUN / R-LIVE-SEAMS]
- The TON rail is a runbook, not a rebuild (backend-agnostic engine). [I-BACKEND-AGNOSTIC]

**Eliminated:**
- Re-listing the built loop as unbuilt / inheriting "money loop is the gap." [F-1]
- The points pilot as the final endpoint (it's a milestone). [F-2]
- Quality/trust clusters (clarifier/AI/niche/face-match) as roadmap steps. [F-4]
- Scaling features (USDT/escrow/auto-release/HA). [K1]
- A bare status table with no reconciliation. [F-5]

**Viable:**
- A ~12-14-step roadmap, two milestones (M1 activate+pilot / M2 real-money floor+launch), launch-stance the gate, wallet-linkage parallel, the dispute path as a minimal floor form + a monitored gap.

### SV5 — Constrained Understanding
The solution space is now: a COMPILE that leads with the inversion + a build-state table + the prior-step reconciliation; and a ROADMAP of ~12-14 steps organized as M1 (activate `SETTLEMENT_BACKEND=points` · boot the gateway · enable proof-upload · run the live points pilot — the proving step) and M2 (the launch-stance decision · wallet-linkage [parallel] · the TON rail runbook · the legal floor incl. a minimal dispute form · the safety gate · the capped real-money launch). The deferred clusters are named post-MVP, not stepped. Each step tagged activate/run/build/decide.

---

## Phase 5 — Conceptual Stabilization

**Accommodation check:** the model settled cleanly — every perspective added to one coherent spine (the inversion → activation-heavy → points-first → the floor) without forcing revisions. The one tension (done vs never-run) resolved into WIRED-NOT-RUN. No model-misfit; stabilization is earned.

### Inherited Commitments Re-test (Synthesis Trigger — REQUIRED; cited)

- **(a) The 2026-06-19 roadmap: "step 1 [the `SETTLEMENT_BACKEND` flag] is the immediate next build."**
  - **Re-test status:** RE-TESTED — commitment found INVALID (now stale/DONE).
  - **Evidence:** the flag exists (`config.py:118` `SETTLEMENT_BACKEND="off"`) and the whole loop it gates is built (settlement.py/funding.py/verdict.py, commit `8f3dfc1`). The "immediate next build" is done; the new roadmap's first move is to **activate** the flag (set it to `points`), not build it.

- **(b) The 2026-06-20 review: "the money loop is the largest gap, only Step 1 built, prove settlement first."**
  - **Re-test status:** RE-TESTED — commitment found INVALID (THE INVERSION).
  - **Evidence:** `settlement.py` (the exactly-once engine), `verdict.py` (rule_jump), the wired `POST …/verdict` endpoint, `wallet.grant_points` (the faucet), and 343 tests all exist now. The money loop is no longer the gap — it is built, wired, and unit-tested. The gap moved to **activation + a live pilot + the real-money floor.** This is the compile's headline.

- **(c) The MVP definition: controlled real-money reached via a points-validated loop; scaling features out.**
  - **Re-test status:** RE-TESTED — commitment confirmed.
  - **Evidence:** the points faucet + the backend-agnostic settlement engine ARE exactly this design, intact in code. The definition still bounds I2's endpoint (controlled real-money) and scope (scaling out). Unchanged.

- **(d) "Prove settlement FIRST before the recording pipe."**
  - **Re-test status:** RE-TESTED — commitment confirmed but frame revised.
  - **Evidence:** settlement is now PROVEN by unit tests (test_settlement/test_release/test_money_loop) — the prior's intent (de-risk the hard piece first) is satisfied. **Frame revision:** the *next* proving is the LIVE pilot (unit tests prove the engine, not the end-to-end seams — R-LIVE-SEAMS), and the "recording pipe" = the Telegram gateway is now the **gating prerequisite** for the pilot's real proof flow (it must boot before `PROOF_UPLOAD_ENABLED` can turn on). So settlement-first held; the recording pipe is now on the critical path to the pilot, not deferred behind it.

- **(e) "Settlement backend-agnostic → the TON rail is a runbook, not a rebuild."**
  - **Re-test status:** RE-TESTED — commitment confirmed.
  - **Evidence:** the engine's points-vs-crypto difference is confined to the final send; the Payment model already carries `tx_ref`. The rail stays a custodial-wallet + operator-send runbook (days), conditional on the backend-agnostic property holding — which the code confirms.

### SV6 — Stabilized Model

**The compile and the roadmap are one story: the money loop the last two reviews called "the largest gap" is now built, wired, and unit-tested but switched off and never run — so the path to launch is overwhelmingly activation and proving, not building.**

Six load-bearing claims:

1. **The inversion (the compile's spine).** Since the 2026-06-20 review, the money loop was built: the exactly-once settlement engine, the verdict trigger wired to a real endpoint, escrow/commission/ledger, the points faucet, the verdict queue in the dashboard, and 343 passing tests. The priors' "money loop is the gap / prove settlement first" framing is now stale.

2. **WIRED-NOT-RUN ≠ proven (the load-bearing precision).** Built + wired + unit-tested is a real state, but it is not proven. The loop has never executed end-to-end with real proof flowing. The owed proof is a live points pilot, whose value is catching the integration-seam bugs (the gateway file flow, the bot, the console wiring) that unit tests cannot.

3. **The roadmap is activation-heavy, not build-heavy.** The compile determines the roadmap: because the loop is built, the remaining moves are mostly activations (flip the flags, boot the gateway) and a live run, plus a small set of genuine builds confined to the real-money delta (wallet-linkage, the TON rail runbook, the legal floor, the safety gate).

4. **Two milestones, one gate.** M1 = activate + the points pilot (the loop proven at zero money, needs nothing external). M2 = the real-money floor + launch (needs the launch-stance decision + TON credentials + legal input). The launch-stance — controlled / public / points-only — is the one founder decision gating the entire real-money half.

5. **The critical path is gateway-gated then stance-gated.** activate `SETTLEMENT_BACKEND=points` → boot the gateway → enable `PROOF_UPLOAD_ENABLED` → run the live pilot → [launch-stance] → wallet-linkage (parallelizable) + TON rail + legal floor + safety gate → controlled real-money. The TON rail is a runbook, not a rebuild, because the engine is backend-agnostic.

6. **Scope is right-sized: the deferred clusters are named, not stepped.** The clarifier, AI verdict pre-screen, niche verifications, and face-match are post-MVP polish/trust-depth, held out of the 10-15 steps. The dispute path is the one absence that becomes load-bearing at real money — it gets a minimal operator-mediated form inside the legal floor plus a flag as a monitored gap.

**Delta from SV1:** SV1 assumed "survey the code, then list the next ~12 builds." SV6 establishes that the central fact is an *inversion* the priors miss (the loop is built, not a gap), corrects "done" to the precise WIRED-NOT-RUN, reframes the roadmap from build-heavy to activation-heavy, and organizes it into two phase-mapped milestones gated on one founder decision — turning "compile + list steps" into "report the inversion + sequence the short activate→prove→real-money-floor path."

---

## Saturation Telemetry
- **Perspective saturation:** reached — Frame-exit (the done→WIRED-NOT-RUN precision) + Phase/Calibration (the two-phase mapping) produced the load-bearing refinements; Resource/Feasibility confirmed without new types.
- **Ambiguity resolution ratio:** 6/6 frontier flags resolved (4 LANDED HIGH: F-1/F-2/F-3/F-5; 1 LANDED with a MED sub-choice: F-4 dispute form; 1 packaging-open: F-6 granularity). Preserved-open (flagged): the exact dispute-form (F-4), the granularity packaging (F-6), the points-only-stop sub-option (F-2/K1).
- **SV delta:** large — SV1→SV6 inverted the framing, added the WIRED-NOT-RUN precision, and reorganized build→activate.
- **Anchor diversity:** constraints (K1-K4), insights (I-INVERSION/WIRED-NOT-RUN/BUILT-NOT-ON/ACTIVATION-HEAVY/BACKEND-AGNOSTIC/GATEWAY-GATES-PILOT), structural points (S×4), principles (P×3), the risk anchor (R-LIVE-SEAMS) — multi-type, multi-perspective.
- **Failure modes checked:** Status-quo bias (did NOT inherit the stale priors — actively corrected them); Premature stabilization (preserved the granularity + dispute-form openness); Anchor dominance (the inversion is strong but WIRED-NOT-RUN, the critical path, and the launch-stance stand independently); Perspective blindness (Frame-exit + Phase/Calibration fired with the key refinements); Clean-resolution trap (every flag has a tested counter); Self-reference (n/a — product status, not a discipline).
- **Verdict:** PROCEED to Decomposition.
