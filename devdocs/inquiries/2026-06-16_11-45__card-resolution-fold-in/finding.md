---
status: active
model: claude-opus-4-8[1m]
effort: max
---
# Finding: Card Resolution Fold-In

## Question

In Crowdjump (a marketplace where task posters — "Launchers" — pay verified humans to do digital tasks), a Launcher submits a task and the AI reviewer ("the clarifier") sends back a **card**: a marked-up draft of the task with some parts pre-filled and some shown as questions with tap-able answer buttons ("chips"). The question this inquiry answers: **when the Launcher taps a chip to answer ONE of those questions while others remain unanswered, how should the card behave?**

The proposal on the table was "fold-in": the answered question becomes a ✓-marked, still-editable line in the draft, drops out of the question list, the other questions stay, and the "Launch" button appears only when every question is answered. The inquiry was asked to (a) decide that behavior including its small nuances, and (b) reconcile it with a known code gap — the card renderer (`build_card` in `src/services/clarifier_card.py`) never reads the recorded answer, and the draft-read endpoint (`_to_read` in `src/routers/clarifier.py`) serves the stale card saved at review time, so today a tapped chip looks like nothing happened (no ✓, no Launch button).

The goal: a specified-and-corrected per-resolution card behavior — a behavioral spec plus the code realizing it plus any minimal canon amendment — bounded to the clarifier card/draft layer, serving five motivations: **conversion** (don't lose the Launcher to confusion), **consent-integrity** (the card is the legal record of what was approved), **gate-correctness** (the Launch button appears exactly when it should), **single-source-of-truth** (two clients + an audit trail never disagree), and **data-fidelity** (the Launcher's answers actually reach the launched task).

## Finding Summary

- **The real defect is bigger than a stale card — it is one omission with two faces.** The same "the code ignores the recorded answers" mistake makes the *card* stale (a cosmetic symptom the user noticed) AND, if fixed carelessly, makes the *launched task drop the Launcher's answers* (a silent correctness symptom nobody noticed). Fixing only the card would expose the second, worse bug — the "evil twin": the card shows the answer, the task binds the LLM's original.

- **The fix is a structural spine + a presentation skin.** The spine is non-negotiable and identical no matter how the card looks; the skin (fold-in vs the alternatives) is the cosmetic choice on top. The inquiry's main move was promoting the spine above the cosmetic question the user originally asked.

- **The spine's core is one read-path, not a merge.** Every normal-form slot (the task's *action / target / end-state / bound*) is read through a single function, `effective_slots(run)`, which starts from the LLM's values and overlays the Launcher's recorded answers. The card, the Launch-button gate, AND the approval-to-task copy all read ONLY through it — so no code path *can* read a raw, un-merged value. That single read-path is what makes the evil twin structurally impossible.

