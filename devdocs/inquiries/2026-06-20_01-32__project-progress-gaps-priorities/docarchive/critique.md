# Critique — The Review's Load-Bearing Claims

## User Input

```
_branch.md + all prior outputs. Evaluate: (1) the central PRIORITY claim (money loop is THE priority; attribute burst ahead-of-sequence) — stress-test the trust-first counter. (2) Innovation survivors C2 (stub-verdict settlement-first — hides integration risk?), C1 (R3 = verdict template — real or superficial?), C6 (auto-release — fraud?), C3 (concierge — validates the engine?). (3) Whether the gaps/priorities ranking is right. Ground every verdict in the real code state.
```

---

## (a) Dimensions + Weights

Extracted from the problem (a priority-recommendation resting on the roadmap's inherited frame):

| Dim | What it asks | Weight |
|---|---|---|
| **D1 — Grounding** (external-anchor) | Does the claim match the *actual code state*? | CRITICAL |
| **D2 — Priority-validity** | Is the recommended next move the right one *given the user's real goal*? | CRITICAL |
| **D3 — Robustness** | Do the de-risking claims survive adversarial conditions (integration risk, fraud)? | CRITICAL |
| **D4 — Frame-premise soundness** | Does the inherited premise "endgoal = the money loop" still hold? | CRITICAL |
| **D5 — Feasibility/Actionability** | Can the recommendation be acted on cheaply + safely? | HIGH |
| **D6 — Coherence / culture-fit** | Does it respect the user's deliberate choices + the existing architecture? | MED |

**Frame-premise test (D4).** Load-bearing premises of the inherited frame: **FP-a** the endgoal is the smallest money loop (roadmap); **FP-b** matching/attribute-verification is not required for the minimal loop; **FP-c** the roadmap's critical path is correct. FP-a is the one the user's *recent behavior* (3 deliberate attribute-verification sessions + a request to build face-embedding next) can be read to contradict — prosecuted below.

---

## (b) Fitness Landscape

- **Viable:** recommendations that are code-grounded (D1) + de-risk without hiding risk (D3) + are stated as *goal-contingent* (D4) + respect the user's investment (D6).
- **Dead:** any recommendation that asserts a single unconditional "do X next" while the user's goal is genuinely open (D4 failure); any de-risking claim that lets "settlement proven" pass as "loop proven" (D3 failure); approve-by-default when money is irreversible (D3 fraud).
- **Boundary:** the priority-prescription (right *if* launch is the goal); auto-release (viable at scale, dangerous at launch).

---

## (c) Candidate Verdicts (prosecution → defense → collision)

### CANDIDATE 1 — The PRIORITY claim ("money loop is THE priority; attribute burst ran ahead-of-sequence")
**Prosecution (D4 frame-premise + user-perspective):** This rests on FP-a (endgoal = the money loop). But the user's *revealed* preference — what they actually built across three sessions, plus asking to build the face-embedding fraud subsystem *next* — reads as **trust-first**, not loop-first. If their live goal shifted to "build a trustworthy marketplace foundation," then the money loop is NOT the priority and "ahead-of-sequence" is simply wrong — the attribute work was on *their* sequence. Delivered bluntly, the claim also lands as "you built the wrong thing" — demoralizing and possibly false.
**Defense (D1):** The *gap* half is not a judgment — it's verifiable: `SETTLEMENT_BACKEND="off"`, no funding/settlement/state-machine service in `src/services/`, no proof-verdict, nothing has run end-to-end. That the money loop is the largest *unbuilt* piece is code-fact, goal-independent. And the review already flags the launch-now-vs-trust-first OPEN rather than asserting.
**Collision:** Split the claim. The **gap-diagnosis** ("the money loop is the largest unbuilt gap; it has never run") **SURVIVES** cleanly on D1 — it's code-grounded fact. The **priority-prescription** ("the money loop is what to do next") is **frame-contingent on D4** — true *iff* launch is the live goal. → **SURVIVE (diagnosis) + REFINE (prescription):** the prescription must be delivered as *goal-contingent and non-judgmental* — "if your near-term goal is a launchable loop, here's the priority; if it's trust-depth-first, the burst was on-sequence — which is it?" Not "you built the wrong thing."

### CANDIDATE 2 — C1 (R3 operator-write = reusable proof-verdict template)
**Prosecution (substance-axis, applying the mechanism literally):** Are they the same operation? R3 `verify_user`: operator types **multi-field attributes** (a form) → writes `VerificationData`, reversible. Proof-verdict: operator **watches a video** → **binary** approve/reject → triggers **settlement (money, ~irreversible)**. The video-review UI, the binary verdict logic, and the money trigger are NOT shared. The similarity is narrower than "template" implies.
**Defense:** C1 claimed the operator-review-*write pattern*, not the money/video parts. The genuinely reusable pieces are real + literal: `_require_operator(OPERATOR_USER_IDS)`, the audit call, the approve/reject *sibling* shape, the subject-lookup endpoint scaffold.
**Collision:** **SURVIVE (caveat):** the reuse is the **operator-gate + endpoint + audit + approve/reject plumbing** — real boilerplate savings — **NOT** the verdict logic, money trigger, or video UI (the hard parts). "S3 is cheaper because of R3" is true *modestly*. Don't let it read as "S3 is mostly done."

### CANDIDATE 3 — C2 (prove exactly-once settlement against a STUB verdict, before the recording pipe)
**Prosecution (specification-gap + failure-case):** Stub-verdict validation can hide the integration risk where real bugs live. Exactly-once is concurrency/idempotency on the *release* — legitimately verdict-independent — so stubbing is fine *for P2b's core*. BUT a stub that calls settlement directly does not exercise the real proof→verdict→settlement integration, and "operator approves on trust" in the pilot **skips the proof entirely** — so the pilot validates the MONEY path, not the proof→verdict path (the product's actually-novel part). Risk: "settlement proven" masquerading as "loop proven."
**Defense:** C2 explicitly defers the recording pipe as a "verdict input upgrade" — it never claimed to validate it. Isolating the highest-correctness piece (exactly-once) from the highest-external-dependency piece (the gateway) is sound; you test money-correctness without the flaky gateway, against the defined event seam (C5b).
**Collision:** **SURVIVE (sharp caveat):** C2 is a valid *sequencing* move — it de-risks **settlement correctness + the product hypothesis** early and cheaply. It does **NOT** de-risk the **proof→verdict integration**, which is still owed before launch as a second pass (real recording → real verdict → settlement). State both, or it over-promises.

