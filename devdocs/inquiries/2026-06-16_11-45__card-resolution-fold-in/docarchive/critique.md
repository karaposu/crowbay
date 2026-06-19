# Critique — Card Resolution Fold-In

## User Input

/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-16_11-45__card-resolution-fold-in/_branch.md — candidates from `innovation.md` (the controlled-slot spine + suggestion-mode + consent model + the V-* survivors) against `sensemaking.md` SV6 and the branch Goal.

**Stakes:** MEDIUM-HIGH on correctness (consent record §5.4 + data-fidelity touch what the launched task binds), LOW on reversibility (one component, mock-testable). Burden: defense carries the correctness dimensions; UX dimensions are innocent-until-proven.

## Phase 0 — Dimensions (extracted; purpose-fitness weighted)

| # | Dimension | Weight | Extracted from | Success criterion |
|---|---|---|---|---|
| D1 | Data-fidelity (the evil twin) | CRITICAL .20 | SV6 KI1/C2, the bug's twin | the Launcher's answers reach the launched task; NO path where card shows X but task binds Y — **external anchor: `approve`'s slot-copy in `clarifier_drafts.py`** |
| D2 | Single-source integrity | CRITICAL .175 | SV6 spine #2/#3 | exactly ONE slot store and ONE blocking predicate; card, approve, gate read the same — **anchors: `build_card.cta_locked`, `blocking_remaining`** |
| D3 | Consent-record correctness (§5.4) | HIGH .15 | A4, V-I2 | what's persisted/auditable = what the Launcher approved — **external anchor: catalog §5.4; `run.card_payload` persist site** |
| D4 | Conversion / acknowledgment UX | HIGH .125 | the WHY (conversion), mis-tap | a tap visibly registers; progress is legible; mis-tap is correctable |
| D5 | Canon fidelity (project risk axis) | MED .10 | §5.2 diff/chip kinds, stet rule | no candidate contradicts §5; additions are §5-consistent — **anchor: `task_consumer_catalog.md` §5** |
| D6 | Implementation parsimony | MED .10 | SV6 "~half a day", V-C2 | reuses existing slot path / blocking fn; no speculative machinery |
| D7 | Forward-compat (real-LLM, more clients) | MED .075 | V-E1/E2 | the resolved value + mark survive structured proposals + new clients |
| D8 | Scope discipline | MED .075 | MQ4 | no detection-engine / LLM / downstream touch; revise not redesigned |

**Frame-premise test** (candidate space rests on the SV6 spine — inherited commitments):
- *Premise 1: the merge/one-store model is the right structural core.* What-if-wrong: if there are genuinely two stores that can't unify, the evil-twin is unkillable. Independent prosecution: Innovation's V-I1 already RE-TESTED this and found the model *improves* (one slot map) — the premise survives strengthened, not merely inherited. NAMED.
- *Premise 2: fold-in (vs mark-in-place) is the right skin.* Challenged in-pipeline (Sensemaking A1, conditioned on editability). Re-prosecuted below.
- *Premise 3: server-rebuild is the consistency model.* What-if-wrong: if a client must optimistically update for latency, server-only breaks. Mitigation independent of candidates: both clients already re-fetch+redraw (surfacing tr-16/17) — the premise is grounded in existing code, not assumed.
All three premises named; none invisible.

## Phase 1 — Landscape

- **Viable:** the controlled-slot model + suggestion-mode framing + the consent-log clarification + the cheap UX affordances (revert, progress) — all raise D1-D4 at low D6 cost.
- **Dead:** any card-only fix (D1 evil twin); two blocking predicates (D2); stale run-time card as consent (D3); silent removal (D4); uniform-across-archetypes fold (D5 — transform/decline have no slot questions).
- **Boundary:** V-I2 (drop the card blob entirely) — value vs the convenience of a human-readable snapshot; V-L3 (edit non-empty slots) — power vs scope creep; the full per-slot FSM (V-A3) — clean vs over-built for MVP.
- **Unexplored (deliberate):** the form-card redesign, the eval-harvest of resolutions, the detection engine — all MQ4/frontier by design.

## Phase 2/3 — Adversarial Evaluation + Verdicts

