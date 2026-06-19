# Sensemaking — Card Resolution Fold-In

## User Input

/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-16_11-45__card-resolution-fold-in/_branch.md

## SV1 — Baseline Understanding

Make tapping a chip visibly do something: mark the answered question ✓, drop it from the list, and show the launch button once everything's answered. Fix `build_card` to read resolutions and have the router rebuild the card live.

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- C1: `build_card(rr)` takes only `RunResult`; resolved values live on `DetectionRecord.resolution`/`resolution_value` (a *different store* than `rr.slots`). Folding requires bringing these two stores together. (surfacing tr-1/2)
- C2: `approve` copies `run.normalized_slots` onto the task. Those slots are the LLM's; a typed answer (e.g. target) is NOT in them. Without a merge, **answers never reach the task** — clarification would be cosmetic. (tr-8)
- C3: §5.4 consent record = "the card as shown," persisted once at run time. Resolutions never re-persist it. (tr-9)
- C4: both clients re-fetch + redraw the *server* card (`get_draft → render`). The fix location is server-side; clients need no change for parity. (tr-16/17)
- C5: canon (§5.2) has no "✓/resolved" diff-mark; the schema `CardDiff`/`CardItem` has no resolved flag. The ✓ has no home yet. (tr-11/18)
- C6: `blocking_remaining(draft)` already computes "resolved & still-firing"; `build_card.cta_locked` computes blocking independently. Two sources of truth that can disagree. (tr-5)
- C7: fold-in applies to **clarify** slot-questions only. Transform = a *choice* (launch all / just N), not a slot. Decline/hold have nothing to answer. (tr-13/14)
- C8: `revise` creates a NEW run with no resolutions — prior answers don't carry. (tr-19)
- MQ4 bounds: not the detection engine, not the LLM, not downstream.

**Key Insights**
- KI1: **The bug and the data-fidelity gap are the same omission seen twice.** `build_card` ignoring resolutions makes the *card* stale (cosmetic symptom); `approve` ignoring resolutions makes the *task* wrong (correctness symptom). One fix — *merge resolutions into the slots* — cures both, IF the merge happens upstream of both consumers.
- KI2: **The right merge site is `run_result()` / the `RunResult`, not `build_card` alone.** If `RunResult.slots` already carries the resolved values, then `build_card` folds for free (the slot path already renders filled slots, tr-23) AND `approve` (which reads `normalized_slots`) gets the right data — but only if approve reads the *merged* slots, not the raw `run.normalized_slots`. So the merge is a function `(run + resolutions) → effective slots` consumed by BOTH the card and approve.
- KI3: **"Fold-in vs mark-in-place" is a presentation choice; the load-bearing decision is the merge + the single blocking source.** Whichever way the ✓ renders, the correctness spine (resolved value → slot → task; one definition of "blocking") is identical. The pipeline should not let the cosmetic question dominate the structural one.
- KI4: **Server-rebuild dissolves three nuances at once.** Two-client parity (C4), consistency (no client optimistic state), and the stale-card bug all collapse if `_to_read` rebuilds `(run + resolutions) → card` every read. The persisted `card_payload` then becomes purely the *consent snapshot*, written at the moments that matter (run time, and re-written at approve).
- KI5: **Resolution kinds fold differently — and the schema must say which.** typed-answer/select → fill a slot (value shown ✓). stet → "kept your original" (unchanged, acknowledged). override (I7 keep-as-one) and action (I5 add-filter, I7 launch) → not slot folds at all; they drive task fields or actions. A single "resolved=true" flag is too coarse; the fold needs the kind.
- KI6: **Editability is the fold-in tax.** Once a question leaves the question zone, "change my answer" needs a home — a tap target on the folded slot that re-opens it. Mark-in-place gets this for free (chips stay); fold-in must add it. This is the strongest cost of fold-in and the strongest point for mark-in-place.
- KI7: **The consent record should be the card the Launcher actually approved** — i.e. the final folded card at approve time, not the run-time card. Re-persist `card_payload` at approve. (Optional: keep the run-time card too, for the trail.)
- KI8: **`revise` resetting resolutions is correct, not a bug** — a new run = new questions; old answers to old text are moot. The only nuance: a Launcher who answered 2 of 3 then edits the desc loses the 2 — acceptable because editing the *text* is a bigger move than answering, and the bot/fe make edit an explicit, separate action.

