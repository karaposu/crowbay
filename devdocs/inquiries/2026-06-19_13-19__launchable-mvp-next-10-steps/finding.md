---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: Launchable MVP — Next 10 Steps

## Question

From the user: *"what is next big steps towards our endgoal. give me next 10 steps for launchable MVP."*

The goal is a **sequenced ~10-step roadmap to a launchable MVP** for Crowdjump (the Telegram peer-to-peer marketplace where task-posters pay verified humans in crypto to do small digital tasks, proven by screen-recording). The roadmap must be grounded in the *actual* built-vs-unbuilt state of the code, ordered by the established build order, with each step carrying a *what* and a *why*. "Launchable MVP" is scoped to the **smallest end-to-end money loop** on the lean/start-small form — post a task → someone does it → they submit proof → it gets verified → money settles. Scaling features ("graduations" like USDT support, smart-contract escrow, automatic release, high-availability) are explicitly out of scope.

## Finding Summary

- **The MVP is a *controlled real-money* launch, reached through a points-validated loop.** The user wants real money (TON crypto), but the safe path proves the whole loop on internal "points" first (zero money at risk), then flips one flag to put the *same* loop on real crypto. Points is the build/test stage, not the destination.

- **The 10 steps split into two milestones with one decision-gate between them.** Milestone 1 (M1, steps 1–6) is the end-to-end loop on points — **buildable right now with no external dependencies.** Milestone 2 (M2, steps 7–10) flips it to real money — **gated** on one user decision (the launch-stance) plus TON credentials and a basic legal floor.

- **The shape of the money half (the load-bearing reframe):** it is **one automated loop-engine** — {step 1 the backend-selector flag · step 3 the operator review console · step 4 exactly-once settlement · step 5 the money state machine} — **wrapped by two operator-manual edges** (step 2 funding-confirm, step 9 the crypto send) and **protected by one before-real-money safety gate**.

- **The roadmap is lighter than "10 big builds" sounds, but NOT as light as first estimated.** Funding (step 2) and the crypto rail (step 9) really are mostly an operator doing things by hand plus a ledger write — cheap. But **settlement (step 4) is a genuinely-new automated build**, not a manual edge: its "pay exactly once, never twice" guarantee is real correctness-critical code. This is the single most important correction in this finding.

- **Step 1 is the immediate next thing to build:** the `SETTLEMENT_BACKEND` flag + the points backend (the spine every other money piece writes through). Confirmed by checking the code — this flag does not exist yet.

- **The critical path is:** step 1 (flag) → step 3 (operator console) → step 4 (settlement) → step 6 (points pilot) → step 7 (the launch-stance decision, yours to make) → step 9 (the crypto rail) → step 10 (the trust/legal floor + launch).

- **One faster-but-riskier alternative exists** (skip the points pilot, launch straight on operator-run crypto) — offerable only with the safety gate in place, a low spending cap, and the irreversibility risk stated plainly. It is *your* call, not a default.

## Finding

### Why we're even discussing this

Crowdjump has a real backbone already built: accounts and auth, task-posting, the "jump" (someone claiming a task), matching, notifications, phone/identity verification, and a web client. Most recently, the **proof-capture path** was built — a Jumper can screen-record a task and the recording reaches the backend and is stored. So the product can already take a task from "posted" all the way to "proof submitted."

What it *cannot* do yet is the **money half** and the **verdict**: there is no mechanism to review a proof and rule it pass/fail, and there is no engine that moves any value (points or crypto) based on that ruling. The Payment ledger *model* exists in the database (it knows about holds, payouts, commissions, deposits, withdrawals), but **nothing writes to it** — there is no funding service, no settlement service, no crypto rail. That gap — verdict + money — is what these 10 steps fill.

This was verified against the actual code, not assumed. The backend-selector flag the whole plan hinges on (`SETTLEMENT_BACKEND`) genuinely does not exist yet; the operator allow-list it needs (`OPERATOR_USER_IDS`) genuinely does exist; the Payment model genuinely already has the `tx_ref` field and the full type vocabulary the crypto rail will record into; proof-capture genuinely is built but gated off (`PROOF_UPLOAD_ENABLED = False`).

### The core structure: one engine, two manual edges, one gate

Before the step list, the shape — because it changes how heavy the work looks.

The money half is **not** ten independent builds. It is **one loop-engine** built once, plus a thin real-money delta. The engine has four genuinely-new automated parts:

