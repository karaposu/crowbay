# Sensemaking — Crowdjump Progress / Gaps / Priorities

## User Input

```
_branch.md + surfacing.md (the surfaced project state + 4 frontier flags). Build the stable progress model + meaningful gaps; disambiguate F1 (proof-verdict vs attribute-extraction); address F2 (attribute-verification burst = priority divergence or foundation-first?); span launch-readiness / vision-completeness / correctness.
```

---

## SV1 — Baseline Understanding

Crowdjump has had a lot built recently (settlement spine, Proof Uploading R1–R3, all green, all committed). First impression: "strong, steady progress; the product is filling in." The ask is to confirm that and name what's left.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- C1 — The stated endgoal is **the smallest end-to-end money loop** (the "launchable MVP"): post → fund → jump → proof → **verdict** → settle → notify. (roadmap finding, verbatim scope.)
- C2 — **Points-first**: validate the whole loop on zero-risk internal points, then flip one flag to real TON.
- C3 — Real-money + real-ID launch needs a trust/legal floor (identity floor, ToS, claw-back, payout-approval).

**Key Insights**
- K1 — The money loop is **stalled at Step 1**: `SETTLEMENT_BACKEND` exists but is `off`; S2 (funding), S3 (proof-verdict), S4 (settlement), S5 (state machine), S6 (pilot) are **confirmed-absent in code**.
- K2 — The recent 3-commit burst (Proof Uploading R1/R2/R3) advanced the **attribute-verification** pipeline — which the roadmap's own `_route.md` placed **off the money-loop critical path**.
- K3 — **"Built ≠ live."** Four subsystems are built-but-OFF (settlement spine, proof-capture, clarifier) or un-booted (gateway). The loop has **never run end-to-end** — no points pilot has ever executed.
- K4 — **Settlement (S4), the exactly-once release engine, is the single highest-correctness unbuilt piece** — and it's not started.

**Structural Points**
- S-P1 — The product has three layers: the **money loop** (the product), the **trust/matching layer** (verified attributes → audience filter), and the **quality layer** (clarifier task-consumer LLM).
- S-P2 — `approve_jump`/`reject_jump` = the Launcher **selecting** a Jumper (claim stage). This is NOT the proof verdict.

**Foundational Principles**
- P1 — Matching / attribute-verification is **not required for the minimal money loop** — at launch, tasks can be open to all; audience-gating is a refinement.
- P2 — The roadmap is the authoritative progress baseline (it was itself code-verified).

**Meaning-Nodes**
- M1 — "the gap between *built* and *launchable*."
- M2 — "two things both called *verification*."

### SV2 — Anchor-Informed Understanding

The rosy SV1 shifts. Progress is real but **concentrated off the launch-critical path**. The launchable-MVP money loop is no closer than it was right after Step 1 — the burst since then built the trust layer, not the loop. The single sentence: *much was built; the product (the money loop) was not advanced.*