**Structural Points**
- SP1: the merge — `effective_slots(run) = run.slots overlaid with {slot ← resolution_value for each resolved slot-question}`. One function, two consumers (card render + approve).
- SP2: `build_card` signature must change to see resolutions (either take the run/resolutions, or take pre-merged slots + a resolved-set).
- SP3: `cta_locked` must be sourced from the same predicate as `blocking_remaining` (one function; delete the duplication).
- SP4: a minimal schema/canon addition: a way to mark a restatement slot (or item) as *resolved* (✓ + its value + an edit affordance).
- SP5: archetype gate — fold-in logic runs only for clarify; transform/decline/hold keep current behavior (with transform's choice possibly re-rendered, a frontier).

**Foundational Principles**
- FP1: server is the single source of truth for card state (no client-computed card). Inherited from the catalog's "server-composed card" decision.
- FP2: definedness ≠ truth is unaffected — resolutions are the Launcher's stated values, recorded, not verified.
- FP3: the card-as-shown IS the consent (§5.4) — so the card and the launched task must never disagree about the slots.

**Meaning-Nodes:** the merge · effective slots · one blocking predicate · fold vs mark · resolution-kind-aware folding · the consent snapshot · editability home.

## SV2 — Anchor-Informed Understanding

This isn't a rendering tweak — it's **closing a store-merge gap that has two faces**: a stale card (cosmetic) and a task that drops the Launcher's answers (correctness). The fold-in proposal is the *presentation* of the fix; the *substance* is (a) merge resolution values into the effective slots, consumed by both the card and approval, and (b) unify "what counts as blocking" into one predicate the card and the lifecycle share. Server-side rebuild makes both clients correct for free and turns the persisted card into a pure consent snapshot.

*Meta-inspection (H4/H5): "fold-in" and "merge" are loop terms; validated against canon — "marked-up draft" (§5) and "resolution" (§2.6) are the user's/canon vocabulary; the ✓-slot is the §5 card's restatement zone. "effective slots" is a coined term for run.slots + resolutions; flagged as load-bearing, tested in Phase 3.*

## Phase 2 — Perspective Checking

- **Technical/Logical:** the merge is a pure function `(run, resolutions) → slots`. Place it in `run_result()` so `RunResult.slots` is already effective, and have `approve` read the same effective slots (not raw `normalized_slots`). Then `build_card` needs only the resolved-set (to drop questions + mark ✓) — minimal signature change. New anchor: **`approve` must stop reading `run.normalized_slots` directly and read effective slots** (else the merge helps the card but not the task — the exact split that caused the bug).
- **Human/User (Launcher):** the tap must *feel* registered (the ✓) and the path to launch must be obvious (CTA appears). Mis-tap is the sharp edge: a Launcher who taps the wrong end-state must be able to fix it. Fold-in hides the chips, so it needs an explicit "✏️ change" on the folded line. New anchor: editability is non-optional for fold-in; without it, fold-in is *worse* than mark-in-place for correction.
- **Strategic/Long-term:** the consent record (§5.4) is dispute evidence. If the card mutates under resolutions but the persisted snapshot is the stale run-time card, then "what did the Launcher approve?" is unanswerable. Re-persisting the final folded card at approve makes the snapshot match reality. New anchor: consent-timing is a correctness requirement, not a nicety.
- **Risk/Failure:** worst cases — (a) the merge lands in the card but not in approve → the bug's evil twin: the *card* shows the answer, the *task* drops it (silent data loss, worse than today because it looks right). (b) two blocking predicates drift → CTA shows but approve 409s, or vice-versa. (c) fold-in without editability → mis-taps are unfixable, Launchers abandon. All three are *partial-implementation* failures — the fix must be all-or-nothing across card+approve+predicate.
- **Resource/Feasibility:** small. The slot path already renders filled slots; `blocking_remaining` already exists; clients already re-fetch. The work is: one merge helper, route it through `run_result`+`approve`, unify the blocking predicate, add a resolved-mark to the schema, add an edit affordance, and tests that render post-tap. ~half a day.
- **Definitional/Internal Consistency:** does fold-in contradict §5? No — §5 is *silent* on the post-resolution card; this fills the gap consistently with "the card is the marked-up draft" (answered things becoming part of the draft is the natural extension). Does it contradict the stet scope rule? No — stet folds as `unchanged` (keep original), which the rule already blesses.
- **Phase/Calibration-State:** required check — does any of this depend on calibration the project lacks? No. The behavior is deterministic; no thresholds. The only "phase" note: the real-LLM backend will populate richer `resolution_value`s, but the merge is value-agnostic, so MVP-mock and real behave identically. Safe.

## SV3 — Multi-Perspective Understanding

The decision has a **structural spine** (non-negotiable across all presentation choices) and a **presentation skin** (fold vs mark). The spine: (1) one `effective_slots(run, resolutions)` merge; (2) BOTH the card and `approve` consume it (the bug's twin must be killed); (3) ONE blocking predicate shared by card and lifecycle; (4) the consent snapshot re-persisted at approve; (5) server rebuild (clients unchanged); (6) fold-in is clarify-only. The skin: fold (move to restatement, ✓, add edit affordance) vs mark-in-place (keep in list, ✓, chips stay). Fold reads cleaner and shrinks the list but owes an editability affordance; mark-in-place is simpler and keeps correction free but clutters. Six design points are now crisp.

## Phase 3 — Ambiguity Collapse

#### A1: fold-in vs mark-in-place vs silent-removal (the presentation skin)
**Counter (strongest, for mark-in-place):** fold-in hides the chips, so changing a mis-tapped answer needs a *new* affordance you have to build and the user has to discover; mark-in-place keeps the chips right there — zero new UI, correction is obvious.
**Why the counter doesn't win outright (structural):** mark-in-place leaves every answered question in the list, so a 3-question card never visibly shrinks — the Launcher can't tell progress from noise, and the "you're almost done" signal (the WHY: conversion) is lost. Fold-in's editability cost is one tap-target on the folded line (re-open the question), which is cheap. But the counter lands a real requirement: **fold-in is only acceptable WITH an explicit edit affordance on the folded slot.**
**Confidence:** HIGH for the spine; **the skin is HIGH-for-fold-in-conditional-on-editability**, with mark-in-place a legitimate fallback if editability proves awkward on a client.
**Resolution:** **fold-in, with a mandatory "✏️ change" affordance on each folded slot.** Silent-removal is killed (no acknowledgment violates the conversion + mis-tap WHY). **Fixed:** answered slot-questions move to the restatement, ✓-marked, with an edit affordance; they leave the question zone. **Excluded:** silent removal; chip-less folding.

#### A2: where the merge lives (the structural spine's core)
**Counter:** just fix `build_card` to read resolutions — smallest diff, card works.
**Why it fails:** that fixes the *card* but not `approve` (which reads `run.normalized_slots`) — producing the bug's evil twin: the card shows the answer, the task drops it. The merge must be **upstream of both consumers**.
**Confidence:** HIGH. **Resolution:** a single helper `effective_slots(run) = run.slots ⊕ {resolved slot-values}`, surfaced on `RunResult` (via `run_result()`), consumed by `build_card` AND by `approve` (which stops reading raw `normalized_slots`). **Fixed:** one merge, two consumers. **Excluded:** card-only fixes; any path where the card and the task can disagree about slots.

#### A3: the blocking predicate (one source of truth)
**Counter:** leave `build_card.cta_locked` and `blocking_remaining` as two computations; they mostly agree.
**Why it fails:** "mostly agree" is a latent bug — once resolutions enter, the card's independent `cta_locked` (which ignores resolutions today) and `blocking_remaining` (which honors them) actively disagree; that's *exactly* the current symptom (CTA never unlocks). Two predicates for one fact is the defect.
**Confidence:** HIGH. **Resolution:** **one predicate** — `build_card`'s `cta_locked` is derived from the same resolved-aware logic as `blocking_remaining` (share a function; the card asks "are any blocking items unresolved?"). **Fixed:** card CTA and lifecycle approve-gate use one definition. **Excluded:** independent blocking computations.

#### A4: the consent snapshot timing (§5.4)
**Counter:** the run-time card is fine as the consent record; resolutions are logged separately on detection records.
**Why it fails (structural):** §5.4 says the consent record is *the card as shown*; after folding, the card shown at approval differs from the run-time card. If the snapshot is the run-time card, the dispute artifact misrepresents what was approved.
**Confidence:** HIGH. **Resolution:** **re-persist `card_payload` at approve** as the final folded card = the consent snapshot. (The run-time card may be retained for the trail, but the binding snapshot is the approve-time one.) **Fixed:** consent snapshot = approve-time folded card. **Excluded:** stale run-time card as the consent record. **Depends:** the merge (A2) — the snapshot reflects effective slots.

#### A5: resolution-kind-aware folding (not a coarse boolean)
**Counter:** mark any resolved question `resolved=true` and show its value.
**Why it's insufficient:** kinds fold differently — typed-answer/select fill a slot (✓ value); **stet** = "kept your original" (unchanged, acknowledged — no new value); **override** (I7 keep-as-one) and **action** (I5 add-filter, repair-launch, I7 launch-all) are not slot folds at all — they drive task fields or actions. A boolean can't distinguish "filled with X" from "kept original" from "chose to launch."
**Confidence:** HIGH. **Resolution:** fold by kind — typed-answer/select → slot fold with value ✓; stet → slot marked "kept as written" ✓; override/action → handled as choices/field-mutations (not restatement folds), acknowledged in their own zone. **Fixed:** the resolved-mark carries the kind. **Excluded:** a single resolved boolean.

#### A6: archetype applicability
**Counter:** apply fold-in uniformly.
**Why it fails:** transform's items are *choices* (launch all / just N / keep as one), not slot questions — "folding" a choice into a slot is nonsensical; the right behavior is to reflect the choice (e.g. show "→ launching task ①"). Decline/hold have **no answerable questions** — nothing to fold.
**Confidence:** HIGH. **Resolution:** **fold-in is clarify-archetype only.** Transform reflects the chosen option (a lighter "choice-made" acknowledgment — exact form a frontier); decline/hold unchanged. **Fixed:** archetype gate on the fold logic. **Excluded:** folding transform choices into slots; touching decline/hold.

#### A7: revise × prior resolutions
**Counter:** carry prior resolutions forward across a revise so a small edit doesn't lose answers.
**Why it's not worth it (MVP):** revise creates a new run with new detections; mapping old resolutions onto new (possibly different) questions is fuzzy and error-prone, and editing the *text* is an explicit, deliberate act the Launcher chose. Re-asking is honest.
**Confidence:** MED (revisit if Launchers complain). **Resolution:** **revise resets resolutions** (new run starts clean); document it. **Fixed:** no carry-forward at MVP. **Excluded:** speculative resolution-migration across runs.

*(Load-bearing concept test — "effective slots": proxy-vs-structural — is it a real entity or a convenience label? Real: it's the single value-store both the card and the task must read; its determination mechanism is specified (run.slots overlaid with resolution_value by slot-code). Discoverability: the merge is the named function, not implicit. User-language: the Launcher never sees "effective slots" — they see filled card lines; the term is internal. Specific-vs-pattern: the [filled heart] tap is one instance; the resolution covers all slot-questions × all kinds × clarify archetype.)*

## SV4 — Clarified Understanding

The fix is a **structural spine + a presentation skin**:

**Spine (non-negotiable):**
1. `effective_slots(run) = run.slots ⊕ resolved slot-values` — ONE merge.
2. BOTH `build_card` and `approve` consume effective slots (approve stops reading raw `normalized_slots`).
3. ONE blocking predicate shared by the card's `cta_locked` and `blocking_remaining`.
4. Consent snapshot re-persisted at approve (the folded card the Launcher approved).
5. Server rebuilds the card on every read; clients unchanged (parity + consistency free).
6. Fold-in logic gated to the **clarify** archetype.

**Skin (chosen):**
7. **Fold-in** — answered slot-questions move into the restatement, ✓-marked **with an edit affordance**, dropping from the question list; folding is **resolution-kind-aware** (typed/select → value; stet → "kept"; override/action → choices, not slot folds). Silent-removal killed; mark-in-place is the documented fallback.

No longer viable: card-only fix, two blocking predicates, stale run-time consent snapshot, silent removal, uniform-across-archetypes, coarse resolved-boolean, resolution carry-forward across revise.

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed:** the 6-point spine + fold-in-with-editability skin + kind-aware folding + clarify-only gate + revise-resets + the schema touch (a resolved-mark carrying kind+value on the restatement slot/item) + the test requirement (render the card post-resolution: ✓ present, question gone, CTA state, and a test that approve uses the resolved value).
**Eliminated:** card-only merge; independent blocking predicates; run-time-card-as-consent; silent-removal; archetype-uniform fold; boolean resolved-flag; resolution carry-forward.
**Remaining open (named, carried):** (a) exact §5 canon addendum wording (Innovation/finding); (b) transform "choice-made" acknowledgment form (frontier); (c) optional progress affordance ("2 of 3 answered"); (d) whether to retain the run-time card for an audit trail in addition to the approve snapshot.

## SV5 — Constrained Understanding

The solution space is one design away: a spec (the 6-point spine + fold-in skin) + a contained code change (merge helper through `run_result`/`approve`; resolution-aware `build_card` + unified blocking predicate; rebuild-live `_to_read`; re-persist-at-approve; a resolved-mark in the schema; an edit affordance in both clients' render) + tests that assert the *rendered card after a tap* and *approve using resolved values* + a minimal §5 canon addendum + a story #2 update. Effort ~half a day.

## Phase 5 / SV6 — Stabilized Model

**The fix is closing one store-merge gap whose two faces are a stale card and a task that drops the Launcher's answers — presented as fold-in.**

1. **`effective_slots(run)`** merges `run.slots` with resolved slot-values — the single source both the card and approval read. (Kills the bug AND its data-fidelity twin in one place.)
2. **One blocking predicate** drives both the card's CTA and the approve gate.
3. **Server rebuilds the card live** on every read; the two clients are correct for free; the persisted card becomes a pure **consent snapshot, re-written at approve** to match what was approved.
4. **Fold-in (clarify-only):** an answered slot-question moves into the restatement, ✓-marked **with an "✏️ change" affordance**, and leaves the question list; remaining questions stay; CTA unlocks at zero unresolved. Folding is **resolution-kind-aware** (typed/select fill the value; stet = "kept as written"; override/action are choices, not slot folds). Transform reflects the chosen option; decline/hold are untouched. Silent-removal is killed; mark-in-place is the documented fallback if editability proves awkward.
5. **Revise resets resolutions** (new run = clean slate); documented.
6. A minimal **§5 canon addendum** describes the post-resolution card (the marked-up-draft, extended: answered things become part of the draft).

**Delta from SV1:** SV1 was "make the tap render + fix build_card." SV6 found the *real* gap is a store-merge whose silent twin corrupts the launched task (the dangerous part SV1 missed), promoted the structural spine above the cosmetic fold-vs-mark question, made the merge serve BOTH card and approve (killing the evil twin), unified the blocking predicate, fixed the consent-snapshot timing, made folding resolution-kind-aware, gated it to clarify, and surfaced editability as fold-in's mandatory tax.

**Ambiguity ledger:** 7 collapsed (6 HIGH, 1 MED: revise-reset) · OPEN carried: §5 addendum wording, transform choice-ack form, progress affordance, audit-trail retention.

## Saturation Telemetry

- Perspective saturation: reached — Resource and Definitional confirmed rather than added new anchor types; Risk added the decisive "evil twin" failure mode; Phase/Calibration confirmed determinism (no calibration dependence).
- Ambiguity ratio: 7/7 collapsed; 4 OPEN explicitly carried.
- SV delta: substantial (render-tweak → store-merge correctness fix with a spine/skin split).
- Anchor diversity: all five types; seven perspectives; sources span the live code, canon, and the design space.
- Failure modes scanned: Status Quo (the current code isn't defended — its omission is named as the shared root of two bugs), Premature Stabilization (3 perspectives produced surprises: the evil twin, editability-as-tax, consent-timing), Anchor Dominance (the fold-in proposal did NOT dominate — it was demoted to "skin" and conditioned on editability; the spine outranks it), Clean Resolution Trap (A1's counter for mark-in-place was stated and given a real concession — editability requirement — not dismissed), Perspective Blindness (the uncomfortable Risk perspective surfaced the partial-implementation failure that's worse than the status quo), Self-Reference (n/a — target is a product behavior).
