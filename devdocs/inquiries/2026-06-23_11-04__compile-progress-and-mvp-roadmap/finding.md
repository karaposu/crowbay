---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: Crowdjump — Progress Compile + the Launchable-MVP Roadmap

## Question

Two things were asked: **(1) compile what is done so far**, and **(2) create 10-15 steps to a launchable MVP** for Crowdjump (the Telegram peer-to-peer marketplace where task-posters — "Launchers" — pay verified people — "Jumpers" — in crypto, or test "points," for small digital tasks proven by screen-recording).

The "launchable MVP" is the one the project already committed to (defined in `devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/finding.md`): the smallest end-to-end **money loop** — post a task → fund it → someone does it → they submit proof → it's judged pass/fail → money settles — reaching **controlled real money, via a points-validated loop first** (points proves the loop at zero financial risk; real money is the destination). Scaling features (other coins, smart-contract escrow, automatic release, high-availability) are explicitly out of scope.

## Finding Summary

- **The headline is an inversion: the money loop is no longer the gap — it's built.** The last two reviews (the 2026-06-19 roadmap and the 2026-06-20 gaps review) said "the money loop is the largest gap; build it next." Since then it was built: the settlement engine, the verdict trigger wired to a real endpoint, escrow, commission, the ledger, the points faucet, and 343 passing tests. Those reviews are **stale on that one point.** (Their real-money *tail* — wallet, the crypto rail, the legal floor — still stands and is reused below.)

- **But "built" is not "proven," and not "on."** The loop is wired and unit-tested, yet **switched off** (four feature flags are off) and **has never run end-to-end live.** This precise state — call it *wired-not-run* — is the single most important nuance: the exactly-once money math is proven by tests; the **live integration seams** (the Telegram file flow, the bot, the operator console wiring, real two-person concurrency) are NOT — and only a live run proves those.

- **So the roadmap is activation-heavy, not build-heavy.** Because the loop is built, the path to launch is mostly: turn it on, run a real pilot to prove the seams, then add a small real-money delta. The only genuine *builds* left are the real-money pieces (wallet-linkage, the crypto rail, the legal floor, the safety gate) — and the crypto rail is a runbook, not a rebuild.

- **The roadmap is 13 steps in two milestones, with one founder decision as the fork.** **M1 (steps 1-6, always)** activates and proves the loop on points — needs nothing external. **Step 7 is the launch-stance decision** (the one call only the founder can make), which is both the gate to real money AND the roadmap's length-selector. **M2 (steps 8-13, only if real money)** stands up the real-money floor and launches capped.

- **The cheapest de-risking moves are baked in.** Run the *first* pilot on Telegram's native 20MB file cap (short, modest-resolution task recordings) to keep the never-booted gateway off the critical path; dogfood the whole loop solo before inviting anyone; and let the operator (who already rules every verdict) BE the dispute system at launch scale.

- **Scope is held tight.** The clarifier (task-quality assistant), AI verdict pre-screen, niche verifications, and face-match fraud system are all named **post-MVP, not steps** — they're real but not on the path to a launchable money loop.

## Finding

### Why this compile matters before the roadmap

You can't sequence a path to launch without knowing exactly what's built — and here that knowledge *changes the whole shape of the roadmap.* The last two reviews would have you build the money loop next. That would mean re-building work that already exists. So this finding leads with the corrected state (Part 1), then gives the roadmap that follows from it (Part 2).

### Part 1 — The Compile (what is done)