**CONTROLLED-SLOT MODEL (V-I1 + V-D1 + V-CM2 + V-E1) — the spine's new core**
- Prosecution (strongest, multi-axis): (a) *over-modeling* — MVP only needs the card to show ✓ and unlock; `{value, source, kind}` per slot is a state machine the gap doesn't demand. (b) *external-anchor*: today `run.normalized_slots` is the LLM's, and resolutions live on detection records — those ARE two stores; "one slot map" means either rewriting how the run stores slots (risk) or it's just `effective_slots` with a nicer name (then the "supersedes the merge" claim is overstated).
- Defense: the `source` field is not gratuitous — it is *required* by D1's auditability (who chose this value, §5.4 provenance) and by V-A1's revert (revert = drop the launcher-source, fall back to llm-source); without source, you can't tell a resolved slot from a proposed one at the task layer. On the two-stores point: the win is the *read contract* — a single `effective_slots(run)` function that is THE only way anything reads slots (card, approve, predicate), so no consumer CAN read a raw store. Whether it's one physical store or a computed view, the **structural guarantee** (one read-path) is what kills the evil twin.
- Collision: the prosecution lands a real REFINEMENT — the candidate is **not "rewrite slot storage"; it is "one read function `effective_slots(run)` returning slots carrying per-slot `source`, and approve+card+predicate read ONLY through it."** The physical store stays as-is (run.slots + resolution records); the *view* is unified. **SURVIVE — REFINED to a read-contract, not a storage rewrite.** D1/D2/D7 ✓. This is the #1 survivor: the evil twin dies because there is exactly one slot-read path.

**FOLD-IN-WITH-EDITABILITY (the skin) vs MARK-IN-PLACE**
- Prosecution (user-perspective, strongest): fold-in moves the answered question OUT of the question zone, so the chips that let you change it vanish — you must build and the user must discover a separate "✏️ change" affordance; mark-in-place keeps the chips in place, correction is free and obvious. For a 1–3 question card, does the list even need to shrink?
- Defense: at the question cap (≤3) the shrink is modest, but the *acknowledgment* (the answer becomes part of the visible draft, not a still-pending-looking question) is the load-bearing UX win — a question that stays in the "questions" zone, even ✓-marked, still reads as "unfinished." The editability cost is one server-emitted action chip on the folded line (V-A1: change + revert), which the suggestion-mode framing makes intuitive (✓ = accepted, tap to change/revert).
- Collision: the prosecution forces the **mandatory editability requirement** (already in SV6) AND a real concession — **for the SINGLE-question case, fold-in and mark-in-place converge** (one question, answered, becomes the draft; nothing to "shrink"). The distinction matters at 2–3 questions. **SURVIVE with the binding requirement: fold-in REQUIRES the change+revert affordance; mark-in-place is the documented fallback if a client can't render the affordance well.** D4 ✓. (Anti-clean-resolution: the counter was given a genuine win — editability is non-optional, and single-question parity is acknowledged.)

