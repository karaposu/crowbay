---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: Dispute model (R6) — the meaning layer

## Question

Crowdjump is a Telegram marketplace where task-posters ("Launchers") pay verified humans ("Jumpers") in crypto/points for digital tasks, proven by a screen recording. When a payment goes wrong — the work was bad but got approved, or good work got rejected — someone needs to be able to "give the money back." That capability is the **dispute**.

An earlier inquiry "resolved" the dispute as: *the operator directs a balanced transfer — picks a loss-bearer ∈ {system, jumper, launcher} and a beneficiary ∈ {jumper, launcher}; the money moves between them; the ledger is never edited.* And a structural inquiry settled the *mechanics* of doing that safely. But the **meaning** underneath was never pinned down — what a dispute actually IS, when it can happen, and what those loss-bearer/beneficiary choices really mean.

This inquiry answers that, at the **meaning layer**: what is a dispute, what is its lifecycle, what do the cells mean, and how does it sit on the platform's money invariants — settling the *concept* so the eventual build (deferred until there are real disputes) isn't built wrong. The mechanics (the schema, the ledger entries) are already settled and out of scope; the build is deferred; the goal is the concept, with the genuine policy choices left as flags.

## Finding Summary

- **A dispute is a claim, not a transfer.** It is *a claim that one jump's outcome was wrong, plus a requested money correction* — attached to the **jump** (the thing that settles and gets ruled), not the task. The "operator-directed transfer" the earlier resolution described is only what happens at the *end* of one kind of dispute.

- **The dispute's difficulty lives in the money-state, not the operator's intent — this is the model's spine.** Whether resolving is trivial or hard depends entirely on whether the money has already left escrow:
  - **Money still HELD** (the task's `auto_release` is off, or the verdict hasn't fired): resolving just steers the still-held escrow the other way — pay the jumper or refund the launcher. This reuses machinery already built (`release_jump` / `close_out`); it needs no clawback, no platform account, no new ledger types. In this case a "dispute" is really just **re-ruling the verdict before the money leaves.**
  - **Money already PAID:** the share is gone from escrow, so making someone whole requires a **new compensating ledger event** (the balanced reversal pair + a platform "system" account) — the genuinely hard case.
  The operator's intent ("make the launcher whole") is identical in both; only the mechanism differs. So the system routes by money-state — the operator never has to know which case they're in.

- **Holding money is therefore the dispute model's biggest lever.** The just-built `auto_release` flag, set to "hold," keeps disputes in the cheap "re-verdict" regime. (A *timed* hold-then-release window — like a card chargeback window — is a natural future addition, but it is NOT the current flag, which is a simple on/off, not a timer.)

- **Who funds a correction tracks who was at fault — and there are three outcomes, not two.** A dispute resolves to one of: **rejected** (the claim is frivolous or unfounded → no money moves); **the system absorbs it** (the *default* — a wrong verdict is the platform's own error, so the platform makes the wronged party whole and does not punish the jumper); or **clawed back from the jumper, capped at their balance** (only when the jumper committed fraud, e.g. faked the proof).

- **The "loss-bearer × beneficiary" grid is not a free 3×2.** Its meaning is *(who is made whole) × (who funds the make-whole)*; "pay yourself" cells are nonsense, and the *available* cells depend on the money-state. In particular, once money is paid and spent, the jumper has nothing to claw back — and because the ledger has no concept of debt (a negative balance), the only fully-fundable loss-bearer for already-spent money is **the system**.

- **A jump is settled exactly once and is still reversible — by separation, not by editing.** The original settlement is never touched; a dispute appends a *separate* counter-event. So a jump's full history is "one settlement + any number of dispute events." A platform-absorbed loss draws down the platform's reserve, which the (already-built) solvency view shows — making dispute frequency a live signal of verdict quality.

- **Nothing is built or should be built now.** There are no disputes at the current points-only stage. The deliverable is the settled concept; the build stays deferred. The model's value is precisely that it names the two things a naive build would get wrong: forcing the heavy "reversal" machinery onto money that's merely held, and trying to claw back into a debt the ledger can't represent.

## Finding

### 1. Why this inquiry exists

A marketplace that moves money needs a way to undo a wrong payment. Crowdjump had a one-line answer — "the operator picks who loses and who gains, and the system moves the money" — and a settled design for the *mechanics* of moving it safely. What it lacked was the meaning in between: what a dispute *is*, when it can be raised, and what the operator's choices actually mean. Without that, the eventual build risks being built around the wrong shape. This inquiry fixes the concept. (It does not build anything — there are no disputes yet at the points-only stage; the build is deliberately deferred.)

A note on method: the model is grounded in the real code throughout — the just-built hold/release flag, the settlement engine's exactly-once guarantee, the ledger's lack of any debt concept, the solvency view, and the half-built remnant of a dispute (a `DISPUTED` task status with nothing behind it). Where the model says "a plain build gets this wrong," it points at a specific mechanism.

### 2. The essence: a claim about a jump

A dispute is **a claim that a jump's outcome was wrong, together with a requested money correction.** It attaches to the **jump** — the unit that settles, that a verdict rules, and whose outcome can be "wrong." (A task has many jumps that settle independently; "this task is disputed" is at best a roll-up meaning "one of its jumps is disputed," not the dispute's real home. The stray `DISPUTED` task status in the code is that roll-up, or simply vestigial.)

