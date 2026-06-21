# Route-Map — Onward Field: Crowdjump Progress / Gaps / Priorities

## User Input

```
territory: the inquiry's artifacts (_branch.md + articulate_simple/surfacing/sensemaking/decomposition/innovation/critique). goal: progress-model + meaningful gaps + priorities → the stabilized finding (money loop is the largest gap; attribute burst ahead-of-sequence but left reusable plumbing; the "thinnest viable loop" sequence; drop auto-release at launch; proof→verdict integration + dispute path still owed; priority GOAL-CONTINGENT on launch-now-vs-trust-first). Serve: what to do next + in what order, grounded in the verified code state.
```

## Map Header

- **Identities (routes):** 13
- **High-priority:** 6 (R1, R2, R3, R6, R8, R9) + 1 gated (R11)
- **Mode:** root / project-space (breadth) · **Entry:** fresh
- **The one gate:** R1 (resolve the launch-stance OPEN) conditions whether the teleological loop-routes (R2–R11) or the trust-first frontier (R13) is the live path.

## Route Index

| # | Direction | grain | kind | engagement | Priority |
|---|---|---|---|---|---|
| R1 | Resolve the launch-stance OPEN (launch-loop-now vs trust-first) | project | epistemic | REFRAME | **HIGH** |
| R2 | The `ProofVerdict` event seam (verdict↔settlement contract) | project | teleological | DEVELOP | **HIGH** |
| R3 | Exactly-once settlement against a STUB verdict | project | teleological | DEVELOP | **HIGH** |
| R4 | Funding / escrow-hold | project | teleological | DEVELOP | MED |
| R5 | Money state machine + notifications | project | teleological | DEVELOP | MED |
| R6 | The proof-verdict console (operator grades the recording) | project | teleological | DEVELOP | **HIGH** |
| R7 | The recording pipe (gateway first-boot + proof-capture-on) | project | teleological | DEEPEN | MED |
| R8 | The points pilot with a few real invited users | project | epistemic | TEST | **HIGH** |
| R9 | The proof→verdict integration pass (still owed) | project | epistemic | TEST | **HIGH** |
| R10 | The dispute path (absent; load-bearing at real money) | project | teleological | DEVELOP | MED |
| R11 | The M2 real-money delta (wallet + rail + legal + safety gate) | project | teleological | DEVELOP | HIGH *(gated on R1)* |
| R12 | Auto-release-unless-disputed (post-launch settlement graduation) | project | teleological | INVESTIGATE-FRONTIER | LOW |
| R13 | The trust-first direction (face-embedding fraud + clarifier-on) | project | teleological | INVESTIGATE-FRONTIER | LOW *(HIGH under the trust-first lens)* |

---

## Per-Route Records

