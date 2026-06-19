## User Input

When a Launcher taps a chip to answer ONE blocking question on the clarifier card (e.g. tapping [a filled heart] for "what's visible when done?"), while OTHER questions remain unanswered — how should the card behave? The recommendation on the table: the answered question FOLDS INTO the restatement as a now-filled slot (✓ marked, still editable), drops out of the question list, the other questions stay open, and the launch CTA unlocks only when ALL questions are answered. The user wants to dive deep into this and figure out the small nuances as well. Also: the current code has a gap — build_card never reads the detection record's `resolution` field, and routers/clarifier.py `_to_read` serves the stale persisted card_payload rather than rebuilding from run+resolutions, so a tapped chip currently looks like nothing happened (no ✓, no CTA unlock). Nuances to surface include: how an already-answered slot is edited/changed/un-done; what happens to a select chip's mark vs a typed answer vs a stet/override; whether the persisted consent record (card-as-shown, catalog §5.4) is the run-time card or the final folded card; how revise interacts with prior resolutions; how the two clients (bot + fe) stay consistent; mis-tap correction; idempotent re-taps; the transform/decline archetypes (do they even have foldable questions?); and whether folding changes the normalized slots that get copied to the task at approval.

context: this is the Crowdjump clarifier (devdocs/task_consumer_catalog.md §5 marked-up-draft card; §2.6 resolution field; §5.4 consent record). The card renderer is src/services/clarifier_card.py; the draft lifecycle is src/services/clarifier_drafts.py + src/routers/clarifier.py; clients are src/bot/flows/card.py + launch.py and fe/app.js.

---

# Structural Articulation — Card Resolution Fold-In

## Substrate

WARM. Full session knowledge of the implemented clarifier: `clarifier_card.py` (the deterministic `build_card(RunResult) -> CardPayload`), `clarifier_drafts.py` (`add_resolution`, `approve`, `blocking_remaining`), `routers/clarifier.py` (`_to_read` serving persisted `card_payload`), the two clients, and the canon (catalog §5 card spec, §2.6 detection-log `resolution` field, §5.4 consent record). The statement carries its own diagnosis (the code gap) and a proposed resolution (fold-in) plus an explicit nuance list.

## Stage 1 — Itemize

**count = 1.**

- **item-1:** "Define the correct card behavior when a Launcher resolves one blocking question while others remain — and reconcile it with the current code gap and the enumerated nuances."

Keep-together holds. The diagnosis ("the code has a gap"), the proposal ("fold-in"), and the nuance list are not separate work items — they are facets of one design question (*what is the correct per-resolution card behavior, fully specified*). The nuances are sub-questions of the same item, not independent items; splitting them would fragment a single coherent design decision. (Asymmetric-failure: keep-together; the nuances re-emerge as ambiguity axes below, not as lost items.)

## Stage 2 — Meta-questions + MQA (item-1)

### MQ1 — verdict-axis: *what kind of ask is this?*

**identified-ambiguities-list:**
- `fix-a-bug` — the card doesn't reflect resolutions; make it (a defect-repair ask).
- `specify-an-interaction` — define the full per-resolution UX contract (a design-specification ask), of which the code change is the implementation.
- `extend-canon` — the catalog §5 card spec is silent on the *post-resolution* card; this may require adding canon (a §5 amendment), not just code.
- `audit-a-consent-invariant` — because §5.4 makes the card the consent record, "what is shown after a resolution" is partly a correctness/consent question, not only UX.

These coexist: the ask is plausibly *specify the interaction (incl. canon) THEN repair the code to match*, with a consent-correctness thread running through.

### MQ2 — context-need axis: *what context must a good answer carry that isn't in the statement?*