*(Meta-inspection H4/H5: the concept "money loop" and the example "the 3-commit burst" are the user's own framing + verifiable git facts — not loop-coined. Clean.)*

---

## Phase 2 — Perspective Checking

- **Technical/Logical:** Confirmed in code — `src/services/` has `ledger.py` + `settlement_backend.py` only; no funding/settlement/state-machine service; no proof-verdict endpoint. The spine exists but nothing writes through it. → anchor K1.
- **Human/User:** The user built Proof Uploading **deliberately and carefully** (3 design conversations, biometric/legal nuance). They clearly value trust/anti-fraud. The attribute work is not aimless — it serves a real future need. → anchor: the burst was intentional, not drift.
- **Strategic/Long-term:** For the **stated** endgoal (a launchable money loop), the money loop *is* the product; attribute-verification is a refinement that can follow launch. Three commits of runway went to a post-launch-shaped capability. → anchor: opportunity-cost against the endgoal.
- **Risk/Failure:** Nothing has ever run end-to-end. The **highest-risk** piece (exactly-once settlement) is unbuilt. The live byte paths (recording upload, selfie) have never executed against a real gateway. → anchors K3, K4.
- **Resource/Feasibility:** The roadmap judged M1 (the points loop) "**buildable now, no external dependencies**, ~80% of the money work." So the largest gap is also the most *achievable* — it's not blocked, it's just not begun. → anchor: the gap is cheap to close relative to its value.
- **Ethical/Systemic:** Paying strangers irreversible crypto **does** need an identity floor (roadmap S10). So attribute-verification is not *purely* off-path — it partially pre-builds the M2 trust floor. → anchor: the burst has real M2 value, just sequenced early.

### SV3 — Multi-Perspective Understanding

The picture stabilizes into a **tension**, not a verdict: the attribute-verification burst was *intentional and not worthless* (it pre-builds the M2 identity floor), **but** it advanced ahead of the money loop, which is the launch-critical path and the largest gap. The reframe: this isn't "wrong work," it's **work sequenced ahead of the critical path**. The meaningful gaps live in the money loop and in "built ≠ live."

---

## Phase 3 — Ambiguity Collapse

### Ambiguity A1 (F1) — what does "verification" mean here?
**Strongest counter-interpretation:** "Proof Uploading R3 *is* the verification the money loop needs — the operator reviews a proof and writes a verdict; that's the same operator-review the roadmap's Step 3 describes."
**Why the counter fails (structural grounds):** They are different operations on different data with different downstream effects. R3 (`verification.py: verify_user`) extracts **identity attributes** (age/gender/location) from an **ID/selfie** and writes `VerificationData` → consumed by **matching** (audience filter). The money-loop Step 3 is a **pass/fail verdict on a task screen-recording** that triggers **settlement** — no such code exists (`approve_jump` is Jumper *selection*, not proof-grading; no settlement is invoked anywhere). Same word, two operations; one is built, the other isn't.
**Confidence:** HIGH (grounded in distinct code paths + distinct downstream consumers).
**Resolution:** "Verification" splits into **attribute-extraction** (built: Proof Uploading) and **proof-verdict** (unbuilt: money-loop S3). The money loop needs the latter.
**What is now fixed:** the proof-verdict console is a confirmed gap, not satisfied by R3.
**No longer allowed:** treating Proof Uploading as having advanced the money loop.
**Depends on this:** the priorities ranking (S3 is a real unbuilt MUST).

### Ambiguity A2 (F2) — is the attribute burst a priority divergence or foundation-first?
**Strongest counter-interpretation:** "It's foundation-first — you can't run a real-money marketplace without identity verification, so building it now is correct sequencing."
**Why the counter partially holds but doesn't override (structural grounds):** True that the M2 trust floor (S10) needs an identity floor — so the work has real future value. BUT (i) the **minimal money loop does not need it** (P1: tasks can launch open-to-all on points), (ii) the roadmap explicitly placed it off the critical path, and (iii) it was built **before** the loop it's meant to protect even exists — protecting a loop that can't yet run. So the counter establishes "not worthless," not "correctly sequenced."
**Confidence:** MED — this is a *priority* judgment, contingent on the user's near-term goal. If the goal is "get to a launchable loop," it's ahead-of-sequence; if the goal shifted to "build the trust foundation first," it's on-sequence. **Flagged OPEN: which is the live near-term goal — launch the money loop, or build trust depth first?**
**Resolution (provisional, pending the user's goal):** treat the money loop as the critical path (per the stated endgoal C1); classify the attribute burst as **valuable but ahead-of-sequence** — done enough; not to be extended (face-embedding, R4 cockpit) *ahead of* the money loop.
**What is now fixed:** the money loop is the priority spine **if launch is the goal**.
**No longer allowed:** silently continuing to deepen the trust layer as if it were the critical path.
**Depends on this:** the entire priorities ranking.

### Ambiguity A3 — is "built" the same as "launchable"?
**Strongest counter-interpretation:** "223 tests pass, everything's committed — the built parts are done."
**Why the counter fails (structural grounds):** "Tests pass" ≠ "runs end-to-end." `SETTLEMENT_BACKEND=off`, `PROOF_UPLOAD_ENABLED=False`, `CLARIFIER_BACKEND=off`, `TELEGRAM_API_BASE=None` — the integrated system has never executed; the live gateway byte paths are stubbed in tests and have never run for real. The points pilot (S6) — the first true end-to-end run — does not exist.
**Confidence:** HIGH (flag states + absence of any pilot are verifiable).
**Resolution:** "built" = unit-correct; "launchable" additionally requires **live end-to-end** (the points pilot). The gap between them is itself a meaningful gap.
**What is now fixed:** the points pilot (S6) is a distinct, load-bearing missing artifact — not implied by green tests.

### SV4 — Clarified Understanding

Three collapses land: (A1) the money loop's verdict is unbuilt and is NOT the Proof Uploading work; (A2) the attribute burst is valuable-but-ahead-of-sequence, with the live near-term goal flagged OPEN; (A3) green tests don't mean the loop runs — it never has. What's clear: the **meaningful gaps are the money loop (S2–S6) and the built-but-never-run integration gap.**

---

## Phase 4 — Degrees-of-Freedom Reduction

**Now fixed:**
- The money loop is the launchable-MVP product and its **largest gap**; S1 done, S2–S6 absent.
- The **proof-verdict console (S3)** + the **exactly-once settlement engine (S4)** are the load-bearing unbuilt components.
- Nothing has run end-to-end; the **points pilot (S6)** is the missing proof-of-life.
- The gateway has never first-booted (blocks S3's live proof path).
- Attribute-verification is "done enough"; matching is real but not loop-required.

**Eliminated:**
- "The project is near launch" (the money half is unbuilt).
- "Attribute verification = the money verdict" (two operations).
- "Green tests ⇒ launchable" (never run integrated).

**Viable paths forward:**
- **(a) Resume the money loop** — S3 (verdict, +gateway boot) + S4 (settlement) + S2 (funding) → S6 (points pilot). [on the stated critical path]
- **(b) Deepen the trust layer** — face-embedding fraud subsystem, R4 cockpit UI. [off critical path; ahead of sequence]
- **(c) Turn on + pilot what's built** — flip flags, boot the gateway, run an end-to-end slice. [de-risks "built ≠ live"]

### SV5 — Constrained Understanding

The solution space narrows to: **if launch is the goal, path (a) dominates** — and (c) folds into it (the points pilot IS the turn-on-and-run). Path (b) is legitimate but should wait. The one degree of freedom left is the OPEN from A2: **is launch the live near-term goal?** Everything else is fixed by it.

---

## Phase 5 — Conceptual Stabilization

### SV6 — Stabilized Model

**Crowdjump has a strong backbone and two well-built spines — but the product itself, the money loop, is its largest gap, and it is stalled at Step 1.**

- **Progress (what's real):** a solid backbone (auth, task-post, jump, matching, notifications, bot UX); the settlement **spine** (Step 1, off); proof-capture (gated); and a carefully-built **attribute-verification** pipeline (Proof Uploading R1–R3) that makes matching real. Strong test + commit discipline (223 green).

- **The meaningful gaps, in priority order under the launch lens:**
  1. **The proof-VERDICT → SETTLEMENT engine (S3 + S4)** — the load-bearing missing heart of the money loop. S3 (operator grades the screen-recording → pass/fail) needs the gateway's first boot; S4 (exactly-once release) is the highest-correctness build in the whole project. *Neither is started.*
  2. **Funding / escrow-hold (S2)** + **the money state machine (S5)** — the lighter connective pieces that bracket S3/S4.
  3. **The end-to-end points pilot (S6)** — the first time the loop *ever runs*; closes the "built ≠ live" gap and validates S4's exactly-once guarantee at zero risk.
  4. **Gating decisions** — the launch-stance (S7, a USER call) and the legal floor (ToS, KYC retention GDPR-vs-AML, biometric) — block M2 (real money + real ID).
  5. **Dormant value** — the clarifier (task-consumer LLM) is built but off; matching is real but loop-optional.

- **The central correction (F2 resolved):** the recent attribute-verification burst was **intentional and not wasted** (it pre-builds the M2 identity floor), but it ran **ahead of the critical path**. The honest read: *don't extend the trust layer further (face-embedding, R4 cockpit) until the money loop runs.*

- **The one OPEN (yours):** is the live near-term goal **"reach a launchable money loop"** (→ resume S2/S3/S4→S6) or **"build trust/identity depth first"** (→ the attribute burst was on-sequence)? The roadmap says the former; this review assumes it unless you say otherwise.

**How SV6 differs from SV1:** SV1 read steady forward progress. SV6 says progress was real but **sequenced off the launch-critical path** — the money loop, the actual product, is the largest gap and hasn't moved since Step 1; the single most meaningful gap is the proof-verdict→settlement engine, the single most meaningful risk is that the loop has never run, and the priority (if launch is the goal) is to return to the money loop.

---

## Telemetry

- SV1→SV6 delta: **large** (steady-progress → progress-sequenced-off-critical-path). Healthy.
- Perspective saturation: 6 lateral perspectives; Risk + Strategic + Ethical each produced new anchors (opportunity-cost, never-run, identity-floor-value). Reached.
- Ambiguity resolution: 3/3 collapsed; A2 carries an explicit OPEN (the live near-term goal) — flagged, not dropped.
- Anchor diversity: constraints + insights + structural points + principles + meaning-nodes, across 6 perspectives. Multi-dimensional.
- Failure modes checked: Status-quo bias (avoided — did not protect the "steady progress" read); Anchor-dominance (the money-loop anchor was stress-tested by the foundation-first counter, not allowed to dominate uncontested); Clean-resolution (A2 kept MED + OPEN rather than forced clean).
