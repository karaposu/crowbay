# Sensemaking — Launchable MVP: Next 10 Steps

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_13-19__launchable-mvp-next-10-steps/_branch.md` (+ prior `surfacing.md`)

---

## SV1 — Baseline

We've built a lot (backbone, proof, gateway). The next 10 steps are basically the money half — funding, settlement, rail — plus the verdict. List them in build order.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- **C-built** [VERIFIED]: backbone + proof-capture + gateway are built; the Payment ledger MODEL exists but NO money engine writes to it.
- **C-unbuilt** [VERIFIED]: the `SETTLEMENT_BACKEND` flag + points backend, funding, settlement, the rail, wallet-linkage, the verdict/console, the money state machine, payout-approval, ToS, two-phase hold — all unbuilt.
- **C-build-order**: proof(done) → verify → settle-on-points → rail (re-confirmed).
- **C-points-first**: build the loop once on points, flip to TON (re-confirmed, not built).
- **C-launch-stance**: the open MUST (real-money-controlled recommended; the user wants real money).
- **C-manual-verify**: verification is MANUAL (operator console), not AI.

**Key Insights**
- **KI-two-milestones**: the "10 steps" are TWO macro-milestones — **M1 = the end-to-end loop on POINTS** (proves the product, no money/launch-stance) and **M2 = flip to REAL money** (the rail + the trust/legal floor + the stance).
- **KI-points-is-most-of-it**: per the settlement finding, "points ships almost everything — only the refund-send differs." So M1 (the points loop) is ~80% of the money work; M2 (the rail) is the real-money delta.
- **KI-step1-is-the-flag**: the verdict TRIGGERS settlement, which needs the `SETTLEMENT_BACKEND` flag + the points engine + a funded escrow to exist. So the true step 1 is the **flag + points backend** (the spine), not the verdict in isolation.
- **KI-stance-gates-M2-not-M1**: the launch-stance decision (a USER call) + the real-money external prereqs (TON creds, legal) gate M2 — but **M1 (the points loop) can start NOW with zero external deps**.
- **KI-clarifier-not-a-blocker**: the clarifier (in-progress, off) is a quality enhancer; tasks post directly; the MVP loop doesn't depend on it.

**Structural Points**
- The 10 steps = **M1 (the points loop, ~6 steps, buildable now)** + **M2 (real money, ~4 steps, gated on the stance)**; the boundary is the launch-stance decision.

**Foundational Principles:** FP-points-first (prove the product cheap, flip the flag for money); FP-build-order; FP-thinnest-loop (only the pieces that close the loop); FP-stance-gates-money (the stance precedes real money, not the points loop).

**Meaning-Nodes:** "the two milestones"; "the thinnest end-to-end loop."

### SV2 — Anchor-informed
The "10 steps" aren't a flat list — they're TWO milestones: **M1 = the end-to-end loop on POINTS** (steps 1–6; proves the product, no money/stance needed), **M2 = flip to REAL money** (steps 7–10; the rail + the floor + the stance). The bulk (M1) is the points loop; the rail (M2) is the real-money delta. The immediate next thing = step 1 (the `SETTLEMENT_BACKEND` flag), which the verdict + settlement hang off.

*Meta-inspection (post-SV2): H4 concept-names ("the two milestones", "the points loop", "the real-money delta") are real. H5 motivating facts = the VERIFIED code survey + the settlement finding ("points ships almost everything"). Solid.*

---

## Phase 2 — Perspective Checking

- **Technical:** M1 is mostly ledger + UI work (no crypto); M2 adds the rail (the on-chain delta). The **verdict/console (step 3) is the load-bearing new component** (the "operator cockpit"). The `SETTLEMENT_BACKEND` flag (step 1) is the architecture the loop hangs off — build it first.
- **Human/Founder:** the two-milestone framing answers "the path to launch" — build the loop on points (prove people use it), then flip to real money. It also answers "how close": M1 is the bulk; M2 is a flip + the rail + the floor.
- **Strategic:** points-first de-risks (prove the product before money/legal) — but the user wants REAL money, so M2 follows M1 closely; points isn't the destination. The launch-stance (step 7) is the gate to M2.
- **Risk/Failure (decisive):** the biggest risk is building the money/legal floor (M2) BEFORE proving the product (M1) — wasted work if the product flops. Points-first mitigates it. Second risk: the verdict/console is the one-operator manual-review bottleneck (a launch form; scale later). Third: the launch-stance (step 7) is a USER decision that could block M2 — surface it early so it's decided by the time M1 finishes.
- **Resource/Feasibility:** M1 has NO external dependencies (no crypto, no real money) → can start NOW. M2 needs real TON creds + an operator + legal (ToS) → has external prereqs.
- **Definitional/Internal-consistency:** this SYNTHESIZES the priors (minimal-launch's points-first + the 10 concepts; settlement's "points ships almost everything"; the rail-as-runbook; the build order) without contradiction. **Re-test confirms:** build order holds (proof done → verify next), points-first holds (the flag isn't built), the clarifier is substrate. One nuance surfaced: the clarifier is `CLARIFIER_BACKEND=off`, but tasks post directly → NOT a launch blocker.
- **Phase/Calibration (required):** the roadmap is phase-dependent — M1 (points, now) vs M2 (real money, after the stance + the rail). The phase gate IS the launch-stance decision (step 7).

### SV3 — Multi-perspective
The roadmap is two milestones with a phase gate (the launch-stance). **M1 (the points loop, buildable now, no external deps)** proves the product; **M2 (real money, gated on the stance + creds + legal)** is the flip + the rail + the floor. Step 1 = the `SETTLEMENT_BACKEND` flag (the verdict, funding, settlement hang off it). The clarifier is parallel polish, not a step.

*Meta-inspection (post-SV3): H1 — the 10 steps are distinct. H2 frame-scope — the right frame is the MONEY LOOP + the verdict (the unbuilt half); the backbone/clarifier/gateway are substrate, correctly out of the "steps." H3 — "10 steps for launchable MVP" presupposes the MVP is ~10 steps away; the survey confirms it's the money half + verdict (~10 steps).*

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 — Is the launchable MVP a POINTS launch or a REAL-MONEY launch?
- **Counter:** "Launch on points — it's the minimal, safest thing; that IS the MVP."
- **Why it fails (structural):** the user explicitly said real money (USDT/TON), and minimal-launch is explicit — "points proves the PRODUCT, not the MONEY; points is the safer first step, NOT a destination." So a points-only launch is the build/test stage, not the user's MVP.
- **Confidence:** HIGH. **Resolution:** the launchable MVP = a **controlled real-money launch** (TON, capped/invite, one operator); the PATH goes through a points-validated loop. **Fixed:** the MVP is real-money-controlled; points is the intermediate validation.

### Ambiguity 2 — What's the immediate step 1?
- **Counter:** "Step 1 = the verification verdict/console (the build order's 'verify' step, the immediate gap)."
- **Why it fails (structural):** the verdict TRIGGERS settlement, which needs the `SETTLEMENT_BACKEND` flag + the points engine + a funded escrow to exist — you can't "pay" without the ledger engine + a funded hold. The verdict in isolation is half a step.
- **Confidence:** HIGH. **Resolution:** step 1 = **the `SETTLEMENT_BACKEND` flag + the points backend** (the spine); the verdict/console + funding + settlement are the loop pieces that hang off it (steps 2–4). The build order's "verify" is realized as the verdict/console WITHIN the loop.

### Ambiguity 3 (load-bearing) — One flat 10, or two milestones?
- **Counter:** "Just list 10 steps in order; the milestone framing is over-structuring."
- **Why it fails (structural):** the launch-stance decision (a USER call) + the real-money external prereqs (TON creds, legal) create a HARD phase boundary between "the points loop (buildable now, no external deps)" and "real money (gated)." Ignoring it would mislead the user about what can start NOW (M1) vs what's gated (M2).
- **Confidence:** HIGH. **Resolution:** the 10 steps = **M1 (points loop, 1–6, buildable now)** + **M2 (real money, 7–10, gated on the stance + prereqs)**. The boundary is the launch-stance decision.

### Ambiguity 4 — Is the clarifier (in-progress, off) a launch blocker?
- **Counter:** "It's in-progress and `backend=off` — finish it before launch."
- **Why it fails (structural):** the clarifier is a quality enhancer (clean task drafts), not the money loop; tasks post via the direct launch flow; minimal-launch treats it as built backbone. The MVP loop (fund→prove→verify→settle) doesn't depend on it.
- **Confidence:** HIGH. **Resolution:** the clarifier is NOT on the MVP critical path; it can stay off/mock at launch (finishing it is parallel polish, not a launch step).

### SV4 — Clarified
The launchable MVP = a **controlled real-money launch** (TON, capped/invite, one operator). The path is two milestones: **M1 = the end-to-end loop on POINTS** (flag → funding → verdict/console → settlement → money state machine → points pilot; buildable NOW, proves the product), **M2 = flip to REAL money** (decide the stance → wallet linkage → the TON rail + flip to ton → the trust/legal floor + operator runbook + first capped funds; gated on the stance + creds + legal). Step 1 = the `SETTLEMENT_BACKEND` flag. The clarifier is parallel polish.

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed:** the MVP = controlled real-money (points = intermediate validation); two milestones M1→M2; step 1 = the `SETTLEMENT_BACKEND` flag + points backend; the launch-stance = the M1/M2 boundary (a USER call, surface early); the clarifier = parallel polish.

**Eliminated:** points-only-as-the-MVP (the user wants real money); verdict-as-step-1 (the flag + funding come first); flat-10-without-milestones (misses the phase boundary); clarifier-as-a-blocker.

**Remaining / open:** the launch-stance decision (USER) — gates M2; whether M1's points pilot needs real external users or internal validation (a scope sub-choice).

### SV5 — Constrained
Two milestones with a phase gate (the launch-stance). M1 (6 steps, buildable now, no external deps) + M2 (4 steps, gated on the stance + TON creds + legal). Step 1 = the `SETTLEMENT_BACKEND` flag.

---

## Phase 5 — Conceptual Stabilization

### SV6 — Stabilized Model: the 10 steps

**The launchable MVP = a controlled real-money launch** (TON-native, capped/invite, one operator) — NOT points-only (points is the build/test validation). The path, realized as **two milestones**:

**Milestone 1 — the end-to-end loop on POINTS (buildable NOW, no external deps; proves the product):**
1. **The `SETTLEMENT_BACKEND = off|points|ton` flag + the points backend** — the spine the whole loop hangs off (reuse the clarifier's backend-selector pattern).
2. **Task funding + escrow-hold** (points: the Launcher's points → a held escrow against the task).
3. **The verification verdict + operator review console** (flip `PROOF_UPLOAD_ENABLED` on; a human views the recording vs the expected outcome → approve/reject → SUBMITTED→VERIFIED/REJECTED). *(The gateway first-boot is the small infra prerequisite here, so proof flows.)*
4. **Settlement** (points: verified → payout-minus-commission to the Jumper's points balance; rejected/expiry → refund the Launcher; the release engine + exactly-once).
5. **The money state machine + money notifications** (funded → under_review → verified|rejected → paid|refunded; thread the loop, notify the right person).
6. **The end-to-end points pilot** — prove the product hypothesis (people post, Jumpers do + record, the operator reviews, points "settle").

**Milestone 2 — flip to REAL money (gated on the launch-stance + TON creds + legal):**
7. **Decide the launch stance** (USER: controlled/capped/invite recommended) — the M1/M2 gate; sets the weight of the floor.
8. **Wallet linkage** (where Jumpers/Launchers receive TON; paste-an-address is the lean form).
9. **The TON rail** (the custodial hot-wallet + the operator runbook, zero platform TON code; flip `SETTLEMENT_BACKEND=ton`) — the real-money backend; the refund-send is the only on-chain delta.
10. **The trust/legal floor + launch** (identity floor + payout-approval; platform ToS + crypto-risk disclosure; the two-phase claw-back hold; the operator runbook; first capped real funds).

The clarifier (in-progress, off) is parallel polish, not a launch step. **Step 1 is the immediate next thing.**

**Difference from SV1:** SV1 = "list the money half in build order." SV6 = "the MVP is a **controlled real-money launch**; the 10 steps are **two milestones** (the points loop now → flip to real money, gated on the stance); **step 1 = the `SETTLEMENT_BACKEND` flag, not the verdict**; the clarifier isn't a blocker; M1 proves the product before any money/legal risk."

---

## Self-Assessment (failure modes + telemetry)

- **Status-quo bias:** avoided — surfaced the unbuilt money half; did not blindly inherit "points-only" (clarified the MVP is real-money).
- **Premature stabilization:** 4 ambiguities each tested; perspectives produced new anchors (the two-milestone phase boundary; step-1-is-the-flag; the clarifier-not-a-blocker). Not premature.
- **Anchor dominance:** rests on independent anchors (the build order, points-first, the verdict-settlement coupling, the stance gate). No single pillar.
- **Perspective blindness:** the uncomfortable Risk question ("build the floor before proving the product?") was checked → points-first mitigates it.
- **Clean-resolution trap:** each resolution refuted its counter on structural grounds (settlement's "points ships almost everything"; the verdict-needs-settlement coupling; the stance phase boundary).
- **Self-reference:** n/a.
- **Synthesis re-test (carried to CONCLUDE):** build order — RE-TESTED, HOLDS (proof verified-built, verify is next); points-first — RE-TESTED, HOLDS (the flag isn't built); proof-capture-is-done — RE-TESTED, HOLDS (R4 code present); the clarifier — RE-TESTED, frame refined (substrate, NOT a launch blocker); settlement "points ships almost everything" — RE-TESTED, HOLDS (it's why M1 is ~80% of the money work).
- **Saturation:** perspectives saturated; SV1→SV6 delta large (flat-list → two-milestone real-money roadmap); anchors span 5 types. 4/4 ambiguities HIGH; 1 OPEN (the launch stance — a USER call).
- **Verdict: PROCEED.** The MVP is a controlled real-money launch reached via two milestones; the 10 steps are sequenced; step 1 is the `SETTLEMENT_BACKEND` flag; the launch-stance is the one open user decision gating M2.
