---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: Crowdjump Progress / Gaps / Priorities

## Question

From the user: *"i want you to consume what is done so far, and understand the progress, and point out any meaningful gaps, priorities."*

A whole-project review of **Crowdjump** — the Telegram peer-to-peer marketplace where task-posters ("Launchers") pay verified people ("Jumpers") in crypto for small digital tasks, proven by screen-recording. The ask has two output shapes: a **gaps** list (what's missing) and a **priorities** ranking (what to do next, in what order). The review was asked to span three lenses — launch-readiness, vision-completeness, and correctness — and to ground everything in the actual committed code, not assumptions.

## Finding Summary

- **The product's core — the money loop — is the largest gap, and it has barely moved.** The "money loop" is the end-to-end path that makes Crowdjump a marketplace: post a task → fund it → someone does it → they submit proof → the proof is judged pass/fail → money settles. Only **Step 1** of that loop (a settlement on/off switch + a points ledger) is built, and it is switched **off**. The funding, the proof-verdict, the settlement engine, the state machine, and the end-to-end pilot are all **absent from the code**.

- **The recent burst of work built something valuable but off the launch-critical path.** The last three commits built the **attribute-verification pipeline** (Proof Uploading R1/R2/R3) — uploading an ID + selfie and having an operator extract verified attributes (age/gender/location) that the matching engine filters on. This is real, careful work, but it is **not** the money loop, and a minimal money loop does not need it.

- **A crucial disambiguation: "verification" means two different things here.** One is **attribute verification** (who you are — built). The other is the **proof verdict** (did you actually do the task — *not* built). They share a word but sit on different paths. The money loop needs the second one.

- **"Built" is not the same as "launchable."** Four subsystems are built but switched off (the settlement spine, the task-recording upload, the task-quality assistant), and the Telegram gateway has never been booted for real. **The whole loop has never run end-to-end, even once.**

- **The single best leverage point: prove the settlement engine FIRST, before the recording pipe.** The hardest, most correctness-critical piece (paying exactly once, never twice) can be built and proven against a *stub* verdict — an operator simply clicking "approve" — with no gateway and no real recording. This de-risks the scariest piece early and moves the flaky external dependency (the gateway) off the critical path.

- **The priority recommendation is real but conditional on one decision only you can make.** The gap-diagnosis is hard fact. The *prescription* ("do the money loop next") holds only if your near-term goal is a launchable loop. Your recent choices read as "build trust depth first." **Which is it?** That single answer reorders everything below it.

- **Two things to NOT do:** don't ship "auto-release the money unless someone disputes" as the launch default (it is a fraud surface and assumes a dispute system that doesn't exist), and don't let "the settlement is proven" be mistaken for "the loop is proven" (the proof→verdict integration is still owed).

## Finding

### Why we're even reviewing this

Crowdjump's endgoal — stated in the project's own roadmap (`devdocs/inquiries/2026-06-19_13-19__launchable-mvp-next-10-steps/finding.md`) — is a **launchable MVP**, defined as the smallest end-to-end *money loop*: a task is posted, funded, claimed, done, proven, judged, and paid. A lot of code has landed recently, all of it tested and committed, so it's worth stepping back to ask: how close is that endgoal, and what's the most valuable next move?

The honest answer is that the recent progress, while real, did not advance the endgoal — it advanced an adjacent capability. This finding lays out where things actually stand, what the meaningful gaps are, and the order in which closing them makes the most sense.

### Where the project actually is

**The backbone is solid.** Accounts, authentication, phone verification, task-posting, the "jump" (a Jumper claiming a task), the matching engine, notifications, and the Telegram bot interface are all built and tested (223 tests pass, no lint errors). A Jumper can already be matched to a task and claim it.

**Two "spines" have been started.** A *spine* here means a foundational substrate other things hang off:
- **The settlement spine (Step 1 of the money loop):** a ledger and a `SETTLEMENT_BACKEND` switch with three positions — `off`, `points` (a throwaway test currency), `real_crypto`. It is committed but set to `off`. Nothing writes money through it yet.
- **The attribute-verification pipeline (Proof Uploading R1/R2/R3):** a Jumper uploads an ID photo + a selfie; the bytes are stored encrypted; an operator manually reads off the attributes (birth date, gender, country) and the system writes them as verified data that the matching engine can filter on. This is the most recent work, and it is genuinely well-built.

**The money loop — the actual product — is mostly not there.** Beyond Step 1, the code has **no** funding/escrow service, **no** proof-verdict console, **no** settlement-release engine, **no** money state machine, and **no** end-to-end pilot. These are confirmed absent, not just incomplete.