- **Each slot also carries who chose it** (`source: llm | launcher`). This one field powers three things at once: the audit record (who approved what), the "✓ accepted vs proposed" distinction the card needs, and "revert to suggestion" (revert = drop the launcher value, fall back to the LLM's).

- **One blocking predicate replaces two.** Today the card computes "is the Launch button locked?" independently from the lifecycle's "is the draft still blocked?" — and they disagree the moment an answer is recorded (that disagreement IS the current bug). They collapse into one shared function, `unresolved_blocking(run)`.

- **The chosen skin is fold-in, but only WITH an edit affordance.** The answered question folds into the draft as a ✓ line that carries a "✏️ change / ↺ revert" control; it leaves the question list; the Launch button unlocks when no blocking question remains. Fold-in without that edit control would be *worse* than the simplest alternative, because a mis-tapped answer would be unfixable. Honest caveat: for a card with a *single* question, fold-in and the "mark it answered in place" alternative look identical — the difference only matters at 2–3 questions.

- **Folding is answer-kind-aware, framed as a suggestion-mode.** The LLM's fills are *suggestions*: tapping a chip **accepts** one, typing **replaces** it, a "keep my wording" tap **rejects** it (the existing "stet"), and a folded line offers **change/revert**. A single "resolved=true" boolean is too coarse — it can't tell "filled with X" from "kept original" from "chose to launch."

- **Fold-in applies to clarify cards only.** The other card shapes have nothing to fold: a "this is two jobs" card (transform) presents a *choice*, not a slot to fill; a "can't launch" card (decline) and a "needs human review" card (hold) have no answerable questions.

- **The server rebuilds the card live; the clients are unchanged.** Because both clients (the Telegram bot and the web client) already re-fetch and redraw the *server's* card after every tap, fixing the server (`_to_read` rebuilds from the run + recorded answers) makes both correct for free, and keeps them identical. The card saved on the draft becomes a pure snapshot, re-written at approval to match exactly what the Launcher approved.

- **A small canon clarification is required**, not a contradiction: the catalog's consent rule (§5.4) says the record is "the card as shown" — clarified to mean "the card *reproducible from* the run + recorded answers," persisted at approval as the human-readable snapshot over the authoritative answer-log.

## Finding

The clarifier card is Crowdjump's rewrite-and-approve surface: rather than interrogating a Launcher with a quiz, the AI reviewer rewrites their messy task into a clean draft and asks them to approve it, filling what it can and asking only what it can't. This inquiry is about the moment *between* — when the Launcher has answered some but not all of the open questions. The user noticed the card doesn't visibly react to a tap; the inquiry found that the same root cause threatens the integrity of the launched task itself.

### 1. The defect, correctly stated

The card renderer takes only the AI's analysis of the task (the "run") and never looks at the answers the Launcher has recorded since. So after a tap, the rebuilt card is byte-identical to the one shown at review time. That is the **cosmetic face**: no ✓, no progress, no Launch button — the tap appears to do nothing.

The **correctness face** is hiding behind it. When a draft is finally approved, the approval code copies the AI's *original* slot values onto the real task. A typed answer (say, the exact page the task targets) lives in the answer record, not in those original values — so a naive "just make the card read the answers" fix would update the card but leave approval still copying the originals. The result would be a card that *shows* the Launcher's answer and a launched task that *silently drops it*. This is the **evil twin**: more dangerous than the visible bug because it looks correct. Any fix that touches the card without also touching approval creates it. This realization reframed the whole inquiry: the fix is not "make the card render the answer" — it is "make the answers reach everything that reads slots."

### 2. The structural spine (non-negotiable, true under any card style)

**2.1 One slot read-path — `effective_slots(run)`.** Build one function that returns the task's normal-form slots with the Launcher's recorded answers overlaid on the AI's originals, each slot tagged with who chose it (`source: llm | launcher`). Make this the *only* way any code reads slots: the card renderer reads it, the Launch-button gate reads it, and — critically — the approval-to-task copy reads it instead of the raw originals. Because there is exactly one read-path, no code *can* accidentally read an un-merged value; the evil twin cannot exist.

A refinement that came out of adversarial review matters here: this is a **read-contract, not a storage rewrite**. The physical storage stays as it is today (the AI's slots on the run, the answers on the per-question detection records). What unifies is the *view* — one function everything reads through. This keeps the change small and avoids re-architecting how runs store data.

**2.2 The `source` field does triple duty.** Tagging each slot with `llm` or `launcher` is not gold-plating — it is load-bearing three times over. It is the audit/consent provenance ("the Launcher chose this value, the AI proposed that one"). It is how the card knows to render a slot as "✓ accepted" versus "proposed." And it is how "revert to suggestion" works: reverting simply drops the launcher value and falls back to the AI's.

**2.3 One blocking predicate.** Today two separate computations answer "is this still blocked": the card's own Launch-lock, and the lifecycle's `blocking_remaining`. They agree until an answer is recorded — at which point the card's (which ignores answers) says "still locked" while the lifecycle's (which honors them) says "unblocked." *That disagreement is the current bug.* Collapse them into one shared function, `unresolved_blocking(run)`, that both the card's Launch-lock and the approval gate call.

**2.4 Server rebuilds live; consent snapshot at approval.** The draft-read endpoint must rebuild the card from the run + recorded answers on every read, rather than serving the card saved at review time. Because both clients already re-fetch and redraw the server's card after each tap, this single server change makes both correct and keeps them identical — no client logic computes card state. The card stored on the draft becomes a pure snapshot; it is re-written at approval so the persisted record is exactly the card the Launcher approved.

**2.5 Clarify-only.** This whole fold mechanism runs only for "clarify" cards. The other shapes have nothing to fold — a "two jobs" transform card presents a choice; a decline or hold card has no answerable question.

### 3. The presentation skin: fold-in, with editability

On top of the spine, the chosen look is **fold-in**: an answered question's value moves up into the draft as a ✓-marked line and leaves the question list, so the questions visibly shrink toward zero and the Launch button appears when none remain. This is the conversion win — the answer becomes part of the *understood draft* rather than lingering in a "still pending" zone.

Fold-in carries one **mandatory cost**: because folding removes the answer chips, each folded line must carry its own **"✏️ change / ↺ revert"** control. Without it a mis-tap is unfixable, which would make fold-in worse than the alternative. With it, correction is one tap. An honest scope note: when a card has only one question, fold-in and the simpler "mark it answered where it sits" alternative are visually identical; the distinction earns its keep only at two or three questions. The alternative ("mark-in-place" — keep the answered question in the list but show it answered, chips intact) remains the documented fallback if a client cannot render the edit control cleanly.

### 4. Suggestion-mode framing (resolves the answer-kind nuances)

The cleanest mental model — for the canon, the clients, and the Launcher — is that the AI's fills are **suggestions**:
- tapping a chip **accepts** a suggestion (✓, value folds in),
- typing **replaces** it (the Launcher's text folds in),
- a "keep my wording" tap **rejects** it (the existing "stet" — folds as "kept as written"),
- a folded line offers **change** (re-open) and **revert** (back to the AI's suggestion).

This single vocabulary resolves the per-kind nuances the user asked about: a select-chip and a typed answer both fill a slot (differing only in source); a stet keeps the original, marked; and the *non-slot* resolutions (e.g. "add a language filter," or the transform's "launch just task ①") are choices/field-mutations handled in their own zone, not slot folds. Editing a slot that was *already* filled by the AI uses the same overwrite path and simply doesn't gate (it isn't a blocking question) — so every slot line is editable, not only the answered ones.

### 5. The nuances, answered

- **Editing / changing / un-doing an answer:** the folded line's change/revert control; a re-tap overwrites (answers are single-valued per slot), and revert drops the launcher value back to the AI's suggestion.
- **Select chip vs typed vs stet vs override:** all unified by suggestion-mode (accept / replace / reject / choose); the `source` field distinguishes accepted from proposed; stet folds as "kept."
- **Is the consent record the run-time card or the final folded card?** The authoritative record is the run + the answer-log (always reproducible); the *persisted snapshot* is the approval-time folded card, carrying provenance. Catalog §5.4 is clarified, not contradicted.
- **Revise × prior answers:** revising the task text starts a fresh run with no answers (new text = new questions); prior answers do not carry forward. Correct by default; documented, with a revisit trigger if Launchers report losing partial answers.
- **Two-client consistency:** guaranteed by server-rebuild — neither client computes card state.
- **Mis-tap and idempotent re-tap:** re-tap overwrites (already true in the recording code); mis-tap is the change/revert control.
- **Transform / decline archetypes:** no foldable questions; transform reflects the chosen option (its acknowledgment form is a small open frontier), decline/hold unchanged.
- **Does folding change the slots copied to the task?** Yes — and that is the whole point (data-fidelity). The merged `effective_slots` are what approval copies, so the Launcher's answers reach the launched task.

## Next Actions

### MUST
- **What:** Build `effective_slots(run)` (slots overlaid with recorded answers, each carrying `source: llm | launcher`) and route the card renderer, the blocking predicate, AND the approval-to-task copy through it — the single slot read-path
  **Who:** AI session, in `src/services/clarifier.py` (or `clarifier_card.py`) + `src/services/clarifier_drafts.py` (`approve`)
  **Gate:** at implementation start (it is the hub every other piece depends on)
  **Why:** kills the evil twin structurally — with one read-path, no code can bind an un-merged value; realizes data-fidelity

- **What:** Extract `unresolved_blocking(run)` as the one blocking predicate; have both the card's Launch-lock and `blocking_remaining` call it
  **Who:** AI session, `clarifier_drafts.py` + `clarifier_card.py`
  **Gate:** alongside the read-path
  **Why:** the current bug is the two-predicate disagreement; one predicate fixes gate-correctness

- **What:** Make the card renderer resolution-aware — fold an answered slot-question into the draft (✓ + value + a server-emitted "change/revert" control), drop it from the question list, gate on `unresolved_blocking`; clarify-archetype only
  **Who:** AI session, `clarifier_card.py` + a `resolved`/`source` mark on the card schema
  **Gate:** after the read-path
  **Why:** the visible fix (conversion + the editability the fold-in requires)

- **What:** Make `_to_read` rebuild the card live from run + answers; re-persist the card at approval as the consent snapshot
  **Who:** AI session, `src/routers/clarifier.py` + `approve`
  **Gate:** after the renderer
  **Why:** kills the stale-card symptom; keeps both clients correct + identical; fixes consent-snapshot timing

- **What:** Add the regression tests that hid the bug — assert the rendered card AFTER a tap (✓ present, question gone, Launch-lock state, idempotent re-tap), that approval binds the resolved value, and that the card's lock ≡ `blocking_remaining`
  **Who:** AI session, `src/tests/`
  **Gate:** with each piece
  **Why:** the missing post-tap test is exactly how this bug shipped green

### COULD
- **What:** Wire the "✏️ change / ↺ revert" affordance render in both clients (`bot/flows/card.py`, `fe/app.js`)
  **Who:** AI session
  **Gate:** after the renderer emits the affordance
  **Why:** completes the mandatory editability on the actual clients
  **Depends-on:** MUST item "resolution-aware renderer". GATED — the clients render what the server emits.

- **What:** Adopt the suggestion-mode vocabulary (accept/replace/reject/change-revert) in the card text + a minimal catalog §5 addendum describing the post-resolution card; clarify §5.4 wording
  **Who:** AI session, `devdocs/task_consumer_catalog.md`
  **Gate:** after the behavior is built (write canon from the realized behavior)
  **Why:** §5 is silent on the post-resolution card; the framing resolves the kind nuances
  **Depends-on:** MUST item "resolution-aware renderer". GATED — canon documents the built behavior.

- **What:** Update `user_stories/launcher/2.md` to show the fold-in (✓ slots, shrinking questions, change/revert, Launch appearing)
  **Who:** AI session
  **Gate:** after the behavior is built
  **Why:** the story currently shows the pre-fix card
  **Depends-on:** MUST item "resolution-aware renderer". GATED.

### DEFERRED
- **What:** Define the transform card's "choice-made" acknowledgment (e.g. "→ launching task ①") — **Gate:** when transform-card UX is next touched — **Why:** fold-in is clarify-only, so the transform choice has no acknowledgment form yet
- **What:** Harvest answers as eval signal ("AI proposed X / Launcher typed Y" = a labeled miss) into the case-file corpus — **Gate:** when the clarifier eval-harness work is taken up (the data — answer value + source — already persists) — **Why:** turns real corrections into LLM-calibration data
- **What:** The "form-card" redesign (every slot an editable field from the start; no question/draft split) — **Gate:** a dedicated card-layout (§5.2) inquiry — **Why:** the system-level evolution fold-in is the incremental step toward; bigger than this gap
- **What:** A full per-slot lifecycle state machine (proposed → answered → edited → reverted) — **Gate:** the form-card era — **Why:** the clean generalization of the minimal `{value, source}` model

## Reasoning

**Why the spine outranks the fold-vs-mark question (the inquiry's central move).** The user asked a presentation question ("how should the card behave on a tap"). Sensemaking found the load-bearing decision was *structural*, not cosmetic: whichever way the ✓ renders, the answers must reach the task and "blocked" must mean one thing. So the cosmetic choice was demoted to a "skin" over a non-negotiable "spine." This prevented the most dangerous outcome — a tidy fold-in UI sitting on top of a task that silently drops answers.

**Why a card-only fix was killed (the evil twin).** The Risk perspective in Sensemaking surfaced that "just make `build_card` read the answers" fixes the card but not approval — producing a launched task that drops the Launcher's typed answers while the card looks correct. This is *worse than the current bug* because it is invisible. The fix had to be all-or-nothing across card + approval + predicate; hence the single read-path.

**Why "merge two stores" became "one read-contract" (Innovation superseded the spine's own framing).** Decomposition framed the core as merging two stores (the AI's slots + the answer records). Innovation's inversion asked "what if there's one store?" and Critique refined it: the win isn't a physical rewrite, it's a single *read function* everything goes through. This is stronger than a merge — a merge can be forgotten at one call site (re-creating the evil twin); a single read-path cannot, because there is no other path. Notably, the inquiry let its own earlier framing be improved rather than protected.

**Why fold-in survived but only conditionally.** The prosecution for the simpler alternative (mark-in-place — keep the answered question in the list, chips intact, just show it answered) was strong: it keeps correction free (chips stay) and adds no new UI. Fold-in won on the acknowledgment argument (an answer that stays in the "questions" zone still reads as unfinished; folding it into the draft is the conversion signal), but the counter forced a real concession: fold-in is acceptable *only with* a change/revert control, and for a single-question card the two approaches are identical. Mark-in-place is the documented fallback.

**Why the consent model is "log + snapshot," not one or the other.** Innovation's inversion proposed dropping the saved card blob entirely (the answer-log is the real record; the card is derivable). Critique quoted the catalog's consent rule (§5.4 — "the card as shown") and refined rather than flipped: the authoritative record is run + answer-log (reproducible), and the approval-time card is persisted as the human-readable snapshot carrying provenance. This implements §5.4 more robustly (the snapshot can't drift from the log because it's computed from it) rather than contradicting it.

**Why suggestion-mode resolves the kind nuances.** A single "resolved" boolean can't distinguish accepting a chip, typing a replacement, and keeping the original. Modeling the AI's fills as *suggestions* (accept/replace/reject/change-revert) gives one coherent vocabulary that maps cleanly onto the four resolution kinds and the `source` field, and matches a familiar mental model (suggestion-mode in document editors).

**Killed / deferred.** The "form-card" redesign (all slots editable fields, no question zone) was killed for this scope — it's a bigger §5.2 redesign than the gap needs — but preserved as the frontier fold-in steps toward. Silent-removal (answer just disappears, no ✓) was killed: no acknowledgment violates conversion and mis-tap correction. The full per-slot state machine was deferred to the form-card era; the eval-signal harvest was deferred to eval-harness work (the data already persists).

## Open Questions

### Monitoring
- After the build, watch whether Launchers report losing partial answers on a revise (the revise-resets-answers behavior); if it recurs, reconsider carry-forward.
- Whether single-question cards (where fold-in ≡ mark-in-place) dominate in practice — if so, the fold-in complexity earns less than expected.

### Blocked
- The exact transform "choice-made" acknowledgment is blocked on the next transform-card UX pass (out of this inquiry's clarify-only scope).

### Research Frontiers
- The "form-card" model (every normal-form slot an editable field from submission, dissolving the question/draft split) — a different §5.2 card layout, requiring its own inquiry.

### Refinement Triggers
- If a client genuinely cannot render the "change/revert" control cleanly, fall back to mark-in-place for that client (the documented alternative).
- If the eval-harness work begins, the persisted answer values + source become a labeled-miss corpus (the deferred eval-signal route activates).

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
[On user_stories/launcher/2.md] if user clicks on [a filled heart] what will happen? other questions are not answered. so our text answer should acknowledge the selection and other questions should be prompted again, should [the question] be showed still but with marked selection?? or shoudnt be shown anymore?

[+ the assistant's proposed fold-in answer and code-gap diagnosis, passed to /traverse:]
the answered question FOLDS INTO the restatement as a now-filled slot (✓ marked, still editable), drops out of the question list, the other questions stay open, and the launch CTA unlocks only when ALL questions are answered. Current code gap: build_card never reads the detection record's resolution field, and _to_read serves the stale persisted card_payload. "lets dive deep into this one and figure out small nuances as well."
```

</details>