### R1 — Resolve the launch-stance OPEN
- **kind/engagement:** epistemic · REFRAME — **Movement:** settle whether the live near-term goal is "reach a launchable money loop" or "build trust/identity depth first"; the answer re-frames the whole priority.
- **WHY:** critique split the priority claim — the gap-diagnosis is code-fact, but the *prescription* is goal-contingent (the user's revealed preference reads trust-first). **Priority HIGH · Confidence HIGH** (the OPEN is real and gating).
- **Guidance (full):** this is a *user decision*, not a build — surface it first; everything below assumes "launch is the goal" unless R1 says otherwise. If trust-first → R13 leads.

### R2 — The `ProofVerdict` event seam
- **teleological · DEVELOP** — **Movement:** define the verdict→settlement contract (`approved|rejected` + amounts) before building either side. **WHY:** it's the clean P1c→P2 interface; defining it first enables the stub-verdict (R3) and parallel build. **Priority HIGH · Confidence HIGH.**
  - Meaning-gaps: *who owns submitted→verified (console vs state-machine)* — mid — settle to avoid R5/R6 fighting.

### R3 — Exactly-once settlement against a STUB verdict
- **teleological · DEVELOP** — **Movement:** build the release engine (pay Jumper−commission / refund Launcher) with a unique release key + row-lock, backend-agnostic, driven by R2's event — tested against a *stub* operator-approve (no gateway). **WHY:** the highest-correctness build in the project; de-risking it *first and in isolation* is the biggest leverage point (settlement-first, not gateway-first). **Priority HIGH · Confidence HIGH.**
  - Meaning-gaps: *backend-agnostic boundary* — high — if violated, R11's rail balloons; *commission model* — mid.

### R4 — Funding / escrow-hold
- **teleological · DEVELOP** — **Movement:** Launcher budget → reversible `ESCROW_HOLD` through the settlement spine. **WHY:** R3 releases what this holds; no money to settle without it. Light build. **Priority MED · Confidence HIGH.** Parallel with R2/R6 (no R6 dependency).

### R5 — Money state machine + notifications
- **teleological · DEVELOP** — **Movement:** thread `funded→submitted→under-review→verified|rejected→paid|refunded`; notify each transition (reuse `notifier`). **WHY:** connective tissue making the loop legible. **Priority MED · Confidence MED.** Co-evolves with R3/R6.

### R6 — The proof-verdict console
- **teleological · DEVELOP** — **Movement:** operator views the recording vs the task's expected outcome → approve/reject → emits R2's verdict event. **WHY:** the load-bearing human-in-the-loop; *not* `approve_jump` (that's Jumper selection). **Priority HIGH · Confidence MED.**
  - Guidance (full): **reuse R3-Proof-Uploading's operator plumbing** — `_require_operator(OPERATOR_USER_IDS)`, the audit call, the approve/reject sibling, the subject-lookup endpoint scaffold. *Caveat (critique):* the reuse is the plumbing, **not** the verdict logic / money trigger / video-review UI — those are new.

### R7 — The recording pipe (gateway-boot + proof-capture-on)
- **teleological · DEEPEN** — **Movement:** first-boot the self-hosted Telegram gateway + flip `PROOF_UPLOAD_ENABLED`; the live byte path runs for real. **WHY:** upgrades R6's verdict input from "approve on trust" to "grade a real recording." **Priority MED · Confidence MED.** *Sequenced AFTER the stub-loop (R3+R8)* — it's the external-dependency risk, kept off the money-correctness critical path.

### R8 — The points pilot with real invited users
- **epistemic · TEST** — **Movement:** `SETTLEMENT_BACKEND=points`; run post→fund→jump→(operator-approve-on-trust)→settle→notify with a few real invited users; assert can't-double-pay / can't-double-submit. **WHY:** the reassembly test — validates exactly-once **and** the product hypothesis at zero risk; M1's proof-of-life. **Priority HIGH · Confidence HIGH.**

### R9 — The proof→verdict integration pass (still owed)
- **epistemic · TEST** — **Movement:** after R7, a second pass: real recording → real verdict → settlement, end-to-end. **WHY:** critique caveat on C2 — "settlement proven ≠ loop proven"; the proof→verdict integration is the product's novel part and isn't covered by the stub pilot. **Priority HIGH · Confidence HIGH** (owed before any real-money launch).

### R10 — The dispute path
- **teleological · DEVELOP** — **Movement:** a path for "Launcher and Jumper disagree." **WHY:** absent from every artifact; becomes load-bearing the moment real money flows (and is the precondition auto-release R12 presumes). **Priority MED · Confidence MED** (rises to HIGH at real money).

### R11 — The M2 real-money delta *(gated on R1)*
- **teleological · DEVELOP** — **Movement:** wallet linkage + TON rail (operator-manual send + `tx_ref`) + legal floor + the consolidated before-real-money safety gate. **WHY:** turns the validated loop onto real crypto. **Priority HIGH but GATED on R1 (the stance) + R3's backend-agnostic property.** **Confidence MED.**
  - Guidance: the detailed sub-routes already exist — see the launchable-mvp roadmap's `_route.md` (R8 wallet / R9 rail / R10 legal / R11 safety-gate). The identity floor is *partially pre-built* by Proof Uploading.

### R12 — Auto-release-unless-disputed *(post-launch graduation)*
- **teleological · INVESTIGATE-FRONTIER** — **Movement:** approve-by-timeout to lighten operator load. **WHY:** critique KILLED it as a *launch default* (pay-by-default fraud surface; presumes R10). Survives as a *scale* optimization gated on reputation + caps + R10. **Priority LOW** (do not ship at launch; explicit-approve first).

### R13 — The trust-first direction *(off the launch-loop path)*
- **teleological · INVESTIGATE-FRONTIER / DEEPEN** — **Movement:** the face-embedding cross-user fraud subsystem (own build: face model + biometric consent/retention) + turning on the dormant clarifier (task-consumer LLM quality). **WHY:** where the recent burst was heading; valuable but off the money-loop critical path. **Priority LOW under the launch lens · HIGH under the trust-first lens** — R1 decides which lens is live.

---

## Excluded (candidate-concepts considered, not routes)

| Candidate | Reason |
|---|---|
| Re-plan / replace the launchable-mvp roadmap | The roadmap stands; this inquiry *refines its sequencing* (settlement-first) — engaging "replace it" advances nothing. |
| Matching-engine work | Built + made real by Proof Uploading R3; not a gap. |
| The settlement spine (Step 1) | Done (committed 542affe); a completed substrate, not a direction. |
| DB-access tidiness / test infra | Committed + green; engaging it advances neither the loop nor the understanding. |

---

## Telemetry

- Mode: root / project-space (breadth) · entry: fresh
- Identities enumerated: 13 · teleological: 10 · epistemic: 3 (R1 REFRAME, R8/R9 TEST) · high-priority: 6 (+1 gated)
- Individuations: R6's "reuse R3 plumbing" folded as *guidance* (a how-to-build, not a separate direction); R12 split from R3 (auto-release is a distinct verdict-model direction, not a settlement sub-part); R13 keeps face-embedding + clarifier together (one off-path lens) — lean-to-split honored where directions genuinely differ.
- Uncertain-individuations: R5 ownership-of-submitted→verified (flagged as a meaning-gap on R2, not a separate route).
- Stale: none (fresh).
- Convergence: reached (territory swept at identity resolution; no new identities on re-sweep).
- Failure modes checked: Over-merge (avoided — R12/R13 kept distinct from the loop builds); Wrong-grain (identities, not manifestations); Goal-loss (every route biased to the launchable-loop goal + the R1 contingency); Selection-creep (R1 is listed as a route to *resolve*, not resolved here — no winner picked); Process-coupling (no control-flow moves).
- **Self-assessment: PROCEED** — the onward field is typed, goal-biased, and gated on the one genuine OPEN (R1).
