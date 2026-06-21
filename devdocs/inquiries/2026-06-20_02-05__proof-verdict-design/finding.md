---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: The Proof Verdict — design

## Question

From the user: *"lets dive deep into [the proof verdict] and discuss how it should be and how it shouldn't be and how it should be flexible to handle user's dynamic tasks."*

**Crowdjump** is a Telegram marketplace where task-posters ("Launchers") pay people ("Jumpers") for small digital tasks, proven by screen-recording. The **proof verdict** is the money-loop step where, after a Jumper submits a recording, someone rules **pass or fail**, and that ruling moves the money (pay the Jumper or refund the Launcher). It is not built yet. It is distinct from *attribute verification* (the just-built identity/KYC pipeline — who you are) and from *approve_jump* (the Launcher picking which Jumper does the task). The hard question the user names: tasks are **dynamic and arbitrary** (a Launcher can post anything — like a post, sign up, test an app, leave a review), so how does the verdict judge "was *this* task done?" across an open-ended space — and stay flexible?

This inquiry is a **design deep-dive**: how the proof verdict should work, how it shouldn't, and how it stays flexible.

## Finding Summary

- **The reframe that dissolves the hard problem: the verdict does NOT figure out "was this done?" at judging time. It checks the recording against a "definition of done" that was already captured and *frozen* when the task was posted.** That definition-of-done is not new — it's the project's own task definition (the "observable completion criterion" plus the "verifiable-in-principle" gate), which the task-clarifier captures at post-time.

