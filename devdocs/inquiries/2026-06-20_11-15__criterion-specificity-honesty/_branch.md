# Branch: Criterion-Generation — specificity + honesty

## Source Input

```text
the clarifier criterion-generation , lets dive deep but i think it is not possible to generate concrete steps for all steps sometimes? or maybe it is?  and this is load beaering. LLM must have knowledge regarding what is expected, but when it is not clear the criteria should be defined in a bit meta way this helps LLM to validate it still.

for example , probably there are better examples, task requires sign up to not so popular webpage, our LLM cant know the exact signup screen , or the sign up url, but our LLM knows what sign up looks like in general, So if LLM doesnt know concretely our criteria shouldnt guess or hallicinate, it should be honest.

CONTEXT: Crowdjump. "clarifier criterion-generation" = the clarifier (task-consumer LLM) producing, per task, the FROZEN observable "definition of done" the proof-verdict checks the recording against. Load-bearing dependency from the proof-verdict design (2026-06-20_02-05). Insight: the LLM CAN'T always generate concrete instance-level steps (obscure site's signup URL/screen) but DOES know the general pattern; so when concrete knowledge is absent the criterion should be META (still validatable), and the generator must NOT guess/hallucinate — be HONEST about the specificity it can commit to.
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-20_11-15__criterion-specificity-honesty/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** [I1]
- **Verdict:** HIGH-PROCEED
- **Flagged conditions:** none. Carried note — the load-bearing axis is **calibrating the criterion's specificity to the honestly-available knowledge** (concrete / meta / reject); the **honesty / no-hallucinate rule is the governing constraint**; the meta form must stay **validatable** (above the verifiable-in-principle floor). The "invariant-targeting" reframe (concretize the load-bearing, abstract the incidental) is worth centering.

## Question

**Literal:** "i think it is not possible to generate concrete steps for all steps sometimes? or maybe it is? ... when it is not clear the criteria should be defined in a bit meta way ... if LLM doesn't know concretely our criteria shouldn't guess or hallucinate, it should be honest."

One work item — **how criterion-generation should calibrate specificity to honest knowledge.** Ask-type is open (MQ1): a **design mechanism** (concrete↔meta calibration) / a **feasibility verdict** (can concrete always be generated?) / the **meta-criterion FORM** (and how the verdict still validates it) / **all three** — plus whether the **honesty/no-hallucinate rule** is a constraint or its own deliverable.

The action-endpoint (MQ3) spans: maximize-concreteness-where-honestly-known / guarantee-no-hallucination / keep-meta-criteria-validatable / cover-the-full-dynamic-task-space — unified as **graceful, honest specificity-degradation.**

## Goal

**Deliverable (Deconstruct):** a design — `(prose + the concrete↔meta↔reject spectrum + the abstention/honesty rule + how the verdict validates each level)`, bounded to the criterion-GENERATION step.

**Why this is wanted (WHY-axis, preserved open):** `[trust/correctness (a hallucinated concrete criterion judges the Jumper against fabricated specifics) vs robustness/coverage (handle obscure tasks, not just popular) vs avoid-false-precision vs keep-the-verdict-honest-downstream (judge at the right level)]`.

**Context the answer needs (MQ2):**
- `verdict`: the **sources of concrete knowledge** — LLM-trained / Launcher's task text / *ask* the Launcher; meta is the fallback when all fail.
- `kinds`: the **specificity levels** (concrete / meta / too-vague→reject) + which task-kinds need which (popular vs obscure; outcome vs UI-path).
- `stance`: the **epistemic-honesty / calibration / abstention** stance; manual-launch (operator supplements) vs AI-generation.

**Joint axis (MQA surface):** match the criterion's specificity to the honestly-available knowledge — concrete when known, meta when not, ask when it matters, reject when unjudgeable. The **honesty / no-hallucinate rule is the governing constraint.**

**Negative spec (MQ4):** EXPLICIT — NO guessing/hallucinating concrete detail the LLM lacks (the honesty floor). Implied — NOT a meta criterion too vague to judge (the verifiable-in-principle floor); NOT replacing the verdict's check (this is generation, not judging); design-not-build.

## Considered Articulations

**Item I1 — calibrated-specificity criterion-generation:**
1. **Specificity-ladder** — generate at the most concrete level the knowledge honestly supports (concrete steps when known, meta pattern when not); tag the level so the verdict judges accordingly.
2. **Knowledge-source-routing** — concreteness from LLM → Launcher's text → *ask* the Launcher; meta only when all fail; reject when even meta isn't judgeable.
3. **Honesty/abstention-first** — lead with the no-hallucination rule: abstain from unsupported concreteness, degrade to meta; a confidently-wrong concrete criterion is the worst outcome.
4. **Invariant-targeting** — generate at the task's observable INVARIANT (the outcome that matters), concretizing only judging-load-bearing specifics (the target site), abstracting incidental ones (the exact UI path).
5. **Full mechanism** — the concrete↔meta↔reject spectrum + the knowledge-sources + the honesty/abstention rule + the level-tagging + per-level verdict validation.

## Scope Check

Question covers goal. IN-scope (Deconstruct bounds) = the criterion-GENERATION step across the concrete↔meta↔reject spectrum (the mechanism + the meta form + the honesty rule + per-level validation). OUT-of-scope (MQ4) = hallucinating concrete detail, too-vague-meta, the verdict's judging step itself, building-now.

**Specific-vs-pattern:** the signup-to-an-obscure-site is an *example*; the scope is the general pattern (calibrated specificity across the whole dynamic task space), per the user's "probably there are better examples."

## Relationships
- CONTINUES FROM / RELATED: `devdocs/inquiries/2026-06-20_02-05__proof-verdict-design/` (dives into its load-bearing dependency — routes R1 criterion-generation + R11 validate-criterion-quality).
- RELATED: `devdocs/inquiries/2026-06-12_10-43__crowdjump-task-meta-definition/` (the task normal form + the verifiable-in-principle floor the meta criterion must stay above).