### CANDIDATE 4 — C6 (auto-release-unless-disputed as the verdict model)
**Prosecution (fraud surface + failure-case):** Auto-release is **pay-by-default** — the opposite safety posture for irreversible money. A malicious Jumper submits garbage; an inattentive/away Launcher doesn't dispute in N days → money auto-releases for undone work. At launch (few watchers, no reputation, **no dispute system** — C5a confirms it's absent), this is directly exploitable. C6 also conflates the roadmap's **claw-back** (a hold on *withdrawal finalization*, after a verdict) with **skipping the verdict** — different primitives.
**Defense:** Marketplace-proven at scale (Upwork/Fiverr); lightens operator load; offered as an option, not a mandate.
**Collision:** **KILL as a launch default** (constructive seed retained): at launch the safe verdict is **approve-by-ACTION** (operator or Launcher explicitly approves), never approve-by-timeout. Auto-release **SURVIVES as a post-launch graduation**, gated on reputation + caps + an actual dispute system. This corrects the innovation: do not ship auto-release in the first loop.

### CANDIDATE 5 — C3 (concierge / manual loop)
**Prosecution:** A manual loop validates *demand* (do people post/do tasks?) but NOT the **exactly-once settlement engine** — the highest-correctness risk. A human paying by hand is itself the error-prone double-pay path the engine exists to prevent. "Concierge instead of the engine" would leave money-correctness untested.
**Defense:** C3 was scoped to the product hypothesis, complementary to (not a replacement for) the engine + pilot.
**Collision:** **SURVIVE (caveat):** valid as a cheap *demand* signal; it validates *whether anyone wants this*, not *whether the money moves correctly*. Useful **if** the user wants a product signal before investing in the engine — explicitly complementary.