### The disambiguation that reorganizes the whole picture

The word "verification" is doing double duty, and separating the two meanings is what makes the gaps clear:

1. **Attribute verification** — *who is this person?* An operator looks at an uploaded ID and records the person's age/gender/location. This feeds **matching** (deciding who is eligible for a task). **This is what was just built (Proof Uploading R3).**

2. **The proof verdict** — *did this person actually do the task?* An operator watches the screen-recording a Jumper submitted, compares it to what the task asked for, and rules pass or fail. That ruling is what **triggers the money to move**. **This is the money loop's missing heart, and it is not built.**

A reasonable person could assume the recent operator-review work covered "the verdict." It did not — it covered attribute extraction. (Note: the existing "approve/reject jump" code is also *not* the proof verdict — it is the Launcher *selecting* which Jumper gets to do the task, a step that happens before any proof exists.)

### The meaningful gaps, in priority order (under the launch lens)

1. **The proof-verdict → settlement engine.** This is the missing heart. It has two parts: the **operator verdict console** (watch the recording → approve/reject) and the **exactly-once settlement engine** (on approve, pay the Jumper minus commission; on reject, refund the Launcher — and *never* pay twice). The settlement engine is the single most correctness-critical piece of code in the whole project. Neither part is started.

2. **The funding/escrow-hold and the money state machine.** The lighter connective pieces that bracket the engine: holding the Launcher's budget against the task, and threading the task through its money states with notifications. Not started.

3. **The end-to-end points pilot.** The first time the loop *ever runs* — on throwaway points, at zero financial risk. This is what turns "built" into "proven." It does not exist.

4. **The gating decisions and the legal floor.** Turning on *real* money needs a decision about how (capped/invite-only vs public) and a trust/legal floor (terms of service, a decision on how long KYC data is retained, payout approval). These block the real-money milestone.

5. **Dormant value.** The task-quality assistant (the "clarifier" — an LLM that helps Launchers write better task requests) is fully built but switched off. The matching engine is now "real" (Proof Uploading R3 made it read genuine verified data) but matching isn't required for a minimal loop.

### The single most valuable reframe: prove settlement BEFORE the recording pipe

A plain reading of the roadmap suggests building the verdict path first (boot the gateway → turn on recording upload → build the verdict console), then settlement. **There is a better order.**

The settlement engine's hard guarantee — pay *exactly once*, never twice, never both pay and refund — is about handling concurrency and retries on the *payout*. That logic is completely independent of *how the verdict arrives*. So you can build and stress-test it against a **stub verdict** — an operator simply clicking "approve" on trust, with no recording and no gateway at all.

This is the leverage point:

> Define the verdict→settlement contract → build the **exactly-once settlement engine against a stub verdict** (no gateway) → add funding → run a **points pilot with a few real invited users** doing real tasks (operator approves on trust) → *then* add the gateway + real recording pipe → then a final integration pass.

The payoff: the scariest, highest-correctness piece gets proven **first and in isolation**, and the gateway — a flaky external dependency — moves *off* the critical path of validating the money loop. The points pilot validates both the money-correctness *and* the basic product question ("will anyone actually post and do tasks?") at zero financial risk.

And a softening of the "off-path" verdict: the recent attribute-verification work left a **reusable operator-review pattern** (the operator-permission check, the audit trail, the approve/reject endpoint shape). The proof-verdict console can reuse that plumbing — so that work, while ahead of sequence, did leave usable tools on the path it ran ahead of. (The reuse is the *plumbing*, though — not the verdict logic, the money trigger, or the video-review screen, which are all new.)

### The one decision this all rests on

Everything above assumes your near-term goal is **a launchable money loop**. But across the recent sessions you deliberately built the trust/identity layer and asked to build the face-matching fraud system next — which reads as **"build a trustworthy foundation first."** These are both legitimate, and they point to different next moves:

- **If the goal is a launchable loop** → the priority is the money loop, in the order above. The attribute work was valuable but ahead of sequence.
- **If the goal is trust-depth first** → the recent burst was exactly on-sequence, and the next move is the face-embedding fraud subsystem + turning on the clarifier.

This review cannot make that call for you — it is the genuine open decision. The roadmap says the former; this finding assumes the former unless you say otherwise. It is stated plainly here so the priority recommendation is never mistaken for "you built the wrong thing." You didn't — the question is only what comes next.

## Next Actions

### MUST

- **What:** Decide the near-term goal — **a launchable money loop** vs **trust-depth first**. This is a founder decision, not a build.
  - **Who:** the user.
  - **Gate:** before committing to the next build sprint.
  - **Why:** it reorders every priority below; the money-loop recommendation is conditional on this answer.

