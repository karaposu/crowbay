# Branch: Criterion Kinds + Quality

## Source Input

```text
[the user confirmed the State/Count/Quality criterion-kinds table + the epistemic-meta vs intrinsic-meta distinction are correct] these are correct, lets dive deep into this deeper and expand our understanding coverage and how it relates to what we built so far, if anything needs to be adjusted or not.

CONTEXT: Crowdjump proof-verdict / criterion-generation. A task's completion criterion is a MIX of KINDS: State (observable end-state — mechanical), Count (N — mechanical), Quality (judgment against a rubric — semantic, "comments relevant, not generic"). TWO reasons a criterion is "meta": EPISTEMIC-meta (concrete exists, LLM doesn't know it — recording shows it) vs INTRINSIC-meta (no fixed concrete answer — a rubric judged at verdict-time). Ask: expand the criterion-kinds coverage (more kinds?) + reconcile with the proof-verdict design (2026-06-20_02-05) + the criterion-generation-honesty design (2026-06-20_11-15); flag whether anything needs ADJUSTING or not.
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-20_11-50__criterion-kinds-and-quality/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** [I1]
- **Verdict:** HIGH-PROCEED
- **Flagged conditions:** none. Carried notes — (1) **SYNTHESIS** (re-test the 2 priors); (2) the load-bearing axis is the **criterion-KIND as a per-slot attribute** propagating into both priors; (3) the integration is bounded (REFINE/EXTEND, BREAK only if contradicted).

## Question

**Literal:** "these are correct, lets dive deep into this deeper and expand our understanding coverage and how it relates to what we built so far, if anything needs to be adjusted or not."

One synthesis item — **expand the criterion-kinds model + reconcile it with the prior designs.** Ask-type is open (MQ1): **expand the taxonomy** (more kinds beyond state/count/quality) / a **reconciliation** with the prior builds / a per-prior **ADJUSTMENT verdict** (what changes vs holds) / all three. Expand-scope: more KINDS (a richer typology) vs deeper into the quality/intrinsic-meta kind.

The action-endpoint (MQ3) spans: complete-the-typology / map-each-kind-to-verdict-difficulty+authority+automation-order / re-test-and-adjust-the-prior-commitments / ensure-whole-design-coherence — with **reconcile-and-adjust** emphasized.

## Goal

**Deliverable (Deconstruct):** a design-extension + reconciliation — `(the expanded criterion-kind typology + the kind→verdict/authority/automation mapping + a BREAK/REFINE/HOLD verdict per prior commitment)`, bounded to the criterion-kind dimension.

**Why this is wanted (WHY-axis, preserved open):** `[completeness/coverage (cover the WHOLE dynamic task space, not just signups/likes) vs coherence (the prior designs stay consistent as understanding grows) vs avoid-rework (catch a needed adjustment before building on a wrong prior) vs build-confidence (is the design ready, or does the kinds insight reveal a gap)]`.

**Context the answer needs (MQ2):**
- `verdict`: the two prior findings (proof-verdict-design, criterion-generation-honesty) — their commitments to re-test.
- `kinds`: the criterion-kind axis (mechanical↔semantic; state/count/quality + possibly match/correspondence, sequence/process, threshold, negative/constraint) + the epistemic-vs-intrinsic-meta axis.
- `stance`: the integration stance — BREAK vs REFINE vs ADD-TO the priors.

**Joint axis (MQA surface):** the **criterion-KIND (mechanical↔semantic) is a per-slot attribute that propagates into both priors** — verdict-difficulty/authority/automation-order (proof-verdict); the epistemic-vs-intrinsic-meta split + the honesty form (cite-or-abstain vs rubric) (criterion-generation). The reconciliation IS tracing this attribute through the priors.

**Negative spec (MQ4):** NOT a from-scratch redesign (the prior spines HOLD unless genuinely broken); the adjustment is bounded (REFINE/EXTEND, BREAK only if contradicted); NOT building; design-deepening.

## Considered Articulations

**Item I1 — expand + reconcile the criterion-kinds model:**
1. **Taxonomy-completion** — the full criterion-kind typology (state/count/quality + match/correspondence, sequence/process, threshold, negative/constraint…) along mechanical↔semantic; place every example.
2. **Kind→verdict mapping** — each kind → verdict difficulty + who judges + automation order (mechanical first, semantic last); refine swappable-authority into per-kind.
3. **Meta-split reconciliation** — formalize epistemic-meta vs intrinsic-meta; adjust the criterion-generation finding (cite-or-abstain for epistemic; a checkable rubric for intrinsic).
4. **Adjustment-verdict-led** — prior-by-prior BREAK/REFINE/HOLD per commitment, with the kinds insight as the test.
5. **Full integration** — the typology + the kind→verdict/authority/automation mapping + the meta-split + the per-prior adjustment verdicts + the extended per-slot object `{value, level, provenance, KIND}`.

## Scope Check

Question covers goal. IN-scope (Deconstruct bounds) = the criterion-kind dimension (the typology + the kind→verdict mapping + the meta-split + the per-prior adjustments). OUT-of-scope (MQ4) = a from-scratch redesign of the prior spines, building, re-deciding settled cores.

**Specific-vs-pattern:** the state/count/quality table + the signup/comment examples are *illustrations*; the scope is the **general criterion-kind pattern** across the whole dynamic task space (per "expand our understanding coverage").

## Synthesis Trigger

This inquiry consumes + re-tests TWO prior findings:
- `devdocs/inquiries/2026-06-20_02-05__proof-verdict-design/finding.md` — commits to: the verdict checks a recording against a frozen observable criterion (relocate-to-post-time); basis⟂authority (operator at launch, swappable to AI); flexibility = criterion-as-data + general judge + capability envelope; criterion form ladders statement→checklist.
- `devdocs/inquiries/2026-06-20_11-15__criterion-specificity-honesty/finding.md` — commits to: concretize load-bearing / abstract incidental; per-slot {value, level, provenance}; honesty = structural (cite-or-abstain + confirm + recording); meta = the observable invariant; the recording supplies the concreteness the LLM lacks.

CONCLUDE will require an `## Inherited Commitments Re-test` section rendering BREAK/REFINE/HOLD (with evidence) for each commitment the criterion-kind / intrinsic-meta insight touches. Sensemaking + Critique must actually do the re-testing.

## Relationships
- CONTINUES FROM / SYNTHESIZES: `devdocs/inquiries/2026-06-20_11-15__criterion-specificity-honesty/` + `devdocs/inquiries/2026-06-20_02-05__proof-verdict-design/`.
