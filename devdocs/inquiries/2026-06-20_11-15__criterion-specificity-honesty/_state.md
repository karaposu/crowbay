# State: Criterion-Generation — specificity + honesty

## Flow-type
articulated-surfacing-routed

## Pipeline
A → Su → S → D → I → C → R (always)

## Progress
- [x] Articulate-Simple
- [x] Surfacing
- [x] Sensemaking
- [x] Decomposition
- [x] Innovation
- [x] Critique
- [x] Routelister

## Iteration
1

## Status
COMPLETE

## Next Discipline
—

## Relationships
- CONTINUES FROM / RELATED: devdocs/inquiries/2026-06-20_02-05__proof-verdict-design/ (its load-bearing dependency — R1 criterion-generation + R11 validate-quality)
- RELATED: devdocs/inquiries/2026-06-12_10-43__crowdjump-task-meta-definition/ (the task normal form + verifiable-in-principle floor)

## History
- 2026-06-20_11-32: CONCLUDE. finding.md compiled; 6 upstream outputs archived; routelister.md + _route.md kept in root. Status COMPLETE. One-sentence answer: concrete isn't always possible (and over-concretizing variable UI is itself wrong) — so concretize the LOAD-BEARING (target + observable outcome), abstract the INCIDENTAL (UI path) to the observable invariant; the concreteness the LLM lacks comes from the Launcher (target) + the recording (UI at verdict-time); honesty is STRUCTURAL (cite-or-abstain + Launcher-confirm + recording), not self-assessed confidence — grounding makes hallucination auditable not impossible, and the LLM's parametric "I know this site" is the residual surface → lean on the Launcher.
- 2026-06-20_11-28: Critique complete. Verdict PROCEED. Clean SURVIVE: concretize the grounded load-bearing, abstract the incidental to the observable invariant, never fabricate; honesty = structural, not self-assessed confidence. SHARPEST correction: cite-or-abstain makes hallucination AUDITABLE + confirmable, NOT impossible — the grounding check is ITSELF an LLM judgment; the LLM's parametric "I know this site" is the RESIDUAL hallucination surface → Launcher-text grounding (citable) > known-referent (parametric); for obscure targets REQUIRE the Launcher to supply/confirm rather than trust the LLM. The Launcher-confirm + the recording are the real guarantees. C6b per-slot REFINE (right-size: prose-marked ⟨...⟩ at launch → structured object at graduation). C1/C2 caveat (meta shifts work to the verdict → keep meta incidental). C3 minimal-invariant REFINE (keep the load-bearing concrete + non-gameable — a real signup on the right target, not just "a signup"). 6 dims STRONG. Next: Routelister.
- 2026-06-20_11-26: Innovation complete. 7 mechanisms, 8 ACTIONABLE survivors converging on: a PER-SLOT calibrated criterion `{value, level, provenance}` (C6b — calibration is per-slot, not per-criterion; the clarifier's ⟨inferred⟩ placeholder is this half-built), grounded by CITE-OR-ABSTAIN (C7 RAG pattern) where the SCHEMA REJECTS a sourceless-concrete slot (C4 — hallucination un-representable, not LLM-choice → breaks the P2↔P3 circularity), with concreteness ASSEMBLED across 3 parties (C2/C1 — LLM=outcome-invariant, Launcher=target, recording=UI-at-verdict-time), defaulting to the MINIMAL observable invariant (C3/C8 — abstract-the-method is correct contract/TDD design, not a fallback). Dissolves the worry: the LLM never needs the obscure screen (recording grounds it; Launcher grounds target; LLM grounds only the invariant it knows). DEFERRED: C9 per-target accretion, C5 progressive concretization (bar-moving risk). Next: Critique.
- 2026-06-20_11-24: Decomposition complete. 5 clusters (A slots+classification / B grounding+abstain=honesty core / C propose-confirm=BUILT / D floor+level+freeze / E verdict interface), pieces P1–P5. Settled vs new: P3 propose-confirm loop + CJ-K4 floor are BUILT; NEW = P1 load-bearing/incidental classification + P2 grounding+abstain-to-meta + P4 specificity-level tag. Hidden coupling (the key one): P2↔P3 — the grounding check is ITSELF an LLM judgment with the same calibration risk it solves → P3 (Launcher confirm) is P2's structural backstop; grounding alone ≠ honesty, grounding+confirm = honesty. Self-eval 7/7, confidence HIGH. Next: Innovation.
- 2026-06-20_11-22: Sensemaking complete. SV1→SV6 large delta. SV6 model: criterion-generation produces the criterion at the specificity its HONEST knowledge supports — concrete where grounded, meta (the observable INVARIANT) where not, never fabricate. Key correction: the "LLM can't know the exact signup screen" worry DISSOLVES — the UI screen is INCIDENTAL; only the [target] (from the Launcher) + the [observable outcome invariant] (from the general pattern) are load-bearing. A1: concrete is NOT always possible AND not always desirable (over-concretizing variable UI is wrong). A2: meta ≠ vague — meta = abstract-path + concrete-observable-outcome, validatable above the CJ-K4 floor (is there an on-screen moment?). A3: honesty is STRUCTURAL (grounding + Launcher-confirm + abstain-to-meta), NOT the LLM's self-reported confidence (LLMs confidently wrong). A4: source priority Launcher > known-LLM > ask > meta. Mechanism = refine the existing propose-and-confirm loop (ground + level + meta fallback + floor). Structural 7/7. Next: Decomposition.
- 2026-06-20_11-19: Surfacing complete (dual). ~12 items (9 core). KEY DISCOVERY: the user's design is NOT greenfield — the clarifier is ALREADY a propose-and-confirm loop (CJ-I2 proposes "Target: ⟨inferred URL⟩?" + asks "paste the link"; CJ-I3 derives an action list + asks; CJ-I4 proposes "Done when: ⟨candidate end-states⟩" + asks "what's visible on screen when complete?"), already framed on-screen-observable, already floored by CJ-K4 (verifiable-in-principle GATE). 4 frontier flags: F1 (refine the PROPOSE half honestly + name the meta form + make specificity-level explicit), F2 (meta criterion = the observable INVARIANT; concretize load-bearing [target]/[end-state], abstract incidental UI), F3 (Launcher is the best source for obscure sites → lean on the propose-confirm loop; meta = honest floor not goal, looser→more verdict judgment), F4 (honesty can't rest on the LLM's self-reported confidence — needs structural support: propose-confirm + grounding). PROCEED. Next: Sensemaking.
- 2026-06-20_11-17: Created. Question: how criterion-generation should calibrate specificity to honest knowledge (concrete / meta / reject; never hallucinate). Articulation: HIGH-PROCEED (Itemize count = 1; flagged: none; carried note = the load-bearing axis is calibrating specificity to honestly-available knowledge; honesty/no-hallucinate is the governing constraint; meta must stay validatable; invariant-targeting is a strong reframe).
