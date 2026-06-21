# Articulate-Simple — Criterion-Generation: specificity + honesty

## User Input

```
the clarifier criterion-generation , lets dive deep but i think it is not possible to generate concrete steps for all steps sometimes? or maybe it is?  and this is load beaering. LLM must have knowledge regarding what is expected, but when it is not clear the criteria should be defined in a bit meta way this helps LLM to validate it still.

for example , probably there are better examples, task requires sign up to not so popular webpage, our LLM cant know the exact signup screen , or the sign up url, but our LLM knows what sign up looks like in general, So if LLM doesnt know concretely our criteria shouldnt guess or hallicinate, it should be honest.

CONTEXT: Crowdjump. "clarifier criterion-generation" = the clarifier (task-consumer LLM) producing, per task, the FROZEN observable "definition of done" the proof-verdict checks the recording against. Load-bearing dependency from the proof-verdict design (2026-06-20_02-05). Insight: the LLM CAN'T always generate concrete instance-level steps (obscure site's signup URL/screen) but DOES know the general pattern; so when concrete knowledge is absent the criterion should be META (still validatable), and the generator must NOT guess/hallucinate — be HONEST about the specificity it can commit to.
```

---

## Stage 1 — Itemize

- **count:** 1
- **items:** `[I1: "how criterion-generation should calibrate the criterion's specificity to the honestly-available knowledge — concrete when known, meta when not, never hallucinated"]`

The three sub-parts — *(a) is concrete always possible? (b) meta-fallback (c) honesty/no-hallucinate* — are facets of one design question, not separate items. Deconstruct confirms one deliverable. Keep-together holds.

---

## Item I1 — calibrated-specificity criterion-generation

### Stage 2 — Meta-questions + MQA

**MQ1 (verdict-axis) — what is the user asking for?**
identified-ambiguities-list:
- `ask-type`: a **design mechanism** (how generation calibrates concrete↔meta) / a **feasibility verdict** ("can concrete steps always be generated?" — they ask both whether and how) / the **meta-criterion FORM** (what it looks like + how the verdict still validates it) / **all three**.
- `honesty-rule status`: the "no-guess/no-hallucinate, be honest" — is it a *constraint on the mechanism* or a *separate first-class deliverable*?

**MQ2 (context-need axis) — what context does the response need?**
identified-ambiguities-list:
- `verdict`: the **sources of concrete knowledge** — the LLM's trained knowledge / the Launcher's task text / *asking* the Launcher — meta is the fallback only when all sources fail.
- `kinds`: the **specificity levels** (concrete-instance / meta-pattern / too-vague→reject) and which task-kinds need which (popular vs obscure sites; outcome-tasks vs UI-path-tasks).
- `stance`: the **epistemic-honesty / calibration / abstention** stance (the generator must know-what-it-knows) + manual-launch (operator may supplement) vs AI-generation.

**MQ3 (intent-axis, WHAT) — what is the user trying to accomplish?**
identified-ambiguities-list: `[maximize-concreteness-where-honestly-known vs guarantee-no-hallucination vs keep-meta-criteria-VALIDATABLE vs cover-the-full-dynamic-task-space (obscure tasks, not just popular) — the unifying endpoint = graceful, honest specificity-degradation]`.

**MQ4 (boundary-axis) — what is the user explicitly excluding?**
identified-ambiguities-list: `[EXPLICIT exclusion: NO guessing/hallucinating concrete detail the LLM doesn't have (the honesty floor — stated firmly); implied: NOT a meta criterion so vague it can't be judged (the verifiable-in-principle CJ-K4 floor); NOT replacing the verdict's check (this is GENERATION, not judging); design-not-build]`.

**MQA:** **surface** — irreducible overlap. The load-bearing joint axis is **matching the criterion's specificity to the honestly-available knowledge** — concrete when known, meta when not, ask when it matters, reject when unjudgeable. It threads MQ1's `level`, MQ2's `knowledge-source`, and MQ3's graceful-degradation endpoint. The **honesty / no-hallucinate rule is the *governing constraint*** on this calibration (not a side concern). Named, not collapsed.

### Stage 3 — Deconstruct + MultiDepth

**Deconstruct:** tuple = `(deliverable: a design — the criterion-generation specificity-calibration mechanism, with the meta-criterion form + the honesty rule; kinds: prose design + the specificity spectrum + the abstention/honesty rule + how the verdict validates each level; bounds: the criterion-GENERATION step, across the concrete↔meta↔reject spectrum)`. *No late-split.*

**MultiDepth:**
- **literal-statement:** "i think it is not possible to generate concrete steps for all steps sometimes? or maybe it is? ... when it is not clear the criteria should be defined in a bit meta way ... if LLM doesnt know concretely our criteria shouldnt guess or hallucinate, it should be honest."
- **purpose-motivation-ambiguities (WHY-axis):** identified-ambiguities-list: `[trust/correctness (a hallucinated concrete criterion judges the Jumper against FABRICATED specifics — unfair + wrong) vs robustness/coverage (handle obscure tasks the LLM doesn't know, not just popular ones) vs avoid-false-precision (don't pretend to know what you don't) vs keep-the-verdict-honest-downstream (a calibrated criterion lets the verdict judge at the RIGHT level)]`.

### Stage 4 — Rephrase (considered articulations)

1. **Specificity-ladder** — generate at the most concrete level the available knowledge honestly supports (concrete instance-steps when known, meta task-pattern when not), and **tag the level** so the verdict judges accordingly.
2. **Knowledge-source-routing** — route concreteness from its sources (LLM knowledge → the Launcher's text → *ask* the Launcher); fall to meta only when all fail; reject when even meta isn't judgeable.
3. **Honesty/abstention-first** — lead with the no-hallucination rule: the generator **abstains** from concreteness it can't support, degrading to meta; a confidently-wrong concrete criterion is the worst outcome.
4. **Invariant-targeting** — generate at the level of the task's observable **INVARIANT** (the outcome that matters — "an account was created"), concretizing only judging-load-bearing specifics (the target site) and abstracting incidental ones (the exact UI path).
5. **Full mechanism** — the complete calibrated-specificity generation: the concrete↔meta↔reject spectrum + the knowledge-sources + the honesty/abstention rule + the level-tagging + how the verdict validates each level.

---

## Self-Check (LAYER 1, single light pass)

- Mode 1 (premature split): not fired (count=1).
- Mode 2 (late multi-item): not fired (three facets, one deliverable).
- Mode 4 (missing field): not fired.
- Mode 5/6 (MQ2 axes): not fired (verdict/kinds/stance present).
- Mode 7 (2-shape): not fired — all identified-ambiguities; MQ4 legitimately carries the explicit no-hallucinate exclusion.
- Mode 8 (nature conflation): not fired — MQ3 = WHAT (generation endpoints), MultiDepth = WHY (motivations).
- Mode 9 (variant drift): not fired — all five preserve deliverable=generation-design, span the specificity axis, honor the no-hallucinate + not-too-vague exclusions.

Friction: low.

## Verdict

**HIGH-PROCEED** — clean, one well-framed item. Carried note: the load-bearing axis is **calibrating the criterion's specificity to the honestly-available knowledge** (concrete / meta / reject); the **honesty/no-hallucinate rule is the governing constraint**; the meta form must stay **validatable** (above the verifiable-in-principle floor). The "invariant-targeting" variant (#4) is a strong reframe worth centering downstream — it sharpens "concrete vs meta" into "concretize the load-bearing, abstract the incidental."
