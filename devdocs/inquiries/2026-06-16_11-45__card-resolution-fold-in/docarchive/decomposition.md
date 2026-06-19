# Decomposition — Card Resolution Fold-In

## User Input

/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-16_11-45__card-resolution-fold-in/_branch.md
(operating on sensemaking SV6: the 6-point structural spine + the fold-in skin)

## Step 1 — Coupling Map

Elements: `effective_slots(run, resolutions)` merge · `RunResult.slots` (now effective) · `build_card` reading resolutions · the restatement fold (✓ slot + edit affordance) · the question-zone drop · the unified blocking predicate · `cta_locked` source · `blocking_remaining` (existing) · `_to_read` rebuild-live · consent re-persist at approve · `approve` reading effective slots (not raw normalized_slots) · the schema mark (resolved + kind + value on item/diff) · resolution-kind dispatch (typed/select/stet/override/action) · archetype gate (clarify-only) · transform choice-ack · revise-resets-resolutions · the edit affordance in bot · the edit affordance in fe · §5 canon addendum · post-tap tests · approve-uses-resolved-value test · story #2.

**Clusters (high internal coupling):**
- K1 *the merge core*: `effective_slots` ↔ `RunResult.slots` ↔ kind-dispatch (typed/select fill a slot; stet=kept; override/action≠slot) — one value-store computation; everything reads it.
- K2 *the blocking predicate*: unified `unresolved_blocking(run)` ↔ `cta_locked` ↔ `blocking_remaining` (collapse the duplication into one function two callers share).
- K3 *the card render*: `build_card` resolution-aware ↔ restatement fold ↔ question-zone drop ↔ archetype gate ↔ schema mark (the renderer turns effective slots + resolved-set into the folded card).
- K4 *the consent/approve path*: `approve` reads effective slots ↔ re-persist `card_payload` at approve ↔ `_to_read` rebuild-live (the lifecycle's read+write of the card and the slot-copy to the task).
- K5 *clients*: bot edit affordance ∥ fe edit affordance (two parallel renderers of the server card + the re-open-question affordance).
- K6 *canon+docs*: §5 addendum ↔ story #2 (the written record of the behavior).
- K7 *verification*: post-tap render tests ↔ approve-uses-resolved-value test (consume everything via public surfaces).

**Valleys (low coupling = boundaries):** K1↔K2 cross only via "is this slot resolved?"; K1↔K3 only via effective slots + resolved-set; K1↔K4 only via effective slots; K3↔K5 only via the CardPayload (clients render it, unchanged contract except the new mark); K2 feeds K3 (cta_locked) and K4 (approve gate) through one predicate. The schema mark (K3) is a shared contract K5 reads.

## Step 2 — Boundaries (Top-Down)

Seven pieces at the valleys: **P1** = the merge core (K1), **P2** = the unified blocking predicate (K2), **P3** = the resolution-aware renderer + schema mark (K3), **P4** = the consent/approve+rebuild path (K4), **P5** = client edit affordances (K5), **P6** = canon addendum + story (K6), **P7** = tests (K7).

The merge (P1) is cut FROM the renderer (P3) deliberately: the merge is a value computation consumed by THREE readers (card, approve, blocking predicate); binding it inside `build_card` would re-create the exact card-only-fix trap Sensemaking killed (the "evil twin"). P1 must be upstream and shared.

## Step 3 — Bottom-Up Validation

Atoms: `effective_slots` fn → K1 ✓ · slot↔code map (CJ-I1→goal, I2→target, I3→actions, I4→end_state, I6→bound) → K1 ✓ · kind-dispatch (stet keeps, override/action skip) → K1 ✓ · `unresolved_blocking(run)` fn → K2 ✓ · `cta_locked` now calls it → K3 reads K2 ✓ · `blocking_remaining` refactor to call it → K2 ✓ · the ✓ diff/flag → K3 schema atom · re-open-question chip → K3 (server emits) + K5 (client wires) — split correctly across server/client ✓ · `approve` slot read swap → K4 ✓ · re-persist card → K4 ✓ · `_to_read` rebuild → K4 ✓ · clarify-only gate → K3 ✓ · transform choice-ack → K3 (frontier; minimal) · revise reset → already true (P-note, verify) · §5 addendum → K6 · post-tap test → K7. No atom split against its cluster; the edit affordance correctly spans K3 (server emits the chip) + K5 (clients render+callback) — a genuine interface, not a broken atom. **Confidence: HIGH (top-down/bottom-up agree).**

## Step 4 — Question Tree

**P1 — The merge core.** *What is the single effective-slots value the card, the gate, and the task all read?*
- [ ] `effective_slots(run) -> NormalizedSlots`: start from `run.slots`; for each resolved slot-question, overlay `resolution_value` into its slot (code→slot map)
- [ ] kind dispatch: typed-answer/select → set the slot value; **stet → keep run.slots value (mark "kept")**; override/action → DO NOT touch slots (choices/field-mutations, handled elsewhere)
- [ ] a `resolved_slots(run) -> dict[slot, {value, kind}]` companion (what the renderer marks ✓)
- [ ] placement: on `RunResult` (computed in `run_result()`) so `RunResult.slots` is already effective, OR a standalone helper both `build_card` and `approve` import — **decide placement so NO consumer can read raw un-merged slots by accident** (the evil-twin guard)
- [ ] verify: a resolved typed answer appears in `effective_slots`; an override/action does not alter slots

**P2 — The one blocking predicate.** *What single function decides "is this draft still blocked"?*
- [ ] `unresolved_blocking(run) -> list[str]`: blocking card-entry codes that are still firing AND have no resolution (the existing `blocking_remaining` logic, extracted)
- [ ] `blocking_remaining(draft)` delegates to it; `build_card`'s `cta_locked` derives from it (same predicate, two callers)
- [ ] verify: card `cta_locked` and `blocking_remaining(draft)` are NEVER inconsistent for the same run (a test asserts equality across states)

**P3 — The resolution-aware renderer + schema mark.** *How does the card show a resolved question folded into the draft?*
- [ ] `build_card` takes the resolved-set (and effective slots): an answered slot-question's value renders in the restatement (✓ + value), and it is DROPPED from the question zone
- [ ] schema: a way to mark a restatement line/item as resolved — minimal: a `resolved: bool` + `kind` on `CardDiff` (or a `resolved`/`value` on the slot line), and an **edit affordance chip** (`kind="action"`, "✏️ change", re-opens the question) emitted server-side on the folded line
- [ ] stet renders "kept as written ✓"; CTA unlocks when `unresolved_blocking` is empty
- [ ] archetype gate: this fold logic runs for **clarify only**; transform reflects the chosen option (minimal "→ launching ①" ack); decline/hold unchanged
- [ ] verify: render the card AFTER a resolution — ✓ present on the folded line, the question gone from items, edit affordance present, `cta_locked` correct; a second tap (idempotent) yields the same card

**P4 — The consent/approve + rebuild path.** *How does the lifecycle serve the live card and bind the right slots+snapshot?*
- [ ] `_to_read` rebuilds the card from `(run + resolutions)` on every read (not the stale persisted payload) + injects preview
- [ ] `approve` reads **effective slots** (P1), not raw `run.normalized_slots`, when copying onto the task → the Launcher's answers reach the task (the evil-twin kill)
- [ ] re-persist `card_payload` at approve = the final folded card (the §5.4 consent snapshot the Launcher approved)
- [ ] confirm `revise` resets resolutions (new run, clean) — verify it already holds; document
- [ ] verify: after resolving, GET returns the folded card; approve produces a task whose `normalized_slots` carry the resolved values; the persisted consent snapshot == the approved card

**P5 — Client edit affordances.** *How do the two clients render the folded card + let the Launcher change an answer?*
- [ ] bot `render_card`/`card.py`: render the ✓ folded lines; wire the "✏️ change" action chip → re-open that question (resolution overwrite path)
- [ ] fe `showCard`: same — render folded lines + the change affordance
- [ ] both render from the server CardPayload only (no client-computed card)
- [ ] verify: bot and fe produce equivalent rendered output for the same draft state (parity); tapping "✏️ change" returns to that question

**P6 — Canon addendum + story.** *Where is the post-resolution behavior written down?*
- [ ] catalog §5 minimal addendum: the post-resolution card — answered slot-questions fold into the restatement (✓, editable), drop from the question zone, CTA unlocks at zero unresolved; resolution-kind-aware; clarify-only
- [ ] update `user_stories/launcher/2.md` to show the fold-in behavior
- [ ] verify: the catalog version note bumps; the canon-pin test still passes (registry unaffected — no detection change)

**P7 — Tests (DoD).** *How do we know it's correct + the bug can't return?*
- [ ] post-tap render test (P3's verify) — the regression guard the missing-test let through
- [ ] approve-uses-resolved-value test (P4's verify) — guards the evil twin
- [ ] one-predicate test (P2's verify) — cta_locked ≡ blocking_remaining
- [ ] kind-dispatch tests (typed fills, stet keeps, override/action skip slots)
- [ ] idempotent re-tap + mis-tap-change tests
- [ ] full suite green + ruff clean

## Step 5 — Interface Map

| From → To | What flows | Direction | Assumption check (hidden-coupling probe) |
|---|---|---|---|
| P1 → P3 | effective slots + resolved-set | one-way | renderer assumes stet leaves a value in slots (P1 guarantees) |
| P1 → P2 | "is slot X resolved?" | one-way | predicate uses the SAME resolved test as the merge (share the code→slot map) |
| P1 → P4 | effective slots | one-way | **approve MUST read these, never raw normalized_slots** — the evil-twin guard; the load-bearing assumption |
| P2 → P3 | `unresolved_blocking` → `cta_locked` | one-way | the card's lock = the predicate's verdict (no second computation) |
| P2 → P4 | `unresolved_blocking` → approve gate | one-way | approve's "resolve open questions first" uses the same predicate |
| P3 → P5 | CardPayload incl. the resolved-mark + edit chip | one-way contract | clients render the new mark; the edit chip's callback re-opens the question (a known resolution-overwrite, not a new run) |
| P3 → P4 | the rebuilt CardPayload | one-way | `_to_read` calls `build_card(run+resolutions)`; the persisted snapshot at approve is this same render |
| P4 → P7 | endpoints/behaviors | one-way | tests hit public surfaces only |
| P1/P3 → P6 | the realized behavior | one-way | canon describes what was built (no drift: addendum written from the code) |

## Step 6 — Dependency Order

1. **P1** (the merge — everything downstream reads effective slots/resolved-set)
2. **P2** (the predicate — independent of P1's values but pairs with it; can be built alongside)
3. **P3** (renderer — consumes P1 + P2) ∥ start while P2 finishes
4. **P4** (lifecycle — consumes P1 effective slots + P2 gate + P3's rebuilt card)
5. **P5** (clients — consume P3's CardPayload contract incl. the edit chip)
6. **P7** (tests — as each piece lands; the integration guards last)
7. **P6** (canon+story — written from the finished behavior; last, non-blocking)

No cycles. P1 is the hub by design (the single value-store the spine demands).

## Step 7 — Self-Evaluation (full, 7 dimensions)

| Dimension | Verdict | Note |
|---|---|---|
| Independence | PASS | each piece answerable through stated interfaces; P3 buildable against P1's helper + a fixture resolved-set |
| Completeness | PASS | all SV6 spine points land: #1→P1, #2(approve)→P4, #2(card)→P3, #3→P2, #4→P4, #5→P4(`_to_read`)+P5, #6 gate→P3; the skin (fold+editability+kind-aware)→P3+P5; revise-reset→P4; open items (§5 wording, transform-ack) → P6/P3 frontier |
| Reassembly | PASS | walk a tap: P5 sends resolve → P4 records + P1 merges → P2 says still-blocked? → P3 renders folded card (✓, edit chip, CTA state) → P5 redraws; at approve P4 reads effective slots → task carries answers + snapshot persisted. Every WHY met (conversion=fold visible; consent=snapshot; gate=one predicate; parity=server render; fidelity=effective slots→task) |
| Tractability | PASS | each piece ≈ a focused pass; whole ≈ half a day |
| Interface clarity | PASS | assumptions column populated; the evil-twin guard named explicitly as P1→P4's load-bearing assumption |
| Balance | PASS | P3/P4 largest, P1/P2 small-but-central, P6 trivial; no single piece is 80% |
| Confidence | HIGH | Steps 2/3 agree; the one cut that mattered (P1 out of P3) is justified by the killed evil-twin |

**Determination-mechanism check:** the runtime determinations all have owning pieces — "is this slot resolved / what value" (P1), "is the draft blocked" (P2 single predicate), "which archetype folds" (P3 gate), "which card is served" (P4 rebuild-live), "which card is the consent snapshot" (P4 re-persist-at-approve). No presupposed-but-unowned determination.

**Verdict: 7/7 PASS — the seven pieces are the build skeleton; P1 is the hub, and cutting it out of the renderer is what keeps the evil twin dead.**
