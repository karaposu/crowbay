# Sensemaking — Criterion-Generation: specificity + honesty

## User Input

```
_branch.md + surfacing.md (4 frontier flags + the key discovery: the clarifier is already a propose-and-confirm loop, observable-framed, CJ-K4-floored). Build the stable model: the specificity ladder, the knowledge-source routing, the invariant-targeting reframe, the honesty/abstention constraint (+ why it needs STRUCTURAL support, not self-reported confidence), the per-level verdict validation. Resolve: is concrete always possible? what keeps a meta criterion validatable (the CJ-K4 floor)?
```

---

## SV1 — Baseline Understanding

The user's instinct seems right: generate concrete criteria where the LLM knows, meta where it doesn't, be honest. The question is how to make that rigorous rather than a hope.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- C1 — The criterion is **frozen** and the verdict checks against it → a **wrong concrete criterion judges the Jumper against fabricated specifics** (the worst failure).
- C2 — Tasks are dynamic; some target things the LLM doesn't know concretely (an obscure site's UI).
- C3 — The criterion must stay above the **verifiable-in-principle floor** (CJ-K4) — observable enough to judge.

**Key Insights**
- K1 — **Not greenfield:** the clarifier is already a *propose-and-confirm* loop (LLM infers a target/action/end-state + asks the Launcher to confirm/paste), already framed *on-screen-observable*, already floored by CJ-K4. The design refines the **PROPOSE** half + names the **meta form**.
- K2 — **The meta criterion = the task's observable INVARIANT.** Concretize the load-bearing `[target]`/`[observable end-state]`, abstract the incidental UI path. The "unknown signup screen" is *incidental*; "an account was created on <target>" is the *invariant*, knowable from the general pattern.
- K3 — **Honesty can't rest on the LLM's self-reported confidence** — LLMs are systematically miscalibrated (confidently wrong). It needs **structural** support.
- K4 — **The Launcher is the best source** for obscure specifics; **meta is the honest FLOOR, not the goal** — it's looser, shifting more work to the verdict's judgment.

**Structural Points**
- SP1 — The **specificity ladder:** concrete-instance → meta-invariant → too-vague→reject (CJ-K4).
- SP2 — The **knowledge sources:** the Launcher's task text / the LLM's genuinely-known referents / *asking* the Launcher.
- SP3 — The **verdict per level:** concrete → check the specific steps; meta → check the observable invariant.

