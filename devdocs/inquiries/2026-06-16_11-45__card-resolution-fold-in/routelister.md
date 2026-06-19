# Routelister — Card Resolution Fold-In (Route-Map)

## User Input

territory: `/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-16_11-45__card-resolution-fold-in/` (this inquiry's artifacts — `_branch.md` + the six discipline outputs). goal: "a specified-and-corrected per-resolution card behavior — the fold-in spec + the code (build_card resolution-aware via one `effective_slots` read-contract; `_to_read` rebuild-live; approve reads effective slots; one blocking predicate; consent snapshot re-persisted at approve) + minimal §5 canon amendment — bounded to the clarifier card/draft layer — serving conversion / consent-integrity / gate-correctness / single-source-of-truth / data-fidelity". Route-map → `routelister.md`; index → `_route.md` (fresh).

## Map Header

**Identities: 16 · High-priority: 5** · mode: root/project-space (breadth) · entry: fresh

## Implementation Status

> Annotated 2026-06-16_14-46 after building the fix. Legend: ✅ DONE (built + tested) · ◑ PARTIAL (core built; a named aspect pending) · ☐ OPEN (not started).
>
> **Rollup (updated 2026-06-16T22:09Z):** routes 1–10 and 12 are now ✅ DONE — the five HIGH routes (1–5), the client affordances (7), provenance (10), suggestion-mode (6), and the two canon-doc routes 8 (§5.4 reword) + 9 (§5.5 addendum), whose landing also closed the canon/doc halves of 6 and 12. The catalog now matches the code at **v1.4** (registry `CATALOG_VERSION` bumped in lockstep; pin test green). **Remaining: route 11 (story #2 update) + the four deferred frontiers/seeds (13–16).** 168 server tests green; ruff clean.
>
> **Adjacent fixes (emerged during the build, beyond the route-map):**
> - **Empty-answer guard** — `add_resolution` rejects an empty/whitespace typed answer (422); the read-contract drops empty overlays. An empty answer can no longer half-resolve (drop the question + unlock the CTA while the slot stays empty). Test: `test_empty_typed_answer_is_rejected_and_does_not_unlock`.
> - **Goal is non-binding** — `CJ-I1` (goal) is asked only when the goal is genuinely empty; an AI-inferred goal is shown but doesn't gate launch. Test: `test_ai_inferred_goal_is_shown_but_does_not_block_launch`.
> - **Vague-task safety** — a backend-fired `CJ-X3` (task too vague to parse) now renders the catch-all question and locks the CTA; such a task was previously silently launchable. Test: `test_unparseable_task_is_blocked_by_a_catch_all`.

## Route Index

| # | Direction | grain | kind | engagement | Priority | Status |
|---|---|---|---|---|---|---|
| 1 | the `effective_slots` read-contract (the evil-twin kill) | project-space | teleological | DEVELOP | HIGH | ✅ DONE |
| 2 | the one blocking predicate (`unresolved_blocking`) | project-space | teleological | CONSOLIDATE | HIGH | ✅ DONE |
| 3 | the resolution-aware renderer + fold + schema mark | project-space | teleological | DEVELOP | HIGH | ✅ DONE |
| 4 | the consent/approve+rebuild path | project-space | teleological | DEVELOP | HIGH | ✅ DONE |
| 5 | the post-tap + evil-twin regression tests | project-space | epistemic | TEST | HIGH | ✅ DONE |
| 6 | suggestion-mode framing (accept/replace/reject/change+revert) | project-space | teleological | DEVELOP | MED | ✅ DONE |
| 7 | the client edit affordances (bot + fe) | project-space | teleological | DEVELOP | MED | ✅ DONE |
| 8 | the §5.4 canon clarification (consent = reproducible card) | project-space | epistemic | REFINE | MED | ✅ DONE |
| 9 | the §5 post-resolution-card addendum | project-space | teleological | DEVELOP | MED | ✅ DONE |
| 10 | per-slot provenance (`source: llm\|launcher`) | project-space | teleological | DEVELOP | MED | ✅ DONE |
| 11 | story #2 fold-in update | project-space | teleological | DEVELOP | MED | ☐ OPEN |
| 12 | revise × resolutions (reset, documented) | project-space | epistemic | DIAGNOSE | LOW-MED | ✅ DONE |
| 13 | transform "choice-made" acknowledgment | project-space | teleological | INVESTIGATE-FRONTIER | LOW-MED | ☐ OPEN (deferred) |
| 14 | resolutions-as-eval-signal (proposed-vs-typed = a miss) | project-space | teleological | PURSUE-SEED | LOW | ☐ OPEN (deferred) |
| 15 | the form-card redesign (all slots are fields) | project-space | teleological | INVESTIGATE-FRONTIER | LOW | ☐ OPEN (deferred) |
| 16 | full per-slot lifecycle FSM | project-space | teleological | PURSUE-SEED | LOW | ☐ OPEN (deferred) |

## Route Records

**1. The `effective_slots` read-contract** — Goal: data-fidelity + single-source · project-space · teleological · DEVELOP
Movement: build `effective_slots(run) -> NormalizedSlots` carrying per-slot `source`; make it the ONLY slot-read path; route card + approve + predicate through it.
WHY: critique's #1 survivor — the structural guarantee (one read-path) is what makes the evil twin (card shows X, task binds Y) impossible; the goal's data-fidelity hinge.
Priority: HIGH · Confidence: HIGH · Guidance: compact — REFINED form: a read-contract, NOT a storage rewrite (physical run.slots + resolution records stay; the *view* unifies) (bc: critique flipped "rewrite storage" → "one read function").
**Status:** ✅ DONE — `effective_slots(run)` in `services/clarifier.py`; the card renderer, `unresolved_blocking`, and `approve` all read through it; `build_card` *requires* the view (no raw-slot fallback). Tests: `test_effective_slots_is_the_single_read_path`, `test_build_card_requires_the_slot_view`.

**2. The one blocking predicate** — project-space · teleological · CONSOLIDATE
Movement: extract `unresolved_blocking(run)`; `blocking_remaining(draft)` delegates; `build_card.cta_locked` derives from it.
WHY: the current bug IS the disagreement between two predicates; consolidating to one is the gate-correctness fix.
Priority: HIGH · Confidence: HIGH · Guidance: none.
**Status:** ✅ DONE — `unresolved_blocking(run)`; `blocking_remaining` delegates; `cta_locked` derives from the same live card's items (consistent by construction). Test: `test_cta_lock_tracks_the_blocking_predicate_across_taps`.

**3. The resolution-aware renderer + fold + schema mark** — project-space · teleological · DEVELOP
Movement: `build_card` folds an answered slot-question into the restatement (✓ + value), drops it from the question zone, gates on predicate (route 2); add the resolved-mark (kind + value + source) to the schema; clarify-archetype only.
WHY: the visible half of the fix (conversion); where fold-in lives.
Priority: HIGH · Confidence: HIGH · Guidance: compact — reuse the existing `unchanged`/`addition` diff path; a folded slot is near-zero new render (bc: surfacing tr-23 / V-C2).
**Status:** ✅ DONE — fold + question-drop + predicate-gate + clarify-only; `CardDiff` carries `resolved`/`source`/`value`/`resolution_kind`/`chips`. Tests: `test_one_tap_folds_in_and_drops_the_question`, `test_resolved_mark_carries_kind_value_and_source`.

**4. The consent/approve+rebuild path** — project-space · teleological · DEVELOP
Movement: `_to_read` rebuilds the card from run+resolutions on every read; `approve` reads effective slots (route 1) onto the task; re-persist `card_payload` at approve as the snapshot.
WHY: the lifecycle half — serves the live card, binds the right slots (kills the evil twin at the task), fixes consent-snapshot timing.
Priority: HIGH · Confidence: HIGH · Guidance: compact — the evil-twin guard: approve MUST stop reading raw `normalized_slots` (bc: decomposition's load-bearing interface assumption).
**Status:** ✅ DONE — `_to_read` rebuilds via `build_live_card`; `approve` copies `effective_slots(run).normalized()` and re-persists the folded card. Tests: `test_approve_binds_the_launchers_answer_not_the_ai_original`, `test_approval_persists_the_folded_card_as_the_consent_snapshot`.

**5. The post-tap + evil-twin regression tests** — project-space · epistemic · TEST
Movement: assert the rendered card AFTER a resolution (✓, question gone, CTA state, idempotent re-tap), approve binds the resolved value, and `cta_locked ≡ blocking_remaining`.
WHY: the missing post-tap test is precisely how the bug hid; these are the guards.
Priority: HIGH · Confidence: HIGH · Guidance: compact — test the card after the tap, not just approve (bc: the original test gap).
**Status:** ✅ DONE — `src/tests/test_clarifier_fold_in.py` (post-tap card, evil-twin, idempotent re-tap, revert, gate invariant, consent snapshot) — 14 tests.

**6. Suggestion-mode framing** — project-space · teleological · DEVELOP
Movement: adopt accept (chip) / replace (typed) / reject (stet) / change+revert as the card's interaction vocabulary; resolves the kind-dispatch into one coherent model.
WHY: makes stet's fold obvious, unifies the resolution kinds, and is the user-facing mental model.
Priority: MED · Confidence: MED · Guidance: none.
**Status:** ✅ DONE — the *vocabulary* is wired (the four resolution kinds + `revert` + the change/revert chips; `resolution_kind` on the mark) AND now framed in canon §5.5 ("the consumer's fills are suggestions: a chip accepts, typing replaces, keep-original rejects"). An explicit UI "suggestion" label was judged unnecessary — the interaction *is* the model.

**7. The client edit affordances (bot + fe)** — project-space · teleological · DEVELOP
Movement: render the ✓ folded lines + a server-emitted "✏️ change / ↺ revert" affordance in `bot/flows/card.py` and `fe/app.js`; both render from the server CardPayload only.
WHY: fold-in's mandatory editability tax (critique binding); server-emit keeps the two clients identical.
Priority: MED · Confidence: MED · Guidance: compact — the affordance re-opens the question via the existing resolution-overwrite path (bc: clients already have the answer-capture handlers).
**Status:** ✅ DONE — both clients render ✓ folds + the server-emitted change/revert buttons (diff chips registered into the same flat chip list as item chips); `_CHIP_RESOLUTION` gained `revert` in both; server fold-chip labels name the slot. Gated test `test_render_card_folds_resolved_answer_with_edit_buttons` (CI/aiogram); verified here via an aiogram stub. `change` re-opens the typed-answer path; `revert` clears the resolution.

**8. The §5.4 canon clarification** — project-space · epistemic · REFINE
Movement: reword §5.4 — "card as shown" = the card *reproducible from run+resolutions*; authoritative consent = run+log, the approve-time card is the persisted snapshot.
WHY: critique quoted §5.4 verbatim; the consent-model survivor needs the canon wording to not contradict.
Priority: MED · Confidence: HIGH · Guidance: none.
**Status:** ✅ DONE (2026-06-16) — `devdocs/task_consumer_catalog.md` §5.4 reworded: "the card as shown" = the card *reproducible from* run + resolutions (authoritative consent = run + log; the approve-time card is the persisted snapshot); the revise = fresh-run-resets-resolutions behavior corrected too. Catalog v1.3→v1.4 + registry `CATALOG_VERSION` bumped in lockstep; pin test green. routelog row in `_route_engagements.md`.

**9. The §5 post-resolution-card addendum** — project-space · teleological · DEVELOP
Movement: add to catalog §5 the post-resolution behavior (fold-in: answered slot-questions become part of the draft, ✓ + editable, drop from the question zone, CTA at zero unresolved; resolution-kind-aware; clarify-only).
WHY: §5 is currently silent on the post-resolution card (the canon gap the inquiry confirmed).
Priority: MED · Confidence: HIGH · Guidance: compact — bump the catalog version note; the registry/canon-pin test is unaffected (no detection change) (bc: scope discipline).
**Status:** ✅ DONE (2026-06-16) — NEW catalog §5.5 (the post-resolution card): fold-in, one blocking predicate, the change/revert editability, per-slot `source` + resolution-kind, effective-slots as binding content, clarify-only (+ goal non-binding, CJ-X3 catch-all). No detection change (§3/§4 unchanged); 168 tests green. routelog row in `_route_engagements.md`.

**10. Per-slot provenance** — project-space · teleological · DEVELOP
Movement: carry `source: llm | launcher` per slot through `effective_slots` → the card mark → the persisted snapshot.
WHY: required by D1 auditability + V-A1 revert (revert = drop the launcher-source); the field that distinguishes proposed from accepted.
Priority: MED · Confidence: HIGH · Guidance: compact — composes INTO route 1 (the read-contract carries it), not a separate store (bc: the controlled-slot assembly).
**Status:** ✅ DONE — `SlotView.source` (`llm|launcher`) carried by `effective_slots` → the card mark (`CardDiff.source`) → the approve snapshot; revert drops the launcher-source. Composed into route 1, as planned.

**11. Story #2 fold-in update** — project-space · teleological · DEVELOP
Movement: update `user_stories/launcher/2.md` to show the fold-in (✓ slots, shrinking questions, change/revert, CTA appearing).
WHY: the story currently shows the pre-fix card; align the narrative with the built behavior.
Priority: MED · Confidence: HIGH · Guidance: none.
**Status:** ☐ OPEN — `user_stories/launcher/2.md` not yet updated.

**12. Revise × resolutions** — project-space · epistemic · DIAGNOSE
Movement: confirm + document that `revise` resets resolutions (new run = clean); name the revisit trigger (Launchers complaining about lost partial answers).
WHY: a named nuance; the behavior is correct-by-default but undocumented.
Priority: LOW-MED · Confidence: MED · Guidance: none.
**Status:** ✅ DONE — behavior confirmed (revise → fresh run, resolutions reset; cached only on unchanged text) and covered by `test_revise_clears_questions_and_unlocks`; the doc note is now written in catalog §5.4 (which also corrected the prior, wrong "previously resolved items stay resolved" claim).

**13. Transform "choice-made" acknowledgment** — project-space · teleological · INVESTIGATE-FRONTIER
Movement: define how a transform card reflects the chosen option (e.g. "→ launching task ①") after a Just-N / keep-as-one tap.
WHY: fold-in is clarify-only; transform's choice resolution has no acknowledgment form yet (a carried-open nuance).
Priority: LOW-MED · Confidence: MED · Guidance: none.
**Status:** ☐ OPEN (deferred) — untouched; the build skips a resolved `CJ-I7` from the question zone but renders no choice-ack yet.

**14. Resolutions-as-eval-signal** — project-space · teleological · PURSUE-SEED
Movement: harvest "LLM proposed ⟨X⟩ / Launcher typed ⟨Y⟩" as labeled misses for the case-file/eval corpus.
WHY: the data already persists (resolution_value + source); a fertile route into route-9/16 of the detections inquiry.
Priority: LOW · Confidence: MED · Guidance: compact — gate: the eval-harness work exists (bc: deferred, data-ready).
**Status:** ☐ OPEN (deferred) — untouched; the data now persists (resolution_value + `source`), so the seed is data-ready for the eval-harness work.

**15. The form-card redesign** — project-space · teleological · INVESTIGATE-FRONTIER
Movement: the post-fold evolution — every normal-form slot is an editable field from the start; no question-zone/restatement split.
WHY: the system-level inversion (killed for MVP as bigger than the gap); fold-in is the incremental step toward it.
Priority: LOW · Confidence: LOW · Guidance: compact — its own §5.2 redesign inquiry; don't fold into this build (bc: scope).
**Status:** ☐ OPEN (deferred) — its own §5.2 inquiry; out of this build's scope.

**16. Full per-slot lifecycle FSM** — project-space · teleological · PURSUE-SEED
Movement: a per-slot state machine (proposed → answered → edited → reverted) replacing scattered marks.
WHY: V-A3; the clean generalization, gated to the form-card era (the MVP uses the minimal `{value, source}`).
Priority: LOW · Confidence: LOW · Guidance: none.
**Status:** ☐ OPEN (deferred) — the MVP uses the minimal `{value, source}` model; the FSM is gated to the form-card era (route 15).

## Excluded

- **The detection engine / the 20 detections** — MQ4 exclusion; resolutions consume detection results, they don't change them.
- **The LLM backend / prompts** — deterministic card/state work; no model behavior touched.
- **Payments / escrow / verification** — downstream of approval; untouched.
- **Mark-in-place as a separate route** — it is the *documented fallback* of route 3, not an onward direction; engaging it as a route would re-open a settled fork.
- **Silent-removal** — killed (no acknowledgment); not a viable direction.
- **"Conclude the inquiry" / "implement now"** — control-flow / disposition, not concept-directions (NOT-list).

## Telemetry

- mode: root/project-space · entry: fresh
- identities: 16 · teleological 12 / epistemic 4 · high-priority 5
- individuations: 19 considered → 16 (3 lean-to-split kept: read-contract vs blocking-predicate; renderer vs client-affordance; §5.4-refine vs §5-addendum) · uncertain: 1 (provenance could fold into the read-contract — kept as its own identity per cross-cutting reach, route 10) · stale: 0 (fresh)
- convergence: 2 sweep cycles; second yielded no new identities · frontier flags: none (territory compact, 7 artifacts)
- failure modes checked: LAYER 1 (Over-merge, Under-coverage, Wrong-grain, Goal-loss, Type-misassignment, Index-drift) + LAYER 2 (Selection-creep, Process-coupling, Description-collapse, Manifestation-dump) — none fired; the settled fork (mark-in-place) + control-flow routed to Excluded
- **Self-assessment: PROCEED**