**The inversion.** Three commits since the 2026-06-20 review changed the picture: `8f3dfc1` (the money loop — settlement engine, funding, verdict, completeness), `cd326ea` (the admin dashboard + configurable release), and this session's operator-verification work. The money loop the reviews called "the gap" is now built, wired to a live endpoint, and unit-tested. Concretely, in the code today:
- the **exactly-once settlement engine** (`services/settlement.py` — pays the Jumper or refunds the Launcher, never twice, guarded by a database row-lock plus a per-jump unique anchor in the same transaction);
- the **verdict trigger wired to a real endpoint** (`POST /tasks/{id}/jumps/{jid}/verdict` → `services/verdict.py` → settlement; an operator's approve/reject moves money);
- **escrow funding, off-the-top commission, the shared ledger**, and the **points faucet** (`wallet.grant_points` — an operator credits points to a user, the test-currency stand-in for a real deposit);
- the **operator's verdict queue + recording view** in the dashboard, and the **attribute-verification + operator-extraction** pipelines;
- **343 passing tests** covering settlement, release, the money loop, the ledger, and the wallet.

**The build-state map.** Reading every subsystem against the live code:

| Subsystem | State | Note |
|---|---|---|
| Money loop (settlement / verdict / escrow / commission / ledger / faucet) | **WIRED-NOT-RUN** | built, endpoint-wired, 343 tests — but flag-off, never run live |
| Settlement backend switch (`SETTLEMENT_BACKEND`) | **BUILT-OFF** | `off` → flip to `points` to turn the loop on |
| Proof / recording upload (`PROOF_UPLOAD_ENABLED`) | **STUBBED** | `False` — no real recordings flow yet |
| Telegram gateway (lifts the 20MB file cap) | **STUBBED** | `TELEGRAM_API_BASE=None` — never booted |
| Attribute verification + operator extraction | **BUILT(-OFF)** | built this session; gated by the upload flag |
| Admin dashboard + capability/role layer | **BUILT** | the operator's home for verdicts + extraction |
| Backbone (auth / phone / tasks / jump / matching / notifications / bot / web client) | **BUILT** | older, stable |
| Clarifier (task-quality assistant) | **BUILT-OFF** | `CLARIFIER_BACKEND=off`; quality polish, not loop-critical |
| Wallet-linkage (where a Jumper receives crypto) | **ABSENT** | no TON-address field exists |
| TON rail (custodial wallet + send) | **ABSENT** | a runbook, not built |
| Legal/ToS floor + dispute path + safety gate | **ABSENT** | the real-money protections |
| The end-to-end points pilot | **NEVER RUN** | the owed live proof |

**Which prior-roadmap steps are now done.** The 2026-06-19 roadmap's steps 1-6 (the points loop: the flag, funding, the verdict console backend, settlement, the money state machine, the pilot-as-code) are now **built** — except the pilot, which is coded-and-tested but never *run.* Its tail — steps 7-11 (launch-stance, wallet-linkage, the TON rail, the legal floor, the safety gate) — **remains**, and is exactly what M2 below picks up. So the priors weren't wrong, they're *behind*: the build half they prescribed got done; their real-money tail is still the right next territory.

### Part 2 — The Roadmap (13 steps to a launchable MVP)

**The shape.** One numbered list, two milestones, one decision as the fork:
- **M1 (steps 1-6)** — activate the loop and prove it on points. Needs nothing external. **This is independently shippable** (an invite-only points task-game) and produces the demand signal that informs the next decision.
- **Step 7** — the launch-stance decision. The one call only you can make. It is the **gate** to real money and the **length-selector**: choose "points-only for now" and the roadmap *ends at step 6*; choose controlled real money and it runs to step 13.
- **M2 (steps 8-13)** — the small real-money delta + the capped launch. Only if step 7 chooses real money.

Each step is tagged `[activate]` (a flag/switch), `[verify]` (confirm a built thing works), `[run]` (a live event), `[decide]` (a founder call), or `[build]` (genuine new code/ops).

---

**M1 — Activate + Prove the loop on points** *(buildable now, no external dependencies)*

**Step 1 `[activate]` — Turn on the points money loop.** Flip `SETTLEMENT_BACKEND` from `off` to `points` so the built loop writes through the points backend. (Leave commission at 0% — a free pilot is valid; set a rate later.) *Done when:* a funded task can hold and settle points end-to-end in a dev run.

**Step 2 `[activate/verify]` — Enable upload and verify the verdict console.** Set `PROOF_UPLOAD_ENABLED=True` and confirm the dashboard verdict console actually plays a real recording and posts a verdict to the wired endpoint. This is *verify*, not build — the queue, the recording endpoint, and the verdict endpoint already exist. *Done when:* an operator's approve/reject moves a jump from submitted to verified/rejected and triggers settlement.

**Step 3 `[decide/run]` — Scope the first pilot's tasks small, to skip the gateway for now.** The never-booted Telegram gateway exists only to lift Telegram's native 20MB file cap. A short (30-60s), modest-resolution screen-recording fits under 20MB — so by choosing **short, modest-resolution pilot tasks**, the first pilot can run on native Telegram and the gateway stays off the critical path. *Bound (important):* this works only for small recordings; the moment tasks need long or HD recordings, the gateway comes back onto the path. (Smoke-test the gateway in isolation anyway, so it's ready when needed.)

**Step 4 `[run]` — Dogfood the whole loop solo.** Before inviting anyone, *you* play all three roles (Launcher, Jumper, operator) through one full pass. This catches the live technical seams — the file flow, the verdict-to-settlement path, the ledger math, the notifications — at zero coordination cost. *Caveat:* a solo run can't surface the *multi-user* bugs (two real people, cross-notifications) — so it does **not** replace Step 5.

**Step 5 `[run]` — Run the invited points pilot (the proving milestone).** A few invited users run real tasks: you grant points → a Launcher funds a task → a Jumper records and submits → you rule the verdict → points settle → notifications fire. This is what turns *wired-not-run* into *proven* — it tests the multi-user reality the dogfood couldn't, at zero money risk. *Done when:* at least one task completes paid AND at least one completes refunded (the reject path), with correct ledger balances. *(It also gives a first read on demand — but treat that as preliminary: friendly users aren't the market.)*

**Step 6 `[build]` — Harden from the pilot.** Fix the integration-seam bugs the live run exposed, and add a live "can't double-pay / can't double-submit" check exercising the exactly-once guarantee under real concurrency. *Done when:* the loop survives the edges the pilot found. **M1 complete: a working, proven money loop on points.**

---

**Step 7 `[decide]` — Decide the launch-stance.** *(The one founder decision — the fork.)* Choose one: **controlled real money** (capped amounts, invite-only, one operator — recommended) / **fully public** / **points-only for now**. This gates everything below and sizes the legal floor. Decide it *during* M1 so it's settled when M1 finishes — and let M1's pilot demand-signal inform it. **If you choose points-only, the roadmap ends here** (M1 is your shipped product until you change your mind).

---

**M2 — Real-money floor + launch** *(only if Step 7 chose real money; gated on Step 7)*

**Step 8 `[build]` — Wallet-linkage.** Capture where a Jumper receives TON — a pasted address is the lean form (no such field exists today). **Parallelizable:** it has no code dependency on M1, so prep it during M1 to keep it off the M2 critical path. *Done when:* a user can save a TON address, readable at payout time.

**Step 9 `[build]` — Stand up the TON rail (a runbook).** A custodial hot-wallet plus an operator send-runbook; flip `SETTLEMENT_BACKEND=real_crypto`. At launch the send is done **by hand** by the operator, recorded as a transaction reference — zero on-chain platform code, because the settlement engine is backend-agnostic (the points-vs-crypto difference is only the final send). *Verify the backend-agnostic property holds before starting* — if a later change coupled it, this step balloons into a real on-chain build.

**Step 10 `[build]` — The legal / ToS floor.** Platform terms plus a crypto-risk disclosure accepted at funding time, and payout-approval for amounts over a threshold. Irreversible crypto has no chargeback, so this is the only protection. Its weight is set by Step 7 — a capped, invite-only launch needs a lighter floor than a public one.

**Step 11 `[build]` — The claw-back hold + the dispute system.** An N-day window before a withdrawal finalizes, plus an operator-mediated reversal within that window (reuse the verification "flag" pattern already built). **At controlled-launch scale this IS the dispute system** — the operator already watches every recording and rules every verdict, volume is low, and the cap bounds the damage. (The full dispute system is a later graduation, when operator volume saturates or you go public.)

**Step 12 `[verify/build]` — The before-real-money safety gate.** One checklist consolidating the irreversibility safeguards: a spending hot-cap, the claw-back hold, payout-approval, and the (already-built) exactly-once guarantee. It's a checklist, not a new build — its job is to ensure real money never turns on with a safeguard missing. *Done when:* the flag cannot flip to real crypto with any item unchecked.

**Step 13 `[run]` — The capped controlled real-money launch.** Turn on first real funds — low cap, invite-only, per your stance. *Done when:* a real task completes paid in real TON within the cap, safety gate satisfied. **MVP launched.**

---

**Named post-MVP (NOT steps):** the full dispute system (graduates on volume), the gateway boot (when recordings get large), the clarifier, the AI verdict pre-screen, niche verifications, and face-match fraud. All real, none on the path to a launchable money loop — listed so the scope stays honest.

## Inherited Commitments Re-test

This finding consolidates prior outputs and the live code; `_branch.md` declared a Synthesis Trigger. Each inherited commitment was re-tested against the current code+git.

- **Commitment:** "Step 1 — build the `SETTLEMENT_BACKEND` flag + the points backend — is the immediate next thing to build."
  - **Source:** `devdocs/inquiries/2026-06-19_13-19__launchable-mvp-next-10-steps/finding.md`.
  - **Re-test status:** RE-TESTED — commitment found INVALID (now done/stale).
  - **Evidence:** the flag exists (`config.py:118`) and the whole loop it gates is built (`services/settlement.py`/`funding.py`/`verdict.py`, commit `8f3dfc1`). The new roadmap's first move is to *activate* the flag (Step 1), not build it.

- **Commitment:** "The money loop is the largest gap; only Step 1 is built; prove settlement first."
  - **Source:** `devdocs/inquiries/2026-06-20_01-32__project-progress-gaps-priorities/finding.md`.
  - **Re-test status:** RE-TESTED — commitment found INVALID (the inversion).
  - **Evidence:** the exactly-once engine, the verdict trigger wired to `POST …/verdict`, the points faucet, and 343 tests all exist now. The money loop is built, wired, and unit-tested — the gap moved to *activation + a live pilot + the real-money floor.* (The "prove settlement first" intent is satisfied by the unit tests; see below.)

- **Commitment:** "Launchable MVP = the smallest end-to-end money loop; controlled real money via a points-validated loop; scaling features out."
  - **Source:** `devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/finding.md`.
  - **Re-test status:** RE-TESTED — commitment confirmed.
  - **Evidence:** the points faucet plus the backend-agnostic engine ARE exactly this design, intact in code. It still bounds the roadmap's endpoint (controlled real money) and scope (scaling out). Used to keep the deferred clusters out.

- **Commitment:** "Prove settlement first, before the recording pipe."
  - **Source:** `2026-06-20_01-32__project-progress-gaps-priorities`.
  - **Re-test status:** RE-TESTED — commitment confirmed but frame revised.
  - **Evidence:** settlement is now proven by unit tests (`test_settlement`/`test_release`/`test_money_loop`) — the de-risk-the-hard-piece intent is met. **Revision:** the *next* proof is the live pilot (the integration seams, not the exactly-once math), and the "recording pipe" — the Telegram gateway — is now the gating prerequisite for the pilot's real proof flow. Step 3 shows the *first* pilot can defer the gateway via small recordings.

- **Commitment:** "Settlement is backend-agnostic, so the TON rail is a runbook, not a rebuild."
  - **Source:** `devdocs/inquiries/2026-06-17_07-11__ton-rail-custodial-wallet/finding.md` (via the prior roadmap).
  - **Re-test status:** RE-TESTED — commitment confirmed.
  - **Evidence:** the engine's points-vs-crypto difference is confined to the final send, and the Payment model already carries the transaction-reference field. The rail stays a custodial-wallet + operator-send runbook (Step 9), conditional on the backend-agnostic property continuing to hold.

## Next Actions

### MUST

- **What:** Execute M1 (Steps 1-6) — activate the points loop, verify the console, scope the first pilot's tasks small, dogfood solo, run the invited points pilot, and harden from it.
  - **Who:** the founder (+ backend for the harden step).
  - **Gate:** immediate — this is the next work; it needs nothing external.
  - **Why:** it turns the built-but-never-run loop into a *proven* loop at zero financial risk, and produces the demand signal that informs the launch-stance.

- **What:** Decide the launch-stance (Step 7 — controlled real money / public / points-only).
  - **Who:** the founder (a decision, not a build).
  - **Gate:** during M1, before M2 can start.
  - **Why:** it is the one decision that gates the entire real-money half and selects whether the roadmap ends at Step 6 or runs to Step 13.

### COULD

- **What:** Prepare wallet-linkage (Step 8) in parallel during M1.
  - **Who:** backend.
  - **Gate:** any time during M1 (no code dependency).
  - **Why:** removes it from the M2 critical path.
  - **Depends-on:** the launch-stance decision (Step 7). OVERRIDE: adoption-ready independent of the stance only as *preparation* — do not ship it to users until the stance resolves toward real money. Reason: building the field is cheap and reusable; exposing it presumes real money.

- **What:** Set a non-zero `COMMISSION_RATE` for the pilot.
  - **Who:** the founder.
  - **Gate:** optional, during M1.
  - **Why:** exercises the commission path live; a 0% pilot is equally valid, so this is a preference, not a requirement.

### DEFERRED

- **What:** Boot the Telegram gateway (lift the 20MB cap).
  - **Gate:** when pilot or product tasks need long or HD recordings (the bound on Step 3).
  - **Why (if revived):** unblocks large recordings; until then the native 20MB path keeps it off the critical path.

- **What:** The post-MVP graduations — the full dispute system, the clarifier, the AI verdict pre-screen, niche verifications, face-match.
  - **Gate:** each on its own trigger (operator volume saturating; a real quality/trust need; demand).
  - **Why (if revived):** the scale/trust path; entering before launch over-scopes the MVP.

## Reasoning

The compile is verifiable code-fact (the commits, the flags, the 343 tests), so it survived critique at high confidence. The roadmap's load-bearing claims were adversarially tested; the notable verdicts:

- **The inversion SURVIVED, with "stale" made precise.** The strongest objection: calling the priors "stale" discards their still-valid real-money tail. Correction: stale only on "the money loop is the gap / build the flag first"; their tail (launch-stance, wallet, rail, legal floor) is exactly what M2 inherits. So the priors are *behind*, not wrong.

- **"WIRED-NOT-RUN" SURVIVED, sharpened.** Objection: 343 tests mean the loop IS proven, so "not proven" overstates. Correction: the *exactly-once engine* is unit-proven; the *live end-to-end seams* (gateway/file flow, bot, console wiring, real concurrency) are not — and the pilot proves the seams, not the math. The precision prevents both "it's all done" complacency and "the money code is unverified" fear.

- **The native-20MB leaner pilot SURVIVED, bounded.** Objection: screen-recordings often exceed 20MB, so the pilot would need the gateway anyway. Correction: a short, modest-resolution recording fits under 20MB, and the founder controls pilot-task design — so it's a real de-risk *for small recordings only*; the gateway returns the moment recordings grow. Presented with that bound, not as "the gateway is eliminated."

- **The dogfood SURVIVED, with the invited pilot kept mandatory.** Objection: a solo run masks multi-user bugs. Correction: the dogfood catches the technical seams cheaply, but the invited pilot is still required for the multi-user reality — sequenced, not substituted.

- **The phased shape SURVIVED, constrained to one numbered list.** Objection: making the step-count conditional dodges the literal "10-15 steps" ask. Correction: deliver one definite 13-step numbered list, grouped M1/M2, with the launch-stance as an explicit fork — the phasing adds information without making the list vague.

- **The operator-as-dispute-system SURVIVED, scope-bound.** Objection: the operator can't catch every bad actor — a fraud hole. Correction: at the controlled launch (capped, invite-only, operator-in-every-loop), the operator-mediated reversal in the claw-back window is sufficient and right-sized; the full dispute system is the volume-gated graduation.

- **KILLED — re-listing the money-loop builds as steps.** The whole point of the compile is that those are done; listing "build settlement/verdict/funding" would re-list existing work.

- **KILLED — skipping the pilot to launch straight on real money.** Runs irreversible money against an unproven loop; only a caveat-bound founder choice (safety gate + low cap), never a default.

- **KILLED — building the full dispute system before launch.** Over-scoping; the operator-mediated reversal is right-sized for the controlled launch.

## Open Questions

### Blocked
- **The true market-demand signal** is blocked on a wider (non-friendly) pilot — M1's invited pilot gives only a preliminary read.
- **The custodial-wallet key-handling and the legal/ToS content** (Steps 9-10) need real TON credentials and legal input, both outside the code, both gated on the launch-stance (Step 7).

### Refinement Triggers
- **If Step 3's pilot tasks need long/HD recordings**, the gateway re-enters the critical path — re-sequence M1 to boot it before the pilot.
- **If the launch-stance (Step 7) resolves to "points-only,"** M2 (Steps 8-13) is deferred and M1 becomes the shipped product until the stance changes.
- **If the settlement engine is found not to be backend-agnostic when Step 9 begins**, the TON rail reverts from a runbook to a real on-chain build — re-estimate at that point.

### Monitoring
- **Whether the one-operator manual review becomes a bottleneck** is observable once the pilot runs with real volume; that's the trigger to consider the AI verdict pre-screen.
- **Whether operator-mediated reversal stays sufficient** is observable as real-money volume grows; saturation is the trigger for the full dispute system.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
compile what is done so far , and create 10-15 steps to launcahble MVP,
```

</details>