- **So the design relocates the hard problem from judging-time to posting-time.** Instead of an operator squinting at a recording trying to decide what "done" should mean, the system decides what "done" means *before the work happens* — and either rejects the task (if it can't be made checkable) or pins down an observable bar. This is cheaper (you fail or fix a bad task before anyone spends effort) and fairer (the Jumper knows the exact bar before they start).

- **Two things that are usually confused must be kept separate: the *basis* (what the verdict checks against) and the *authority* (who does the checking).** The basis is settled — the frozen observable criterion. The authority is the genuinely open choice — and it's a *swappable role*: an operator at launch, an AI-assisted operator later, with the Launcher's view as an input and a dispute path as backstop. The basis being fixed is exactly what lets the authority be swapped without a redesign.

- **Flexibility for dynamic tasks comes from the *chain*, not from a clever verdict.** The criterion is per-task *data* (filled by the general clarifier), the judge is *general* (a human, or an LLM, that can read any criterion against any recording), and a "verification-capability envelope" bounds which tasks are accepted to what's judgeable today. There is never per-task verdict code.

- **The criterion's *form* should grow over time.** At launch: an explicit, observable, frozen criterion statement. The graduation: a structured **checklist** of observable items (which buys consistency between judges and eventual machine-checking). A *vague prose* criterion is itself an anti-pattern — it's what forces operators to guess.

- **How it should NOT be (the anti-patterns):** re-deriving "done" at verdict-time; hard-coding logic per task type; letting either party be the sole judge; AI auto-approving with no audit or recourse; operators guessing with no frozen criterion; accepting tasks that can't be verified in principle; a vague prose criterion; and shipping with no dispute path.

- **The one honest dependency to keep in view: this design relocates the hard problem — it does not delete it.** The whole verdict's quality is capped by how well the clarifier can turn an arbitrary task into a good observable criterion. That makes "build the clarifier well" more important, not less.

## Finding

### Why this matters, and the trap to avoid

The proof verdict moves money based on a yes/no ruling, so getting it wrong is expensive in both directions: pay for undone work, or withhold pay for honest work — either one poisons the marketplace. And because Launchers post arbitrary tasks, the obvious design instinct is "we need a really smart, flexible verdict that can understand any task." **That instinct is the trap.** A verdict that tries to understand an arbitrary task *at judging time* has no fixed bar — so two judges disagree, and the Jumper never knew exactly what would pass. That is the road to constant disputes.

### The reframe: check against a frozen criterion, don't judge from scratch

The escape is to notice that Crowdjump already has a definition of what "done" means for a task — it just lives upstream, at posting time. The project's task definition (from the earlier "task meta-definition" work) says every task must be **verifiable-in-principle** (a hard gate — a task that can't be checked is rejected at post) and must have an **observable completion criterion** (the "[until observable end-state]" part of the task's normal form). The **clarifier** — the task-consumer assistant that already structures a posted task — is what captures this.

So the verdict's job is not "decide whether this arbitrary task was done." It is: **check whether the recording shows the observable end-state that was pinned down and frozen when the task was posted.** The judge checks against a fixed bar, not a bar they invent on the spot.

This single move **relocates the hard problem from verdict-time to post-time**. Judging an arbitrary task is genuinely hard — but it's far better to do that hard work *before* anyone does the task (where the outcome is "clarify the task" or "reject the task," both cheap) than *after* (where the outcome is an argument over money). The verifiable-in-principle gate is what makes the relocation safe: a task that truly can't be reduced to an observable bar is turned away at the door, before effort or money is spent.

### The two axes everyone conflates: basis vs authority

The cleanest way to think about the verdict is as two **separate, orthogonal** questions:

- **The basis — what is it judged against?** This is the **frozen observable criterion**. It is *settled*. It's what makes the verdict fair (the bar was known before the work) and consistent (any two judges check the same thing).

- **The authority — who does the checking?** This is the **open** question, and it should be designed as a *pluggable role* over the fixed basis. At launch, the authority should be a neutral **operator** (the same model the just-built attribute-extraction uses, and it can reuse that same operator-permission plumbing). The Launcher's opinion is an *input* (they can signal "satisfied" or "I dispute"), but the Launcher can **never be the sole judge** — they are structurally tempted to refuse and keep their money. (The mirror failure — the Jumper judging themselves — over-pays. Neither self-interested party can be the sole authority.)

Because the basis is fixed, the authority can later be **swapped without a redesign**: operator → AI-assisted-operator → (eventually, for low-stakes) more automation, with a dispute path as the backstop throughout.

### How it stays flexible for dynamic tasks

Flexibility does **not** come from making the verdict smart or writing logic per task type. It comes from three properties of the chain:

1. **The criterion is per-task data, not code.** Each task carries its own observable criterion (a field on the task), filled by the *general* clarifier. Adding a new kind of task adds data, not code.

2. **The judge is general.** A human can read any criterion against any recording; so can an LLM. (Usefully, the clarifier is already a "general LLM over any task" at post-time — the AI verdict is simply its mirror at proof-time.)

3. **A capability envelope bounds what's accepted.** "What can we actually verify today?" is a deliberate, versioned boundary. The post-time gate only admits tasks judgeable by the current envelope, and the envelope widens as the judge gets stronger (manual → AI). This is the honest flexibility dial — it grows on purpose, rather than pretending the verdict can handle everything.

### The criterion's form should ladder up

There is a real choice about *how* the frozen criterion is written:

- **Launch form:** an explicit, observable, frozen **statement** the Jumper sees ("the recording must show X navigated-to and Y done, with Z confirmation visible").
- **Graduation:** a structured **checklist** of observable items. The checklist is the stronger form — every judge checks the same boxes (consistency), each box can carry its own proof type, and some boxes can eventually be machine-checked. It also scales to multi-step tasks (one box per step). The checklist reuses the exact pattern the attribute-extraction pipeline already uses (a general operator filling a per-item guided form).

The thing to avoid in both forms is a **vague prose criterion** — it's not really a frozen bar at all, and it pushes the judge straight back into guessing.

### How it should NOT be — the anti-patterns

Each of these is the negation of something above:

- **Re-deriving "done" at verdict-time** (no frozen criterion) → the Jumper never knew the bar; judges disagree.
- **Hard-coding verdict logic per task type** → doesn't scale to arbitrary tasks; re-introduces the rigidity the design avoids.
- **Letting either party be the sole judge** → the Launcher refuses honest work, or the Jumper passes themselves.
- **AI auto-approving with no audit or recourse** → silent wrong payouts.
- **Operators guessing with no frozen criterion** → inconsistency, unfairness.
- **Accepting tasks that aren't verifiable-in-principle** → unjudgeable proofs land at verdict-time, with money already committed.
- **A vague prose criterion** → a frozen bar in name only.
- **No dispute path** → no recourse for a wrongly-rejected Jumper or a wrongly-charged Launcher.

### The honest dependency

The design's one load-bearing dependency, stated plainly: **it relocates the hard problem to the clarifier; it does not delete it.** The whole verdict's quality is capped by how well the clarifier can turn an arbitrary posted task into a good observable criterion. That is the right place for the hard problem to live (before the work, where failure is cheap) — but it means the clarifier's criterion-generation is the thing to get right and to *test against a real spread of tasks* before over-investing in the verdict downstream.

## Next Actions

### MUST

- **What:** Extend the clarifier to **produce and freeze an explicit observable completion criterion** for each task (today it detects a *missing* criterion but doesn't emit a frozen one), stored as a first-class `acceptance_spec` field on the task, distinct from the free-text description and shown to the Jumper.
  - **Who:** backend + the clarifier.
  - **Gate:** the foundation — the verdict has nothing to check against without it.
  - **Why:** it is the basis of the whole verdict and the load-bearing dependency; the verdict's quality is capped here.

- **What:** Build the **verdict function** — `(recording, frozen_criterion) → pass/fail + a reason that cites the criterion` — kept **authority-agnostic** (the same function whether an operator, an AI, or a hybrid runs it).
  - **Who:** backend.
  - **Gate:** after the criterion field exists.
  - **Why:** the authority-independence is exactly what keeps the basis and the authority orthogonal, which is what makes the judge swappable.

- **What:** Build the **launch authority** — a neutral **operator verdict console** that shows the recording against the `acceptance_spec` and emits pass/fail, with the Launcher's view as an input and a dispute path as backstop. Wire the verdict to fire settlement.
  - **Who:** backend (reuse the attribute-extraction operator pattern + the money-loop's settlement engine).
  - **Gate:** after the verdict function.
  - **Why:** it closes the loop (verdict → money) with a neutral judge — never a sole self-interested party.

### COULD

- **What:** Grow the criterion from a frozen *statement* to a structured **checklist** of observable items.
  - **Who:** the clarifier.
  - **Gate:** when consistency between judges or machine-checking becomes worth the formalism.
  - **Why:** consistency, per-item proof, and multi-step scaling.
  - **Depends-on:** MUST item "extend the clarifier to emit a frozen criterion." GATED — the statement form ships first.

- **What:** Add **AI-drafts-the-verdict / human-confirms** for leverage, with guards against automation bias (the AI flags its low-confidence items for mandatory human re-check, plus a spot-audit of the rest).
  - **Who:** backend + the verdict's LLM.
  - **Gate:** after the verdict function + (ideally) the checklist form.
  - **Why:** AI leverage with no auto-approve risk; full automation later becomes a *measured-confidence-threshold* change, not a redesign.
  - **Depends-on:** MUST item "build the verdict function." GATED.

### DEFERRED

- **What:** Per-task **proof modality** (a checklist item satisfied by a URL, a confirmation, or an API signal — not always a recording).
  - **Gate:** revived when a task class clearly has stronger/cheaper checkable evidence than video.
  - **Why (if revived):** some items become directly checkable — but each modality (URL deletion, faking, third-party terms-of-service) has its own failure modes; video stays the safe default.

- **What:** A genuinely **independent appeal** (a neutral different from the first judge).
  - **Gate:** revived when a second neutral operator exists.
  - **Why (if revived):** at launch with one operator, the "appeal" is the same person; until then, the dispute re-checks against the *same frozen bar* (which still reduces arbitrariness).

## Reasoning

The design's spine survived adversarial critique; the corrections sharpened it rather than replacing it:

- **The "relocate to post-time" core SURVIVED at high confidence.** The strongest objection — that some genuinely-dynamic tasks resist reduction to an observable bar — is answered by the *verifiable-in-principle gate*: such a task is rejected at post, before any work, which is the correct (cheap) failure. The design converts an expensive after-the-fact dispute into a cheap before-the-fact clarify-or-reject.

- **The acceptance-checklist was REFINED, not adopted wholesale.** Two corrections: it is the clarifier's *new* load-bearing work (not a free consumption of an existing capability), and it should be *right-sized* — an observable frozen statement at launch, the full structured checklist as a graduation. A rigid multi-field schema would over-engineer a manual launch; vague prose would under-build it.

- **AI-drafts-the-verdict SURVIVED with a caveat:** "human confirms" can decay into automation bias (rubber-stamping the AI). It only de-risks auto-approve if the human step is genuine — low-confidence items flagged for re-check, plus spot-audits.

- **The dispute-as-appeal SURVIVED but was made honest:** at launch there's one operator, so the "appeal" is not independent. The launch-honest form is a re-check against the same frozen criterion; true independent appeal is a graduation.

- **The load-bearing dependency was named, not hidden:** the verdict's quality is capped by the clarifier's criterion-generation, and that should be validated against a real spread of tasks before over-investing downstream.

## Open Questions

### Blocked
- The verdict cannot be built ahead of the clarifier emitting a frozen criterion — the whole basis depends on it.

### Research Frontiers
- **Can the clarifier reliably reduce a representative spread of real dynamic tasks to good observable criteria?** This is the relocate-not-solve crux. It is testable only once the clarifier's criterion-generation runs against real tasks; it should be validated before heavy investment in the downstream verdict.

### Refinement Triggers
- If the clarifier's criterion quality proves weak for a class of tasks, that class either tightens the verifiable-in-principle gate (rejected) or forces the checklist form earlier — re-open the criterion-form ladder.
- The authority progression (operator → AI-assisted → more automation) re-opens as the verification-capability envelope and real AI-vs-human agreement data grow.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
2. "Verification" is two different things — and you built the other one. Attribute verification (who you are — built) vs the proof verdict (did you do the task → moves money — not built). The recent burst was the first; the loop needs the second. (approve_jump is neither — that's the Launcher picking a Jumper.)

lets dive deep into this and discuss how it should be and how it shouldnt be and how it should be flexibale to handnle user's dynamic tasks
```

</details>