### CANDIDATE 6 — The gaps/priorities RANKING (right or mis-ordered?)
**Prosecution:** The innovation itself re-sequenced it — C2 shows **settlement (S4) can precede the gateway/recording pipe (S3 infra)** by stubbing the verdict. So the decomposition's "verdict-path first" front-loads the gateway (an external dependency) unnecessarily.
**Defense:** The decomposition's *dependency graph* is correct (settlement consumes a verdict event); the re-sequencing is a refinement (stub that event), not a contradiction. Both put verdict+settlement at the heart.
**Collision:** **SURVIVE (cluster level) + REFINE (internal order):** the cluster ranking holds (verdict+settlement = heart; gating + dormant later), but the *within-M1* order should be **event-seam → settlement-against-a-stub-verdict → funding → points pilot → THEN gateway + recording pipe** — de-risk money-correctness before taking on the external-dependency infra.

---

## (d) Coverage Map

| Region | Status |
|---|---|
| Gap-diagnosis (code state) | Evaluated — SURVIVES (D1 strong, external-anchored to config flags + service absence) |
| Priority-prescription | Evaluated — REFINE (goal-contingent; D4) |
| Innovation survivors C1/C2/C3 | Evaluated — SURVIVE with caveats |
| C6 auto-release | Evaluated — KILL-as-launch-default / graduation |
| Ranking / sequencing | Evaluated — SURVIVE + REFINE internal order |
| Unexplored | The user's *actual* current goal (launch vs trust-first) — **not resolvable by critique; it's the OPEN to put to the user** |

---

## (e) Signal — TERMINATE with ranked survivors

**Clean SURVIVE (no critical caveat):** the **gap-diagnosis** — the money loop is the largest unbuilt gap and has never run end-to-end (code-grounded).

**Ranked survivors / the corrected recommendation:**
1. **Gap-diagnosis** (SURVIVE, HIGH) — money loop S2–S6 absent; settlement off; never run end-to-end; 4 subsystems built-but-off; verdict≠selection.
2. **The "thinnest viable loop" sequencing** (SURVIVE + REFINE) — event-seam → **settlement-against-a-stub-verdict** (de-risk exactly-once first, no gateway) → funding → **points pilot with a few real invited users** → then the gateway + recording pipe.
3. **Priority-prescription** (REFINE → goal-contingent) — recommend the money loop **only as conditional on "is launch the live goal?"**; do not deliver "you built the wrong thing." The attribute burst was deliberate, valuable, and left reusable operator plumbing (C1).
4. **Caveats that must travel with the recommendation:** (a) settlement-proven ≠ loop-proven — the proof→verdict integration is still owed (C2); (b) the verdict reuse from R3 is plumbing, not the hard parts (C1); (c) **drop auto-release as a launch default** — explicit-approve at launch (C6); (d) the **dispute path is absent** and becomes load-bearing at real money (C5a).

---

## Convergence Telemetry

- **Dimension coverage:** 6 dimensions; D1/D3/D4 (the critical ones) each discriminated (produced different verdicts across candidates). No dead dimensions.
- **Adversarial strength:** STRONG — the frame-premise prosecution (D4) split the priority claim; C6 was killed-as-default; C1/C2 caveated on substance-axis. Not rubber-stamped, not nitpicked (survivors survive on real, code-grounded strengths).
- **External-anchor:** SATISFIED — verdicts cite actual code (`SETTLEMENT_BACKEND="off"`, absent services, R3's `_require_operator`/audit, `approve_jump`=selection). Not quarantined.
- **Landscape stability:** STABLE — one clean SURVIVE (the gap-diagnosis) + a corrected sequencing.
- **Failure modes checked:** Rubber-Stamping (avoided — a KILL + multiple REFINEs); Nitpicking (avoided — survivors kept); Inherited-Frame Preservation (caught — the FP-a goal premise was prosecuted, producing the priority's goal-contingency); Wrong-Dimensions (D4 frame-premise added explicitly).
- **Verdict: PROCEED** — the review's spine is sound *after* two corrections: (i) the priority must be **goal-contingent**, not asserted; (ii) **settlement-first via stub-verdict** is the better sequence than gateway-first, and **auto-release is dropped** as a launch default.
