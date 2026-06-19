# Branch: card-resolution-fold-in

## Source Input

```text
When a Launcher taps a chip to answer ONE blocking question on the clarifier card (e.g. tapping [a filled heart] for "what's visible when done?"), while OTHER questions remain unanswered — how should the card behave? The recommendation on the table: the answered question FOLDS INTO the restatement as a now-filled slot (✓ marked, still editable), drops out of the question list, the other questions stay open, and the launch CTA unlocks only when ALL questions are answered. The user wants to dive deep into this and figure out the small nuances as well. Also: the current code has a gap — build_card never reads the detection record's `resolution` field, and routers/clarifier.py `_to_read` serves the stale persisted card_payload rather than rebuilding from run+resolutions, so a tapped chip currently looks like nothing happened (no ✓, no CTA unlock). Nuances to surface include: how an already-answered slot is edited/changed/un-done; what happens to a select chip's mark vs a typed answer vs a stet/override; whether the persisted consent record (card-as-shown, catalog §5.4) is the run-time card or the final folded card; how revise interacts with prior resolutions; how the two clients (bot + fe) stay consistent; mis-tap correction; idempotent re-taps; the transform/decline archetypes (do they even have foldable questions?); and whether folding changes the normalized slots that get copied to the task at approval.

context: this is the Crowdjump clarifier (devdocs/task_consumer_catalog.md §5 marked-up-draft card; §2.6 resolution field; §5.4 consent record). The card renderer is src/services/clarifier_card.py; the draft lifecycle is src/services/clarifier_drafts.py + src/routers/clarifier.py; clients are src/bot/flows/card.py + launch.py and fe/app.js.
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-16_11-45__card-resolution-fold-in/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** item-1
- **Verdict:** HIGH-PROCEED
- **Flagged conditions:** none

## Question

Literal statement: "When a Launcher taps a chip to answer one blocking question while others remain, how should the card behave — given the proposed fold-in (answered question becomes a ✓-marked editable slot in the restatement, drops from the question list, CTA unlocks only when all are answered) and the current code gap (card ignores resolutions) — including the small nuances."

What kinds of ask this carries (MQ1, preserved as ambiguities):
- `fix-a-bug` — the card doesn't reflect resolutions; repair it.
- `specify-an-interaction` — define the full per-resolution UX contract; the code change implements it.
- `extend-canon` — catalog §5 is silent on the *post-resolution* card; this may need a §5 amendment, not just code.
- `audit-a-consent-invariant` — because §5.4 makes the card the consent record, "what is shown after a resolution" is partly a correctness question, not only UX.

Plausible action-endpoints (MQ3, WHAT):
- `make-taps-feel-acknowledged` (the ✓ registers visibly)
- `unlock-launch-correctly` (CTA appears exactly when all blocking questions resolved — never early, never never)
- `preserve-editability` (a folded answer stays changeable / undoable)
- `keep-consent-record-honest` (what's approved = what was seen, §5.4)
- `keep-two-clients-identical` (bot + fe show the same server-composed folded card)
- `propagate-answers-to-the-task` (answered slots reach the launched task's binding content)

## Goal

Deconstruct tuple — **deliverable:** a specified-and-corrected per-resolution card behavior = (a) a behavioral spec of the post-resolution card (the fold-in contract, covering the nuances), (b) the code realizing it (`build_card` resolution-aware; `_to_read` rebuild-live; consent-record timing; tests asserting the card *after* a tap), (c) any minimal §5 canon amendment the spec implies. **kinds:** design-spec + code + tests + possible catalog §5 addendum + story #2 update. **bounds:** the clarifier card/draft layer only.

WHY-axis motivations (preserved as ambiguities):
- `conversion` — every confusing tap risks abandonment; fold-in keeps rewrite-and-approve frictionless.
- `trust/consent-integrity` — the card is the legal consent artifact; "what you saw is what you approved" must survive the card mutating under resolutions.
- `gate-correctness` — a CTA that appears too early or never is a correctness failure, not polish.
- `single-source-of-truth` — two clients + an audit trail must never disagree about card state.
- `data-fidelity` — the Launcher's answers must become the task's real binding content, not card decoration.

Context downstream consumers need (MQ2):
- **verdict:** catalog §5.2 (zones, diff marks, chip kinds), §2.6 (resolution enum: accepted-chip | typed-answer | stet | override | abandoned | n-a), §5.4 (consent record); live code shapes (`CardPayload`, `DetectionRecord.resolution`/`resolution_value`, `blocking_remaining`, `_to_read`, `build_card`, `approve`'s slot-copy); the detections-inquiry finding (archetypes, stet scope rule, proposal-vs-question).
- **kinds:** per-resolution-kind behavior (select/typed/stet/override differ); per-archetype (does fold-in apply to transform/decline/hold?); per-client (bot vs fe); persistence timing; slot-mutation (does a typed answer change `normalized_slots`?).
- **stance:** MVP pragmatism vs full §5 fidelity; consent-strictness (audit-grade reproducibility) vs UX fluidity; server-authoritative rebuild vs client optimistic update.

What would explicitly fail (MQ4 — negative spec):
- re-opening the detection engine (the 20 detections + results are upstream, fixed)
- changing the LLM backend (deterministic card/state work only)
- re-litigating transform/decline/hold core semantics (only whether/how fold-in touches them)
- redesigning the resolution-vs-revise seam as a multi-turn re-run (revise is described, not redesigned)
- touching payments/escrow/verification (downstream of approval)

## Considered Articulations

**Item item-1 — "define+fix the per-resolution card behavior":**
1. **Fold-in-as-specified** (the on-the-table proposal): answered blocking question → fills its normal-form slot in the restatement, ✓-marked and editable; leaves the question zone; remaining questions stay; CTA unlocks at zero blocking; `build_card` reads resolutions, `_to_read` rebuilds live, the final folded card is the §5.4 snapshot at approval.
2. **Mark-in-place** (option a): the question STAYS in the question zone but renders answered (✓ + chosen value, chips still present to change); no migration to restatement; CTA unlocks when all show answered.
3. **Silent-removal** (option b): answered question disappears, value flows only to the slot, no ✓; CTA unlocks on empty set. (The variant the statement argues against — kept for adversarial testing.)
4. **Optimistic-client + server-reconcile:** client marks the tap instantly, server-rebuilt card replaces it on the round-trip; a consistency model for latency (orthogonal, composable with 1/2).
5. **Resolution-as-revise:** treat a typed answer (maybe any resolution) as a `revise` that re-runs the clarifier; folding falls out of normal re-render, but a new run per answer. (Tests whether the resolution/revise seam is even right.)
6. **Consent-record-snapshot-trail:** persist every intermediate card, approve-time one binding but keep the trail (audit-maximal). (For the audit-grade stance on consent-timing.)

## Scope Check

Question covers goal. Deconstruct bounds (clarifier card/draft layer; spec+code+tests+possible §5 addendum) match the Goal; MQ4 exclusions bound the other side. The question and goal both target the *general* per-resolution behavior (the pattern), with the [a filled heart] tap as one motivating instance — per the specific-vs-pattern default, the inquiry addresses the **broader pattern** (any blocking-question resolution, any resolution-kind, any archetype), not only the end-state chip example.

Specific-vs-pattern: the example tap illustrates; the inquiry resolves the general contract.

## Layer Commitment

Primary layer: **Process** — what STEPS the card-resolution interaction runs (tap → record → rebuild → re-render → gate → approve-snapshot), the gates (CTA unlock), and the mechanism (resolution-aware `build_card`, live rebuild). The deliverable is the corrected *behavior/procedure* of an existing component.

Out of scope for THIS run:
- **Meaning** — what the card IS (the marked-up-draft consent artifact) is settled canon (catalog §5 / detections finding); not re-opened.
- **Structural** — the `CardPayload`/`CardItem`/`CardDiff` schema shape already exists and largely suffices; any schema touch is a minimal consequence of the Process decision (e.g. a `resolved`/`value` field on an item), not the inquiry's focus.

Sequential note: this inquiry is a Process refinement of an already-built component (the clarifier card, BOM §5/§7), continuing the clarifier line; no further layer inquiry is queued unless the spec implies a structural schema change worth its own pass.

## Relationships note

CONTINUES FROM the clarifier line: `devdocs/inquiries/2026-06-12_11-59__task-consumer-llm-detections/` (the catalog §5 card spec + §2.6 resolution field this refines) and the clarifier BOM `devdocs/inquiries/2026-06-12_13-16__clarifier-component-bom/` (the implemented §5/§6/§7 this corrects).