**identified-ambiguities-list:**
- **verdict sub-axis** (what must be consulted): catalog §5.2 (card zones / diff marks replacement|addition|unchanged, chip kinds confirm|select|keep_original|override|action|escape), §2.6 (the `resolution` enum: accepted-chip | typed-answer | stet | override | abandoned | n-a), §5.4 (consent record = "card as shown"); the live code shapes (`CardPayload`, `DetectionRecord.resolution`/`resolution_value`, `blocking_remaining`, `_to_read`, `build_card`, `approve`'s slot-copy); the prior detections-inquiry finding (the marked-up-draft archetypes, the stet scope rule, proposal-vs-question distinction).
- **kinds sub-axis** (what dimensions vary): per-resolution-kind behavior (select vs typed vs stet vs override differ); per-archetype behavior (does fold-in even apply to transform/decline/hold?); per-client behavior (bot inline-keyboard vs fe DOM); persistence timing (when does the persisted card update); slot-mutation (does a typed answer change `normalized_slots`?).
- **stance sub-axis** (the posture to resolve under): MVP pragmatism vs full §5 fidelity; consent-record strictness (audit-grade reproducibility) vs UX fluidity; server-authoritative card (rebuild live) vs client-side optimistic update.

### MQ3 — intent-axis (WHAT): *what is the user trying to accomplish?*

**identified-ambiguities-list:**
- `make-taps-feel-acknowledged` — the immediate UX endpoint: a tap visibly registers (the ✓), the user sees progress.
- `unlock-launch-correctly` — the gating endpoint: the CTA appears exactly when (and only when) all blocking questions are resolved.
- `preserve-editability` — a folded answer must remain changeable/undoable (mis-tap correction), not frozen.
- `keep-consent-record-honest` — what the user finally approves must be exactly what they saw (the §5.4 invariant survives folding).
- `keep-two-clients-identical` — bot and fe must show the same folded card (server-composed, no client divergence).
- `propagate-answers-to-the-task` — answered slots must actually reach the launched task's binding content, not just decorate the card.

### MQ4 — boundary-axis: *what is explicitly excluded?*

**identified-ambiguities-list (intrinsic exclusions, Edge-2 routed to both MQ3 and here where unclear):**
- `not-reopening-the-detection-engine` — this is presentation + lifecycle, not detection semantics; the 20 detections and their results are upstream and fixed.
- `not-the-LLM-backend` — no model behavior changes; this is deterministic card/state work.
- `not-the-other-archetypes'-core` — transform/decline/hold semantics aren't re-litigated; the question is only whether/how fold-in touches them.
- `not-a-multi-turn-re-run` — "answer a question" is a resolution recorded on the SAME run, not a fresh clarifier pass (revise is the separate, already-built re-run path; its interaction is in-scope to *describe*, not to redesign).
- `not-payments/escrow/verification` — downstream of approval, untouched.

### MQA — alignment

**reconcile.** MQ1's `specify-an-interaction` and MQ3's `unlock-launch-correctly`+`make-taps-feel-acknowledged` span one joint axis: **the interaction contract** (what the card shows and gates after each resolution). MQ1's `audit-a-consent-invariant` and MQ3's `keep-consent-record-honest` span a second joint axis: **the consent-record timing** (which card is the §5.4 snapshot). These two joint axes are the spine of the inquiry; the remaining MQ3 endpoints (editability, two-client parity, slot-propagation) are facets that hang off them. No irreducible overlap remains after naming these two joints — MQA = reconcile (not surface).

## Stage 3 — Deconstruct + MultiDepth (item-1)

### Deconstruct — `(deliverable, kinds, bounds)`

- **deliverable:** a specified-and-corrected per-resolution card behavior — i.e. (a) a behavioral spec of the post-resolution card (the fold-in contract, fully covering the nuances), AND (b) the code change realizing it (`build_card` resolution-aware; `_to_read` rebuild-live; consent-record timing; tests that assert the card *after* a tap), AND (c) any minimal §5 canon amendment the spec implies.
- **kinds:** design-spec text + code + tests + possibly a catalog §5 addendum + a doc/user-story update (story #2).
- **bounds:** the clarifier card/draft layer only; the 20 detections, the LLM backend, and downstream (payments/verification) are out; revise is described-not-redesigned; both clients must end identical.

**Late-split check:** Deconstruct's tuple is single-deliverable (one coherent behavior, expressed as spec+code+tests). No multi-item internal structure surfaced → Itemize count = 1 confirmed; no late split.

### MultiDepth

- **literal-statement:** "When a Launcher taps a chip to answer one blocking question while others remain, how should the card behave — given the proposed fold-in (answered question becomes a ✓-marked editable slot in the restatement, drops from the question list, CTA unlocks only when all are answered) and the current code gap (card ignores resolutions) — including the small nuances."

- **identified-purpose-motivation-ambiguities (WHY-axis):**
  - `conversion` — every confusing tap is a Launcher who might abandon; the fold-in exists to keep the rewrite-and-approve flow frictionless (the whole reason the clarifier preferred proposals over interrogation).
  - `trust/consent-integrity` — the deeper why: the card is the legal consent artifact (§5.4); "what you saw is what you approved" must hold even as the card mutates under resolutions, or approval means nothing.
  - `correctness-of-the-gate` — a launch button that appears too early (unresolved questions) or never (the current bug) is a correctness failure, not just UX polish.
  - `single-source-of-truth` — the motivation behind server-rebuild: two clients and an audit trail must never disagree about the card's state.
  - `data-fidelity` — answers the Launcher gives must become the task's real binding content, else the clarification was theater.

## Stage 4 — Rephrase (considered articulations)

Bounded by Deconstruct deliverable-shape (specified-and-corrected behavior), the aggregated identified-ambiguities, MQ4's exclusions, and warm substrate:

1. **Fold-in-as-specified (the on-the-table proposal):** answered blocking question → its value fills its normal-form slot in the restatement, marked ✓ and still editable; it leaves the question zone; remaining questions stay; CTA unlocks only when zero blocking questions remain; `build_card` reads `resolution`/`resolution_value`, `_to_read` rebuilds live, the final folded card becomes the §5.4 consent record at approval. (Resolves the interaction-contract joint toward folding; the consent joint toward final-card-as-snapshot.)

2. **Mark-in-place (option a):** the question STAYS in the question zone but renders as answered (✓ + the chosen value shown on the question itself, chips still present for changing it); no migration into the restatement; CTA unlocks when all questions show answered. (Resolves the interaction joint toward in-place acknowledgment — simpler diff, but the question list doesn't shrink.)

3. **Silent-removal (option b):** answered question simply disappears, value flows only into the slot/normalized-slots with no ✓ acknowledgment; CTA unlocks on empty question set. (Resolves the interaction joint toward minimal-chrome — the variant the statement argues against, preserved for adversarial testing.)

4. **Optimistic-client + server-reconcile:** the client immediately marks the tap locally (instant ✓) and then the server-rebuilt card replaces it on the round-trip; defines a consistency model for latency. (Resolves the *single-source-of-truth* facet explicitly — orthogonal to fold-vs-mark, composable with 1/2.)

5. **Resolution-as-revise (collapse the two paths):** treat a typed answer (and maybe any resolution) as a `revise` that re-runs the clarifier rather than a recorded resolution on the same run — folding then falls out of normal re-rendering, but a new run is created each answer. (Resolves the *not-a-multi-turn-re-run* boundary in the opposite direction — preserved to test whether the resolution/revise split is even the right seam.)

6. **Consent-record-snapshot-at-each-step:** instead of the final folded card being the consent record, persist every intermediate card and treat the approve-time one as binding but keep the trail (audit-maximal). (Resolves the consent-timing joint toward a full history rather than a single final snapshot — preserved for the audit-grade stance.)

## Statement-Level Bundle

- **Itemize count:** 1
- **Per-item identifiers:** item-1
- **MQ coverage:** MQ1 (4 readings) · MQ2 (verdict/kinds/stance all populated) · MQ3 (6 WHAT endpoints) · MQ4 (5 exclusions) · MQA = reconcile (two joint axes named: interaction-contract, consent-timing)
- **Deconstruct:** single-deliverable (spec + code + tests + possible canon addendum); no late split
- **MultiDepth WHY:** 5 motivation-ambiguities (conversion / consent-integrity / gate-correctness / single-source-of-truth / data-fidelity)
- **Considered articulations:** 6 (fold-in-as-specified · mark-in-place · silent-removal · optimistic+reconcile · resolution-as-revise · snapshot-trail)

## LAYER 1 Self-Check (single LIGHT pass)

- Mode 1 Premature-split: not fired (count=1; nuances correctly held as ambiguity axes, not items).
- Mode 2 Late-detected multi-item: not fired (Deconstruct single-deliverable).
- Mode 3 MQ bounded-extensibility: not fired (four canonical axes only).
- Mode 4 Per-operation firing missed: not fired (all five operations + MQA present).
- Mode 5 MQ2 missing preparation content: not fired (verdict/kinds/stance all carry content).
- Mode 6 MQ2 missing kinds/stance: not fired (both present and populated).
- Mode 7 2-shape violation: not fired (every MQ is an identified-ambiguities-list; no commitments emitted — fold-in is carried as ONE articulation among six, not adjudicated).
- Mode 8 AMBIGUITY-NATURE conflation: not fired (MQ3 holds WHAT endpoints; MultiDepth holds WHY motivations; checked — "conversion/consent" are motivations in WHY, "unlock-launch/acknowledge" are action-endpoints in MQ3).
- Mode 9 considered-articulations drift: not fired (all six preserve the specified-behavior deliverable shape, span identified ambiguity dimensions, exclude MQ4 vocab, stay within warm substrate).

Friction: low. The statement is rich and self-diagnosing; the main discipline work was resisting the pull to adjudicate toward the on-the-table fold-in proposal and instead preserving it as one variant against five others (notably mark-in-place and resolution-as-revise, which the downstream pipeline should genuinely test).

## Verdict

**HIGH-PROCEED**