- **The flag (step 1)** — a selector, `SETTLEMENT_BACKEND = off | points | ton`, that every money operation writes *through*. Set it to `points` and the loop runs on internal points; set it to `ton` and the same loop runs on real crypto. This is the spine.
- **The operator console (step 3)** — the screen where a human watches the recording, compares it to what the task asked for, and clicks approve or reject. This ruling is what triggers the money to move.
- **Settlement (step 4)** — the engine that, on "approve," pays the Jumper (minus commission) and, on "reject" or expiry, refunds the Launcher. Its hard requirement is **exactly-once**: it must never pay twice, and never both pay and refund.
- **The money state machine (step 5)** — the thread that moves a task through `funded → submitted → under-review → verified|rejected → paid|refunded` and notifies the right person at each step.

Wrapped around that engine are **two operator-manual edges** — the cheap parts:

- **Funding-confirm (step 2)** — holding the Launcher's budget against the task. On points this is a simple reversible ledger write; on crypto it's the operator confirming a deposit landed, then writing the hold.
- **The crypto send (step 9)** — at launch, the operator signs the actual TON payment by hand and records the transaction reference. There is **zero platform-side crypto code** at launch; the rail is a runbook (a written operator procedure) plus the `tx_ref` field that already exists.

And protecting the moment real money turns on is **one safety gate** (described at step 11 below) — a single checklist crossed before the flag flips to `ton`.

The payoff of seeing it this way: **points-first is not a detour.** You build the engine once, validate it on points where bugs cost nothing, and then the move to real money is mostly flipping the flag plus an operator runbook — *provided* settlement (step 4) was built to be backend-agnostic from the start.

### Milestone 1 — the end-to-end loop on POINTS (buildable now, no external dependencies)

**Step 1 — The `SETTLEMENT_BACKEND` flag + the points backend.** Build the selector (`off | points | ton`) and a points ledger operation (credit/debit a points balance) behind it. Mirror the pattern the codebase already uses for `CLARIFIER_BACKEND` (a backend-selector with a validation guard). *Why first:* the verdict triggers settlement, settlement needs an engine and a funded hold to act on, and all of it must write through the selector — so the selector is the spine that everything else hangs off. This is the immediate next thing to build.

**Step 2 — Task funding + escrow-hold.** A funding service that takes the Launcher's points budget and writes an escrow-hold against the task. The hold type already exists in the ledger model. *Why:* settlement (step 4) releases this hold; without a held amount there is nothing to pay out or refund. This is a light build — a reversible hold, no exactly-once requirement.

**Step 3 — The operator review console (the verdict).** Turn proof-upload on (`PROOF_UPLOAD_ENABLED`), then build an operator screen that shows the recording against the task's expected outcome, with approve/reject buttons that move the Jump from "submitted" to "verified" or "rejected." *Why:* this is the load-bearing new component — the human-in-the-loop that produces the ruling that moves money. Two design rules: keep the verdict logic separable from the screen (so an AI pre-screen can later slot into the same seam), and note the operator is identified by the existing `OPERATOR_USER_IDS` allow-list (a config list, not a full role system — sufficient for launch). The self-hosted Telegram gateway needs its first real boot here so proof actually flows.