**Foundational Principles**
- P1 — **An honest meta criterion beats a confident-wrong concrete one.** (the user's core)
- P2 — **Concreteness comes from the most reliable available source** (Launcher > known-LLM > ask); meta is the fallback.
- P3 — **A criterion is acceptable iff observable** (above CJ-K4), regardless of its specificity level.

**Meaning-Nodes**
- M1 — "calibrate specificity to honest knowledge."
- M2 — "concretize the load-bearing, abstract the incidental, never fabricate."

### SV2 — Anchor-Informed Understanding

The framing sharpens: the LLM's lack of concrete UI knowledge is **mostly fine**, because the UI path is *incidental* — the criterion doesn't need it. What's *load-bearing* — the **target** (which site) and the **observable outcome** — comes from the Launcher (target) and the general pattern (the outcome-invariant). So the hallucination risk is concentrated narrowly: **fabricating a load-bearing specific** (a wrong target/URL), which is exactly where grounding + the Launcher's confirmation catch it.

---

## Phase 2 — Perspective Checking

- **Technical:** the clarifier's proposal (CJ-I2/I3/I4) should be **grounded** — assert a concrete `[target]`/`[end-state]` only when derivable from the Launcher's text or a genuinely-known referent; ungrounded → propose the meta invariant or ask. The criterion carries its **specificity level**. → K3, the grounding anchor.
- **Human/Launcher:** the Launcher knows their obscure site → the propose-and-confirm loop should **lean on them** (paste the URL, confirm the end-state). They are the concreteness source. → P2.
- **Human/Jumper:** a meta criterion is **fairer** than a wrong concrete one (not held to fabricated specifics) but **looser** (more interpretation) — the bar must still be clear enough to know what to record. → C1, K4.
- **Strategic:** meta gives **coverage** (obscure tasks work) but trades specificity; push toward concreteness (lean on the Launcher) where it's load-bearing, accept meta where it's incidental. → K4.
- **Risk/Failure:** three failure ends — confident-wrong-concrete (the headline), meta-too-vague (below CJ-K4), and LLM-self-confidence-unreliable (F4). → C1, C3, K3.
- **Resource/Feasibility:** the propose-and-confirm loop is **already built** — the refinement is to ground the proposal + add the level + the meta fallback. A refine, not a rebuild. → K1.
- **Ethical/Systemic:** honesty is a **fairness** property — a fabricated bar is unjust to the Jumper. Prefer "honest and slightly loose" over "precise and possibly wrong." → P1.

### SV3 — Multi-Perspective Understanding

The model settles into a clean shape: **the criterion concretizes only the load-bearing slots (from reliable sources), abstracts the incidental, and degrades to the observable invariant when concreteness isn't honestly available — and honesty is enforced structurally (grounding + confirm + abstain), not by trusting the LLM's confidence.** The Launcher is the concreteness engine for obscure tasks; the CJ-K4 floor is the line below which meta becomes reject.

---

## Phase 3 — Ambiguity Collapse

### Ambiguity A1 — is concrete always possible?
**Strongest counter-interpretation:** "With enough asking, the Launcher can always provide the concrete specifics — so concrete is always achievable, and meta is just laziness."
**Why it fails (structural grounds):** (i) some Launchers won't/can't fully specify; (ii) over-asking is real friction that kills task-posting; and decisively (iii) some tasks are **inherently variable** — a signup flow differs by Jumper, region, or A/B test — so a *pixel-concrete* criterion would be **wrong for some Jumpers**. Concrete-everywhere isn't just impossible, it's sometimes *incorrect*.
**Confidence:** HIGH.
**Resolution:** concrete is **not always possible, and not always desirable.** Concretize the **load-bearing** slots (target, observable outcome) as far as reliable sources allow; **abstract the incidental/variable**; meta is the honest fallback for the rest.
**Fixed:** concrete-everywhere is rejected as a goal. **No longer allowed:** forcing concreteness onto incidental/variable UI details.

### Ambiguity A2 — what keeps a meta criterion validatable (not too-vague)?
**Strongest counter-interpretation:** "A meta criterion ('a signup happened') is too vague to judge consistently — it collapses back into operator guessing."
**Why it fails (structural grounds):** a meta criterion is **not vague — it names the observable INVARIANT.** "The recording shows an account-creation form filled and submitted on <target>, and a post-signup success state" is a *specific, checkable claim* a general judge can verify from the recording **without the URL**. What's abstracted is the incidental UI path, **not** the observable outcome. The **CJ-K4 floor is exactly the test:** is there an on-screen moment a recording could show? Meta-naming-an-observable-invariant is above the floor; meta-naming-no-on-screen-moment ("engagement happened") is below → rejected/transformed.
**Confidence:** HIGH.
**Resolution:** a meta criterion is validatable **iff it names an observable invariant** (a concrete on-screen outcome), even while abstracting the path. The floor distinguishes acceptable-meta from too-vague.
**Fixed:** "meta" ≠ "vague"; meta = **abstract-path + concrete-observable-outcome.**

### Ambiguity A3 (F4) — how is honesty *enforced*, not just hoped?
**Strongest counter-interpretation:** "Instruct the LLM to be honest and report its confidence, then trust it."
**Why it fails (structural grounds):** LLMs are systematically **miscalibrated** — a self-reported "I'm sure the URL is X" is unreliable, so honesty-by-instruction alone fails exactly when it matters.
**Confidence:** HIGH.
**Resolution:** honesty is **structural, in three layers:** (i) **GROUNDING** — assert a concrete `[target]`/`[end-state]` only when derivable from the Launcher's text or a genuinely-known referent; ungrounded specifics default to meta or a question. (ii) **PROPOSE-AND-CONFIRM** — the Launcher confirms/corrects the proposal (the existing loop catches a wrong inference). (iii) **ABSTAIN-TO-META** — when grounding fails *and* the Launcher doesn't supply it, degrade to the observable invariant rather than guess.
**Fixed:** honesty = grounding + confirm + abstain. **No longer allowed:** the LLM's self-assessed confidence as the honesty mechanism.

### Ambiguity A4 — the source routing for concreteness?
**Resolution:** priority — **(1) the Launcher's task text** (most reliable for *their* task) → **(2) the LLM's genuinely-known referents** (popular sites) → **(3) ASK the Launcher** (the propose-confirm question) when a *load-bearing* specific is missing → **(4) the META invariant** when even asking fails or the detail is incidental/variable.
**Confidence:** HIGH.

### SV4 — Clarified Understanding

Four collapses land: (A1) concrete-everywhere is neither possible nor desirable; (A2) meta = abstract-path + observable-outcome, validatable above the CJ-K4 floor; (A3) honesty is structural (grounding+confirm+abstain), not self-reported confidence; (A4) concreteness routes Launcher→known-LLM→ask→meta. What's clear: **the LLM's missing UI knowledge mostly doesn't matter (the UI is incidental); the only load-bearing specifics come from the Launcher or a known referent, and meta covers the honest rest.**

---

## Phase 4 — Degrees-of-Freedom Reduction

**Now fixed:**
- The **specificity ladder:** concrete-instance / meta-invariant / reject (CJ-K4).
- **Concretize load-bearing, abstract incidental.**
- **Honesty is structural** (grounding + Launcher-confirm + abstain-to-meta).
- **Meta = observable invariant** (above CJ-K4); the criterion carries its **level**.
- **Source priority:** Launcher > known-LLM > ask > meta.

**Eliminated:** concrete-everywhere as a goal; meta-as-vagueness; honesty-by-self-reported-confidence; fabricating ungrounded specifics; forcing concreteness on incidental/variable UI.

**Viable path:** refine the existing propose-and-confirm loop — ground the proposal, add the specificity-level, add the meta fallback, keep the CJ-K4 floor.

### SV5 — Constrained Understanding

The solution space narrows to one mechanism: **a grounded, confirm-backed, abstain-capable proposal that targets the observable invariant — concretizing the load-bearing slots from reliable sources and degrading honestly to meta for the incidental/unknown, with the CJ-K4 floor as the reject line.** The open knobs are mostly tuning (how aggressively to ask the Launcher vs abstain to meta; how to represent the specificity-level).

---

## Phase 5 — Conceptual Stabilization

### SV6 — Stabilized Model

**Criterion-generation should produce the criterion at the specificity its honestly-available knowledge supports — concrete where grounded, meta (the observable invariant) where not — and never fabricate. The user is right that concrete isn't always possible; the sharper point is that over-concretizing the *incidental* UI is itself wrong.**

- **Is concrete always possible? No — and that's correct.** The criterion should **concretize the load-bearing slots** (the target, the observable outcome) and **abstract the incidental/variable** (the exact UI path, which differs per Jumper/region anyway). The LLM's missing knowledge of an obscure site's signup *screen* mostly doesn't matter, because the screen is incidental — the load-bearing specifics are the **target** (from the Launcher) and the **outcome invariant** (from the general pattern the LLM *does* know).

- **The mechanism is the existing propose-and-confirm loop, refined three ways:**
  1. **Ground the proposal** — assert a concrete target/outcome only from the Launcher's text or a genuinely-known referent.
  2. **Abstain to the meta invariant** — "the recording shows <observable outcome> on <target>" — when grounding fails on an incidental/variable/unknown detail.
  3. **Floor it (CJ-K4)** — a meta criterion that names *no* observable on-screen moment is rejected or transformed to a proxy.

- **"Meta" is not "vague."** It **abstracts the UI path while keeping a concrete observable outcome**, so a general judge (human or LLM) can still validate it from the recording — with more interpretation than a concrete step-list, but bounded to a real on-screen invariant. The CJ-K4 floor is the line: *is there an on-screen moment a recording could show?*

- **Honesty is structural, not self-reported.** Because LLMs are confidently wrong, honesty comes from **grounding + the Launcher's confirmation + abstain-to-meta** — never from trusting the model's "I'm sure." The Launcher is the primary concreteness source; **lean on the existing ask-loop** for obscure tasks.

- **Meta is the honest floor, not the goal.** It buys coverage (obscure tasks work) but is looser, shifting more work to the verdict's judgment — so prefer grounded concreteness for the load-bearing slots, and accept meta only where concreteness isn't honestly available.

**How SV6 differs from SV1:** SV1 took "concrete where known, meta where not, be honest" at face value. SV6 makes it rigorous and corrects one thing: the worry "the LLM can't know the exact signup screen" mostly **dissolves** — the screen is *incidental*, so the criterion doesn't need it; only the **target + the observable outcome invariant** are load-bearing, and those come from the Launcher + the general pattern. And it relocates "honesty" from a hope-the-LLM-is-honest instruction to a **structural** mechanism (ground + confirm + abstain), because the LLM's self-confidence can't be trusted.

---

## Telemetry

- SV1→SV6 delta: **large** (take-the-framing-at-face-value → invariant-targeting + structural-honesty, with the "unknown UI" worry dissolved as incidental).
- Perspective saturation: 7 perspectives; Technical (grounding), Launcher (concreteness source), Risk (calibration-unreliability) each produced new anchors. Reached.
- Ambiguity resolution: 4/4 collapsed; open knobs (ask-vs-abstain aggressiveness; level representation) flagged as tuning, not gaps.
- Anchor diversity: 5 anchor types across 7 perspectives.
- Failure modes checked: Status-quo bias (didn't just bless the user's framing — corrected "the LLM can't know the screen" to "the screen is incidental"); Clean-resolution (A3 honesty resisted the easy "just instruct it" answer on structural grounds — LLM miscalibration); Anchor-dominance (the invariant-targeting anchor was stress-tested by the always-ask counter).