- **What:** *(If launch is the goal)* Build the **exactly-once settlement engine against a stub verdict** — define the verdict→settlement contract, then build the release/refund logic with a unique release key + row-lock, backend-agnostic (the points-vs-crypto difference confined to the final send), driven by an operator "approve" button with no gateway.
  - **Who:** backend implementation.
  - **Gate:** the immediate next build once the goal is confirmed as launch.
  - **Why:** it is the highest-correctness piece; proving it first and in isolation is the biggest available de-risking, and it unblocks the points pilot.

### COULD

- **What:** Reuse the Proof Uploading operator plumbing (the operator-permission check, audit call, approve/reject endpoint shape) when building the proof-verdict console.
  - **Who:** backend implementation.
  - **Gate:** when the verdict console is built.
  - **Why:** saves boilerplate (not the hard parts — verdict logic, money trigger, and video UI are new).
  - **Depends-on:** MUST item "build the settlement engine." This COULD is GATED — the verdict console follows the engine.

- **What:** Run the points pilot with a few real invited users (not just an automated test).
  - **Who:** the user + backend.
  - **Gate:** after the settlement engine + funding exist.
  - **Why:** validates money-correctness *and* the product hypothesis (demand) at zero financial risk.
  - **Depends-on:** MUST item "build the settlement engine." This COULD is GATED.

### DEFERRED

- **What:** The recording pipe (boot the Telegram gateway + turn on proof-capture) and the **proof→verdict integration pass** (real recording → real verdict → settlement).
  - **Gate:** after the stub-verdict loop is proven by the points pilot.
  - **Why (if revived):** upgrades the verdict from "approve on trust" to "grade a real recording"; the integration pass is **owed before any real-money launch** — "settlement proven" is not "loop proven."

- **What:** The trust-first direction — the face-embedding cross-user fraud subsystem + turning on the clarifier.
  - **Gate:** revived immediately if the MUST decision resolves toward "trust-depth first."
  - **Why (if revived):** it becomes the critical path under the trust-first goal.

## Reasoning

The review's spine survived adversarial critique, but two corrections were applied and one idea was killed:

- **The gap-diagnosis SURVIVED at high confidence** because it is verifiable code-fact, not judgment: the settlement switch is `off`, no funding/settlement/verdict services exist, four subsystems are switched off, and nothing has run end-to-end.

- **The priority *prescription* was REFINED to be goal-contingent.** The strongest objection was that the user's recent behavior reveals a trust-first preference, which would make the money loop *not* the priority and the "ahead-of-sequence" framing wrong. The correction: state the priority as conditional on the goal decision, and never deliver it as "you built the wrong thing." The diagnosis is unconditional; the prescription is not.

- **"Auto-release the money unless the Launcher disputes" was KILLED as a launch default.** It is marketplace-proven at scale, but at launch it is a fraud surface (pay-by-default for irreversible money, exploitable by a Jumper submitting garbage to an inattentive Launcher) and it assumes a dispute-resolution system that does not exist anywhere in the code. It survives only as a *post-launch* graduation, gated on reputation + caps + a real dispute path. At launch, the safe verdict is explicit-approve.

- **The "settlement before the recording pipe" re-sequencing SURVIVED** because the exactly-once guarantee is genuinely independent of how the verdict arrives — so a stub verdict legitimately exercises it. The caveat that survived with it: the stub pilot proves settlement and demand, not the proof→verdict integration, which remains a separate owed step.

- **The claim that the recent work is a reusable verdict template SURVIVED but was narrowed** — the reuse is the operator plumbing, not the hard parts.

## Open Questions

### Blocked
- The detailed priority order past the first build is **blocked on the MUST decision** (launch-loop vs trust-first). It cannot be resolved by analysis — it is the user's call.

### Refinement Triggers
- If the goal decision resolves toward **trust-first**, the priority ranking in this finding inverts: the face-embedding fraud subsystem + clarifier become the critical path, and the money-loop routes become the deferred set.
- If, when the settlement engine is built, its points-vs-crypto split is **not** kept confined to the final send (the "backend-agnostic" property), the real-crypto rail later balloons from a runbook into a real on-chain build — re-open the rail estimate at that point.

### Monitoring
- The **dispute path** is absent everywhere and becomes load-bearing the moment real money flows. Watch for it to become urgent at the real-money milestone (it is also the precondition the killed auto-release idea would need).

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
i want you to consume what is done so far. and understand the progress, and point out any meaningful gaps , priorities,
```

</details>