Two things follow. First, the dispute is primarily a *claim*, not a *transfer* — the transfer is only how a *valid* claim ends. Second, **who was at fault is separate from who funds the correction.** The operator decides who bears the loss as a matter of policy, not as a mechanical read-off from who erred — which is what makes the loss-bearer a real choice rather than a calculation.

### 3. The center: two regimes, routed by the money-state

This is the load-bearing insight. A dispute is *one* concept, but resolving it takes one of two shapes, decided by whether the money has already left escrow:

- **DEFLECT — the money is still held.** When the jump's share is still sitting in the task's escrow (because the task holds rather than auto-pays, or because the verdict hasn't fired yet), resolving a dispute just steers that still-held money the other way: pay the jumper, or refund the launcher. This reuses capabilities that already exist in the code (the release and close-out paths); it needs no clawback, no platform account, and no new ledger entry types. Conceptually, this is barely a "dispute" at all — it's **re-ruling the verdict before the money leaves.**

- **REVERSE — the money is already paid.** Once the share has been drawn out of escrow, there is nothing left to steer. Making someone whole now requires a *new* compensating event — a balanced pair of ledger entries that nets to zero, funded through a platform "system" account. This is the genuinely hard case (and the one the settled mechanics were designed for).

The crucial part: the operator's *intent* is the same in both regimes ("this outcome was wrong; make the right party whole"). Only the *mechanism* differs, and the difference is decided by a fact the system already knows — has this jump's share been paid out yet? So the system routes the dispute to the right regime automatically; the operator never has to classify it. A model that splits "dispute" by operator intent would be incoherent (the intent doesn't vary); splitting by money-state is the only axis that works.

This reframes the original "operator-directed transfer" description: that description was really only the REVERSE regime — it silently assumed the hard case and hid the cheap one.

### 4. The fault model: three outcomes, not two

Who funds a correction should track who was at fault — and the fault landscape has **three** outcomes, where the original two-cell framing had only the two that move money:

- **Rejected.** The claim is frivolous or unfounded (for example, a launcher disputing good work to get their money back). The right outcome is that **no money moves** — the dispute is rejected. This is the prior gate the two-cell framing omitted entirely: not every dispute is valid.
- **The system absorbs it (the default).** The most common real case is that the *operator* made a wrong verdict — which is the *platform's* own error. So by default the platform makes the wronged party whole and does **not** pull from the jumper. (Concretely: if a jumper was wrongly paid for bad work, the launcher is made whole from the system account, and the jumper keeps the wrongly-paid share. That the jumper keeps it is a deliberate cost — it is the price of the platform owning its own verdict, rather than punishing a jumper for the operator's mistake.)
- **Clawed back from the jumper, capped at their balance.** Only when the *jumper* was at fault — they defrauded the verdict with a faked proof — does the loss fall on them. And it is capped at whatever balance they still have, because the ledger has no way to represent a debt (see §5).

So the default is "never pull from the jumper"; clawing back is the exception, and it requires a fraud finding. A useful consequence: because system-absorbed losses draw down the platform's reserve (which the solvency view already shows), **the rate of dispute-absorption becomes a live signal of verdict quality** — bad verdicts visibly cost the platform money. That is a healthy feedback loop, and it is why the platform should *see* the bleed (surface it) rather than hard-block corrections at a solvency floor.

### 5. The cells: who-funds × who-receives, conditioned by the money-state

The "loss-bearer × beneficiary" choice is not a free grid of every combination. Its meaning is **(beneficiary = who is made whole) × (loss-bearer = who funds it)**, so "pay yourself" combinations are nonsense and drop out. More importantly, the *available* combinations depend on the money-state:

- money **held** → steer it between launcher and jumper (a re-verdict); the system isn't involved.
- money **paid, jumper still has the balance** → either claw back from the jumper (fraud) or have the system absorb it.
- money **paid and spent** → **only the system can fully fund it.** The jumper has nothing to take, and because a balance is a plain running total with no debt concept, a clawback cannot drive it negative. So for already-spent money the operator's only fully-fundable choice is "the system absorbs."

This is why the "cap at the jumper's balance, system covers the rest" rule isn't a preference — it's forced by the ledger. (Allowing a real debt — a negative balance the jumper repays later — is a possible future direction, but it would require inventing a whole new ledger concept for a case that can't even occur yet.)

The *amount* of a dispute is taken to be the full jump share at launch (the share is the engine's natural unit); partial corrections (for half-done work) are a clean future addition, left as a flag.

### 6. The lifecycle and the invariants

A dispute is a **side-object on a jump**: it has states *open → resolved* (with the chosen outcome) or *rejected* (no money moves). An already-settled jump can carry an open dispute — that is exactly what the REVERSE regime is for.

It sits on the platform's money invariants cleanly, by **separation**:

- A jump still **settles exactly once** — the original settlement is keyed to the jump and never duplicated. A dispute is a **separate** event with its own key. So "settled exactly once" and "reversible" coexist without conflict: the settlement is never edited; the dispute *appends* a compensating event. A jump's full story is "one settlement plus any number of dispute events." (Modeling a dispute as a mutable flip of the original settlement would *be* the edit the platform's append-only rule forbids — and would collide with the exactly-once key.)
- A system-absorbed loss draws down the platform's reserve, which the solvency view surfaces. The model leans toward letting the platform absorb (and *see* the result) rather than hard-blocking a legitimate make-whole at a solvency floor.

### 7. `auto_release` as the lever

Because the whole hard half of disputes only exists once money is *paid*, the control that keeps money *held* is the dispute model's most powerful lever. That control is the just-built `auto_release` flag: a task set to "hold" keeps its jumps' money in escrow, so any correction stays in the cheap re-verdict regime.

Two honest distinctions. The **meaning** — "holding money keeps disputes cheap" — is true *now*, with the flag as built (a simple on/off that means "the operator releases manually"). A **timed dispute window** — hold automatically for a set period after the verdict, then release — is a natural, chargeback-style future addition, but it is a *graduation*: it needs a duration and a scheduler, which the current on/off flag does not have. The model uses the lever; it does not pretend a timer exists.

## Inherited Commitments Re-test

This inquiry's framing declared a Synthesis Trigger — it re-tests commitments from three prior outputs plus the built code.

- **Commitment:** a dispute reuses the settlement engine's safety *patterns* (an exactly-once key on its own `dispute_id`, append-only compensating rows) + a globally-balanced reversal pair + the reserved system account, and must NOT reuse the per-task escrow-hold draw.
  **Source:** `devdocs/inquiries/2026-06-21_11-49__admin-dashboard-structural-surface/finding.md` (the dispute mechanics).
  **Re-test status:** RE-TESTED — commitment confirmed but frame revised. **Evidence:** the mechanics hold exactly — and this inquiry explains *why* they're shaped that way (the REVERSE regime is the only one that needs them; held money reuses the existing release/close-out paths). The frame revision is to the *loss-allocation semantics* the structural finding expressed as a plain "loss-bearer × beneficiary" grid: this inquiry sharpens that into a **three-outcome** decision (reject / system-absorbs-by-default / claw-capped), **regime-conditioned** cells (the money-state limits the choices), and **jump-attachment** (key the dispute to the jump). These should propagate back to the structural design (see Next Actions).

- **Commitment:** anti-god-mode — every money action is a new ledger event, never an edit; a reversal is a compensating entry.
  **Source:** `devdocs/inquiries/2026-06-20_23-09__admin-dashboard-meaning/finding.md`.
  **Re-test status:** RE-TESTED — commitment confirmed. **Evidence:** the model places the dispute as a *separate* appended event (the "one settlement + N dispute events" structure), which is exactly the append-not-edit rule; modeling a dispute as a mutable status flip was explicitly rejected as the forbidden edit.

- **Commitment:** the dispute / reverse authority belongs to the operator (a money authority).
  **Source:** `devdocs/inquiries/2026-06-21_10-40__administrative-roles/finding.md`.
  **Re-test status:** RE-TESTED — commitment confirmed. **Evidence:** the lifecycle keeps the operator as the resolver (and, at launch, the opener) — the "who opens" question is preserved as a policy leaf precisely because operator-only is the launch default; party-initiated intake is a graduation.

- **Commitment:** the built money-loop reality — `auto_release` (held vs paid), the exactly-once settlement, `close_out`/`release_jump`, the solvency reserve, and the ledger's lack of any debt/negative-balance concept.
  **Source:** the shipped code.
  **Re-test status:** RE-TESTED — commitment confirmed. **Evidence:** read firsthand. The held-vs-paid distinction is the model's spine; the no-debt reality forces cap-at-balance; the solvency reserve is what a system-absorbed loss draws down. The one correction to an earlier framing: `auto_release` is a *bool*, not a timer — so "dispute window" is a future graduation, not the existing flag.

## Next Actions

### MUST
- **What:** Confirm the five preserved policy decisions with the user before any dispute build consumes them — who opens a dispute (operator-only at launch vs party-initiated); the dispute window (manual hold now vs a timed window later); full vs partial amount (full at launch); cap-at-balance vs allow-debt for the empty jumper (cap at launch); and the insolvency floor (surface vs hard-block).
  **Who:** the user (product/policy decisions).
  **Gate:** ready now — observable: the model resolved each toward a launch-lean but preserved them as genuine choices.
  **Why:** the deferred build inherits these; the sharpest is the fault default (confirm the platform is willing to absorb its own verdict errors by default — the cost of owning the verdict).

### COULD
- **What:** Reconcile this meaning back into the structural dispute design — add an addendum to `devdocs/inquiries/2026-06-21_11-49__admin-dashboard-structural-surface/finding.md` noting that the dispute is jump-attached, the cells are regime-conditioned, and the loss-allocation is the three-outcome fault model (reject / system-absorbs-default / claw-capped), so the deferred build implements the right shape.
  **Who:** a short documentation pass (the way the meaning finding was updated earlier).
  **Gate:** condition-bound — before the REVERSE dispute surface is built.
  **Why:** the structural finding settled the mechanics but predates this concept; the loss-allocation semantics need to match.
  **Depends-on:** MUST item "confirm the policy decisions" — the fault default and cap rule should be ratified before they're stamped into the structural design.
- **What:** Build the DEFLECT re-verdict capability — let the operator re-rule a *held* jump (reuses the release/close-out paths), with no dispute object.
  **Who:** a small backend pass.
  **Gate:** condition-bound — when the user wants held-jump error-correction (it has standalone value beyond disputes) and held tasks exist in practice.
  **Why:** it's the cheap half of the model, near-buildable now, and useful on its own ("I mis-ruled; fix it before the money leaves").

### DEFERRED
- **What:** Build the REVERSE dispute surface — the `Dispute` object, the reversal ledger types + the system account, and the operator resolve-action implementing the three-outcome decision (as a two-step "valid? then who funds it," not a flat grid).
  **Gate:** revival — when real money (crypto) is near, or the first dispute is imminent.
  **Why (if revived):** it is the genuinely hard money mutation; the mechanics are designed, and this finding gives them the right loss-allocation meaning.
- **What:** Develop the timed dispute-window graduation (auto-release a held payout after a configurable dispute period) and/or party-initiated dispute intake (a filed-claim record + who-opens policy).
  **Gate:** revival — with real money (where a standard dispute window matters) / when parties self-serve disputes.
  **Why (if revived):** turns the manual-hold lever into an automatic chargeback-style window; gives self-served claims a record.

## Reasoning

The model is the surviving answer after the inquiry's critique tested it against the real code and the solo-founder reality.

**What survived cleanly.** The money-state router survived its strongest objection — "this over-elaborates 'give the money back.'" It survived because the split is forced by the code, not by elegance: a held share is steered with built machinery, a paid share needs a new compensating event, and the operator's intent is identical across both — so routing on money-state is the only coherent axis. This is also exactly what a naive build gets wrong (forcing the heavy reversal machinery onto money that's merely held). The "one settlement + N dispute events" placement survived as the only shape consistent with the append-only, exactly-once ledger.

**What was refined.** Two claims were correct but imprecise and got sharpened. The fault model was refined from a two-cell default into a **three-outcome** decision — the original "system or jumper" framing silently omitted the *reject* outcome (a frivolous dispute should move no money) and silently assumed every dispute valid; the refinement also names that the jumper keeps wrongly-paid money under the system-absorbs default, and that this makes verdict quality a solvency signal. The `auto_release`-as-window claim was refined to separate the **meaning** (holding keeps disputes cheap — true now) from a **timed window** (a real future addition that the current on/off flag is not) — so the model doesn't imply a timer exists.

**What was killed.** Four alternatives died. Collapsing the two regimes into one "always reverse" was killed because it forces the reversal machinery (and its ledger-sign hazard) onto held money that needs none. "Always claw back from the jumper" was killed because most reversals are the platform's own verdict error, so it punishes the jumper for the operator's mistake (and hits the no-debt wall). The free 3×2 grid was killed because it offers mechanically-impossible cells (clawing back from an empty balance). And modeling a dispute as a mutable PAID→REVERSED flip was killed as the exact edit the append-only rule forbids.

## Open Questions

### Blocked
- The dispute **build** cannot sensibly proceed until there are real disputes (real money, or a first dispute imminent). It is deferred with explicit revival gates. This inquiry settles the concept so that when the build revives, it implements the right shape.

### Refinement Triggers
- **The timed dispute window** re-opens when real money arrives and a standard hold-then-auto-release window becomes worth building (it needs a duration + scheduler the current flag lacks).
- **Party-initiated dispute intake** re-opens when launchers/jumpers should be able to file disputes themselves — at which point a filed-claim record is needed even for held disputes, plus a who-opens policy and evidence handling.
- **Allow-debt (a negative balance)** re-opens only if the platform decides clawing back beyond a jumper's balance is worth a new ledger concept — not expected at launch.

### Research Frontiers
- **Verdict-quality as a priced signal.** The model makes system-absorbed disputes draw down the reserve, so dispute frequency prices verdict quality. Turning that into an actual monitoring/feedback mechanism (and, later, an input to the AI verdict criterion that replaces the human operator) is a real direction beyond this inquiry.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
R6 — the DISPUTE MODEL (G2), MEANING layer. We just built G1 (Task.auto_release /
configurable release). The dispute was "resolved" as: operator-directed transfer —
loss-bearer ∈ {system, jumper, launcher} × beneficiary ∈ {jumper, launcher}; a
balanced compensating transfer, never an edit. But the MEANING is under-specified.
Resolve the dispute model's meaning — dive deep into the meaning gaps.
```

(The full framing — the six starting-substrate gaps, the meaning-vs-structural boundary, and the code to ground in — is preserved in `articulate_simple.md`'s User Input.)

</details>