**SUGGESTION-MODE FRAMING (V-D2 + V-A1 + V-L3)**
- Prosecution: it's "just a mental model" — does framing change code? And V-L3 (edit non-empty slots) widens scope past "answer blocking questions."
- Defense: framing resolves the **kind-dispatch** (A5) into one coherent vocabulary the canon + clients share — accept (chip) / replace (typed) / reject (stet) / change+revert — which is real spec content, not decoration; it makes stet's fold ("keep my original" = reject the suggestion) obvious. V-L3 is bounded: editing a non-empty slot uses the SAME overwrite path and simply *doesn't gate* (it's not a blocking question) — no new mechanism, just "every slot line is editable."
- Collision: **SURVIVE** with V-L3 bounded to "edit affordance on all slot lines; non-empty edits are overwrites that don't gate." Resolves D5 (canon framing for stet/kinds). The `source` field is what makes accept/replace/reject distinguishable — composes with the controlled-slot survivor.

**CONSENT MODEL (V-I2-refined: log authoritative + approve-card snapshot)**
- Prosecution (D3, external-anchor): catalog §5.4 says the consent record IS "the card as shown" — making the *log* authoritative and the card a mere snapshot arguably contradicts canon; and a derivable card blob is redundant storage.
- Defense (quote the anchor): §5.4's intent is *"what the Launcher approved is reproducible and auditable."* The resolution log + run already satisfy that (the card is a pure projection of them — V-CM1). Persisting the approve-time card is the human-readable form of the same truth, carrying per-slot provenance (source). This doesn't contradict §5.4; it *implements* it more robustly (the card can't drift from the log because it's computed from it).
- Collision: **SURVIVE — REFINE the canon wording**: §5.4's "card as shown" = the card *reproducible from run+resolutions*, persisted at approve as the snapshot. The authoritative record is run+log; the snapshot is the rendering. **A minimal §5.4 clarification is required** (a Next Action). D3 ✓.

**ONE BLOCKING PREDICATE (P2)** — prosecution: "two functions mostly agree, leave them." Defense: SV6 proved they *actively disagree* under resolutions (the current bug IS the disagreement). **SURVIVE** (D2 critical) — `unresolved_blocking(run)` extracted, both callers share it.

**REBUILD-LIVE `_to_read` (P4)** — the stale-card fix; server-only, both clients correct for free. **SURVIVE** (D2/D4).

**SMALL SURVIVORS:** V-A1 revert (D4, cheap given source) · V-A2 progress "2 of 3" (D4, one line) · V-L2 structured resolved-flag not a glyph (D4 accessibility) · V-E1 typed-per-slot value (D7) · V-C2 reuse the diff path (D6). **SURVIVE** each.

**DEFERRED (gates named):** V-C3 resolutions-as-eval-signal (gate: case-file/eval-harness work; the data already persists) · V-A3 full per-slot FSM (gate: the form-card redesign) · form-card / all-fields card (gate: a dedicated §5.2 redesign inquiry — bigger than this gap). 

**REVISE-RESETS-RESOLUTIONS (A7)** — prosecution: a one-field edit loses other answers. Defense: revise = new run = new questions; carry-forward mapping is fuzzy and edit-text is a deliberate act. **SURVIVE (MED)** — documented, revisit if Launchers complain.

**Specification-gap probe:** the edit affordance's runtime — does "✏️ change" re-open the question (server emits the original question item again) or open a free-text prompt? Specified: it re-opens via the resolution-overwrite path (the client already has `cb_card_answer`/`clarify_answer`). No presupposed-but-unspecified mechanism remains.

## Phase 3.5 — Assembly Check

The three emergents compose into one coherent design with no new machinery beyond the survivors: **(1)** every normal-form slot is read through `effective_slots(run)` and carries `source` (llm|launcher) → **(2)** the card renders each slot as proposed (llm) / accepted ✓ (launcher) with a change+revert affordance, folding answered blocking-questions out of the question zone, gating on the single `unresolved_blocking` predicate → **(3)** approve reads `effective_slots` (answers reach the task), and persists the rendered card at approve as the provenance-carrying consent snapshot over the authoritative run+log. The assembly is *simpler* than decomposition's "merge two stores" framing and structurally forecloses the evil twin. Ranked #1 as a unit.

## Phase 4 — Coverage + Convergence

- **Accumulator:** ~16 evaluations; verdicts: controlled-slot REFINED-SURVIVE (read-contract, not storage rewrite); fold-in SURVIVE (editability binding + single-question parity concession); suggestion-mode SURVIVE (V-L3 bounded); consent-model SURVIVE (REFINE §5.4 wording); one-predicate / rebuild-live / 5 small ones SURVIVE; 3 DEFER (gates named); revise-reset SURVIVE-MED. 0 new kills beyond Sensemaking's (silent-removal, card-only, two-predicate, stale-consent). **Mechanism-independence: validated** (external anchors quoted/cited: `approve` slot-copy, `add_resolution` overwrite, `proposed_value` typed, `blocking_remaining` resolution-aware, catalog §5.4, `_strip_placeholders` slot path).
- **Coverage:** 8/8 dimensions discriminated (D1 killed card-only; D2 the predicate + read-contract; D3 the consent refine; D4 the editability binding; D5 stet/kind framing; D6 reuse; D7 typed value; D8 held). Unexplored = MQ4/frontier deliberate.
- **Convergence:** landscape STABLE; clean SURVIVE exists (the assembly).
- **Signal: TERMINATE.** Ranked: 1) the controlled-slot assembly (read-contract + fold + suggestion-mode + consent-log) · 2) one `effective_slots` read-path (the evil-twin kill) · 3) one blocking predicate · 4) rebuild-live `_to_read` + approve-reads-effective + re-persist snapshot · 5) suggestion-mode kind dispatch · 6) fold-in with change+revert · 7) typed value / progress / accessibility / reuse-diff-path. Deferred: eval-signal, full FSM, form-card.

## Convergence Telemetry

- Dimension coverage: 8/8; project-specific risk axes present (D1 data-fidelity, D5 canon, D8 scope)
- Adversarial strength: STRONG — the controlled-slot prosecution flipped "storage rewrite" → "read-contract" (a real refinement); the fold-in prosecution forced the editability binding AND a single-question-parity concession; the consent prosecution quoted §5.4 verbatim and forced a canon-wording refine
- Landscape stability: STABLE
- Clean SURVIVE exists: YES (the assembly; its caveats are bindings, not doubts)
- Failure modes: none — External-Grounding checked (code anchors + §5.4 quoted); no Inherited-Frame Preservation (the SV6 spine's "merge" framing was itself superseded, not protected); Clean-Resolution avoided (fold-in's counter won editability + single-question parity)
- **Overall: PROCEED**