**Step 4 — Settlement (the release engine).** On "verified," pay the Jumper their points minus commission; on "rejected" or expiry, refund the Launcher. Build it **backend-agnostic** (the points-vs-crypto difference lives only in the final send) and **exactly-once** (a unique key on each release plus a row-lock so concurrent clicks or retries can't double-pay). *Why this is highlighted:* it is tempting to file settlement under "cheap operator-manual ledger ops." That is wrong. The operator's *click* is manual (that's step 3), but the *release* is automated code carrying a money-correctness guarantee no human can enforce by hand. Treat step 4 as one of the four real engine builds, and budget it accordingly — it is the piece most worth getting right.

**Step 5 — The money state machine + notifications.** Thread the task through its money states (`funded → submitted → under-review → verified|rejected → paid|refunded`) and notify the right person on each transition, reusing the existing notifier. *Why:* it's the connective tissue that makes the loop legible to both parties; it co-evolves with steps 2–4. Decide early who owns the "submitted → verified" transition — the console (step 3) or this state machine — so they don't fight.

**Step 6 — The end-to-end points pilot.** A real run all the way through: post a points-funded task → jump → record and submit proof → operator reviews → points settle → notifications fire. *Why:* this is the product hypothesis test, and the whole reason points-first exists — it validates the engine (especially step 4's exactly-once path) at **zero** irreversible-money risk. Pull a minimal "can't double-pay / can't double-submit" automated check into this step (and step 4); it's the cheapest place to catch the most expensive class of bug. Completing this step means M1 is done: a working money loop, proven, on points.

### Milestone 2 — flip to REAL money (gated on the launch-stance + TON credentials + a legal floor)

**Step 7 — Decide the launch-stance.** Choose: fully public real-money, **controlled** (capped amounts / invite-only / one operator) — the recommended option — or points-only-for-now. *Why:* this is the one genuine open decision, and it is **yours to make** (this finding lists it, it does not decide it). It gates everything in M2 and sets how heavy the trust/legal floor (step 10) needs to be. Surface it *during* M1 so it's settled by the time M1 finishes.

**Step 8 — Wallet linkage.** Capture where a Jumper/Launcher receives TON — a pasted TON address is the lean form (nothing fancy stored). *Why:* the rail (step 9) sends to this destination. It has no code dependency on M1, so it can be prepared in parallel during M1.

**Step 9 — The TON rail (flip the flag to `ton`).** Stand up a custodial hot-wallet and an operator runbook; flip `SETTLEMENT_BACKEND = ton`. The only on-chain action at launch is the **send**, done by the operator by hand and recorded as `tx_ref`. *Why:* the same settlement engine from step 4 now runs on crypto — *if* step 4 was built backend-agnostic, this is days of runbook work, not weeks of crypto engineering. Verify that backend-agnostic property before starting; if it was violated, this step balloons into a real on-chain build. The deeper open questions here (how the custodial key is held and who signs) deserve a deliberate decision.

**Step 10 — The trust/legal floor + launch.** Identity floor plus payout-approval (operator approves payouts above a threshold), platform terms-of-service plus a crypto-risk disclosure accepted at funding time, the two-phase claw-back hold (an N-day window before a withdrawal finalizes), the operator runbook, and the first **capped** real funds. *Why:* irreversible crypto payouts have no chargeback, so this floor is the only protection. Its weight is set by step 7 — a capped, invite-only launch needs a lighter floor than a fully public one.

### Two cross-cutting items the disciplines surfaced

**Step 11 — The single before-real-money safety gate.** Gather the scattered irreversibility safeguards — a spending hot-cap, the two-phase claw-back hold, payout-approval, and idempotent (exactly-once) settlement — into **one checklist** crossed before the flag flips to `ton`. *Why:* today these live spread across steps 4, 9, and 10. Making them one explicit gate means real money never turns on with one of them missing. This is where the settlement correction (step 4 is real code) and the skip-points option (below) converge: the gate is what makes either safe.

**The skip-points option (a user choice, not a default).** You *could* skip the points pilot (step 6) and launch directly on operator-run crypto — faster, but riskier. It trades away the loop's only zero-cost validation, so the first time the money loop ever runs, it runs on irreversible crypto against an unproven product. It is offerable **only** bound to the safety gate (step 11), a **low cap**, and an explicit statement of the irreversibility risk. It is never equal-safety to points-first. Listed because it's a legitimate speed/risk trade — but it's your call.

### Where we are, in one line

M1 (the points engine) is buildable now and is roughly 80% of the money work; M2 (real crypto) is a flag-flip plus a runbook plus a legal floor, gated on your launch-stance decision. **Start at step 1.**

## Inherited Commitments Re-test

This roadmap inherits load-bearing commitments from seven prior inquiries (the minimal-launch MVP definition, proof-capture-storage, settlement-payout-refund, the TON rail, task-funding-escrow-hold, wallet-linkage, and the clarifier findings). Each was re-tested against the *current* code state, not merely inherited.

- **Commitment:** the build order is proof-capture → verification → settlement-on-points → rail.
  - **Source:** `devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/finding.md`.
  - **Re-test status:** RE-TESTED — commitment confirmed.
  - **Evidence:** proof-capture code is present (`src/services/proofs.py`, `src/services/blobstore.py`, `src/db/models/proof.py`); proof-upload is gated off but not removed (`PROOF_UPLOAD_ENABLED = False` at `config.py:37`); no settlement/funding/rail service exists in `src/services/`. So proof is done and verification-then-settlement genuinely is next.

- **Commitment:** points-first — build the loop once on points, flip a flag to real crypto.
  - **Source:** `minimal-launch-concepts` + `devdocs/inquiries/2026-06-17_06-41__settlement-payout-refund/finding.md`.
  - **Re-test status:** RE-TESTED — commitment confirmed but frame revised.
  - **Evidence:** the `SETTLEMENT_BACKEND` flag is absent from `src/` (the loop genuinely isn't built), and the `CLARIFIER_BACKEND` selector-with-validation pattern exists at `config.py:77,99` to mirror. **Frame revision:** the critique sharpened *why* points-first matters — it is the zero-cost validation of settlement's exactly-once guarantee, the single highest-risk piece. Points-first isn't just "safer in general"; it's specifically the cheap place to shake out the double-pay bug class.

- **Commitment:** proof-capture is done; the verification verdict is the immediate gap.
  - **Source:** `devdocs/inquiries/2026-06-17_09-26__proof-capture-storage/finding.md`.
  - **Re-test status:** RE-TESTED — commitment confirmed.
  - **Evidence:** proof artifacts present (above), proof-upload gated off, and no SUBMITTED→VERIFIED/REJECTED mechanism anywhere in the code → the operator console (step 3) is genuinely the immediate gap.

- **Commitment:** settlement is a pure ledger state-machine; "points ships almost everything — only the refund-send differs."
  - **Source:** `settlement-payout-refund`.
  - **Re-test status:** RE-TESTED — commitment confirmed but frame revised (the most important correction in this finding).
  - **Evidence:** the architecture claim holds — the Payment model already carries `tx_ref` and the full type vocabulary (ESCROW_HOLD / PAYOUT / COMMISSION / DEPOSIT / WITHDRAWAL at `payment.py:11-16,39`), and settlement is built once and reused by the flag-flip. **Frame revision:** "points ships almost everything" is true of the *loop* (the points→crypto delta is small) but was being read to imply settlement is operator-manual-light. It is not. Settlement's exactly-once release engine is genuinely-new automated code regardless of backend. The commitment holds; its effort-implication was corrected — settlement is an engine build, not a manual edge.

- **Commitment:** the rail's launch form is a ledger + an operator runbook with zero platform-side TON code.
  - **Source:** `devdocs/inquiries/2026-06-17_07-11__ton-rail-custodial-wallet/finding.md`.
  - **Re-test status:** RE-TESTED — commitment confirmed but frame revised (made conditional).
  - **Evidence:** the `tx_ref` field the runbook records into exists (`payment.py:39`). **Frame revision:** "zero TON code, days not weeks" holds **only if** settlement (step 4) is built backend-agnostic. If that coupling is violated, the rail reverts to a real on-chain build. The condition was implicit in the prior; this finding makes it explicit.

*(The task-funding and wallet-linkage commitments are carried directly into steps 2 and 8 and were not separately contradicted by the code survey; the clarifier commitment is addressed below under "excluded from the critical path.")*

## Next Actions

### MUST

- **What:** Build step 1 — the `SETTLEMENT_BACKEND = off|points|ton` flag + the points backend, mirroring the `CLARIFIER_BACKEND` selector-with-validation pattern, with every money operation writing through the selector.
  - **Who:** backend implementation.
  - **Gate:** the immediate next build — nothing else in the money loop can start without it.
  - **Why:** it is the spine the verdict, funding, settlement, and the eventual crypto flag-flip all hang off; confirmed absent in the code.

- **What:** When building step 4 (settlement), enforce exactly-once (unique release key + row-lock) and build the engine backend-agnostic (the points-vs-crypto difference confined to the final send).
  - **Who:** backend implementation.
  - **Gate:** condition-bound — applies whenever step 4 is built.
  - **Why:** exactly-once is the core money-correctness guarantee; backend-agnosticism is what keeps the crypto rail (step 9) a days-long runbook instead of a weeks-long build.

- **What:** Decide the launch-stance (step 7 — controlled/capped vs public vs points-only).
  - **Who:** the user (founder decision).
  - **Gate:** condition-bound — before M2 (step 9) starts; surface it during M1.
  - **Why:** it gates all of M2 and sets the weight of the trust/legal floor (step 10).

### COULD

- **What:** Prepare wallet linkage (step 8) in parallel during M1.
  - **Who:** backend implementation.
  - **Gate:** anytime during M1 (no code dependency on M1).
  - **Why:** removes it from the M2 critical path.
  - **Depends-on:** MUST item "decide the launch-stance." This COULD is GATED — wallet linkage only matters once M2 (real crypto) is committed; do not invest until the stance resolves toward real money.

- **What:** Do the gateway first real `--build` boot and harden its healthcheck (the just-committed infrastructure work's next step).
  - **Who:** backend / ops.
  - **Gate:** condition-bound — before or alongside step 3 (the operator console needs proof flowing).
  - **Why:** it's the small infrastructure prerequisite that lets `PROOF_UPLOAD_ENABLED` turn on so the verdict has proof to act on.

### DEFERRED

- **What:** The full automated money-loop integration test.
  - **Gate:** revived post-launch (after the first real-money tasks run).
  - **Why (if revived):** catches loop regressions automatically once the loop is in production; the minimal exactly-once slice is pulled forward into steps 4/6, so only the full end-to-end version defers.

- **What:** The graduations — automate the deposit-watcher, then the send-signer, then an AI pre-screen of the verdict.
  - **Gate:** revived when manual operator volume saturates (the manual launch form is the seed each automation grows from).
  - **Why (if revived):** these are the scale path; entering them before launch is premature — the manual forms must prove necessary first.

## Reasoning

The roadmap was built by surfacing the real built-vs-unbuilt state, sequencing it (sensemaking), decomposing the sequence into coupled steps (decomposition), stress-testing the effort-shape (innovation), and adversarially checking the result (critique). The notable decisions and what was rejected:

- **Points-only-as-the-MVP was killed.** The counter was "launch on points — it's the safest minimal thing." It fails because the user explicitly said real money, and the MVP definition is explicit that points proves the *product*, not the *money* — points is the safe first step, not the destination. Resolution: the MVP is controlled real-money, reached *via* a points-validated loop.

- **Verdict-as-step-1 was killed.** The counter was "the operator console is the immediate gap, so build it first." It fails because the verdict *triggers* settlement, which needs the flag, the engine, and a funded hold to exist first — the verdict in isolation is half a step. Resolution: step 1 is the flag; the verdict is step 3, inside the loop.

- **A flat 10-step list (no milestones) was killed.** It fails because the launch-stance decision plus external prerequisites (crypto credentials, legal) create a hard boundary between "buildable now" and "gated." A flat list would mislead about what can start today. Resolution: two milestones with the launch-stance as the gate.

- **The biggest effort-reshape SURVIVED but was corrected.** Innovation's headline — "the money half is mostly operator-manual + ledger; only the flag, the console, and the state machine are real automated builds" — was right that the *edges* (funding-confirm, the crypto send) are cheap, but critique caught that it mis-filed **settlement** as a manual edge. Settlement's exactly-once engine is real automated code. Corrected partition: four engine builds (flag, console, settlement, state machine) wrapped by two manual edges (funding, send). The "lighter than 10 big builds" conclusion holds; the count is four real builds, not three.

- **The skip-points option SURVIVED as a caveat-bound user choice, not a recommendation.** Prosecution (it runs irreversible money against an unproven loop on day one) is strong; defense (it's an option, bounded by a low cap, the user may want speed) holds only when the safety gate is in place, the cap is low, and the irreversibility is stated. Resolution: offer it, bound to those conditions, never as equal-safety to points-first.

- **The safety gate was elevated.** Consolidating the scattered irreversibility safeguards into one pre-flip checklist is where the settlement correction and the skip-points option converge — idempotent settlement becomes a concrete checklist bar, and the gate is what makes skip-points offerable at all.

- **The clarifier was excluded from the critical path.** The task-consumer LLM (which cleans up task drafts) is in-progress and turned off (`CLARIFIER_BACKEND=off`). It's a quality enhancer, not part of the money loop — tasks post directly without it. Finishing it is parallel polish, not a launch step.

All claims about the code were checked against the actual repository (the flag's absence, the operator allow-list's presence, the Payment model's fields, the proof artifacts, the config flags), so the roadmap rests on verified state rather than inherited assumption.

## Open Questions

### Blocked
- **The custodial-wallet key-handling and signing flow (step 9)** cannot be finalized until the launch-stance (step 7) is decided and real TON credentials exist. How the hot-wallet key is held and who signs sends is a deliberate decision deferred to that point.
- **The platform terms-of-service and crypto-risk disclosure content (step 10)** needs real legal input, not a code decision; blocked on that input.

### Refinement Triggers
- **If the launch-stance (step 7) resolves to "points-only for now,"** M2 (steps 7–10) is deferred and the finding's real-money half pauses — the points loop becomes the shipped product until the stance changes.
- **If settlement (step 4) is found not to be backend-agnostic when step 9 begins,** the rail reverts from a runbook to a real on-chain build — re-estimate step 9 at that point.

### Monitoring
- **Whether the one-operator manual review (step 3) becomes a bottleneck** is observable once the points pilot (step 6) runs with real volume; that's the trigger to consider the AI-pre-screen graduation.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
what is next big steps towards our endgoal. give me next 10 stepts for launchable  MVP
```

</details>
