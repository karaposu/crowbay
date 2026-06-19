# Branch: Launchable MVP — Next 10 Steps

## Source Input

```text
what is next big steps towards our endgoal. give me next 10 stepts for launchable  MVP
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-19_13-19__launchable-mvp-next-10-steps/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** I1
- **Verdict:** HIGH-PROCEED
- **Flagged conditions:** none

## Question

**Literal statement (I1):** "what is next big steps towards our endgoal[?] give me next 10 steps for launchable MVP."

**What kind of ask this carries (MQ1 verdict-axis ambiguities):**
- An **ordered roadmap** (a sequenced 10-step plan) **vs** an **unordered backlog**.
- **Step-granularity** — a **milestone/epic** vs a **concrete task**.
- The **launch-bar** — the **smallest end-to-end money loop** (launch → jump → proof → verify → settle → withdraw) **vs** a feature-complete product; and **real-money** launch **vs** points-first build/test.
- **Grounded in OUR actual state** (built / designed / unbuilt) **vs** a **generic startup-MVP checklist**.

**What action-endpoints are plausible (MQ3 intent-axis ambiguities):**
- `produce-the-10-step-roadmap` **vs** `decide-the-immediate-next` (pick step 1) **vs** `assess-distance-to-launch`.
- Endpoint: a **planning artifact** **vs** a **go-do-step-1 decision**.

## Goal

**Deliverable shape (Deconstruct):** a **sequenced ~10-step roadmap to a launchable MVP** — an ordered list of big steps (milestones), grounded in the actual project state + the build order, each with what + why; optionally a where-we-are assessment + a "start here" pointer. **Bounds:** the launchable MVP = the smallest end-to-end money loop on the lean/start-small form; the graduations are OUT.

**Why a good answer might be wanted (MultiDepth WHY-axis — preserve as open):**
- `direction/zoom-out` — after a stretch of focused technical work, step back and see the big picture / the path to launch.
- `progress/distance-to-launch` — how *close* is launch, and what closes the gap.
- `prioritization/critical-path` — the RIGHT next things (the critical path), not a random backlog.
- `motivation/the-end-in-sight` — a concrete finite "10 steps to launch."

**Context downstream needs (MQ2 context-need ambiguities):**
- **verdict:** the **actual project state** — BUILT (backbone: auth, tasks, jumps, matching, notifications, identity-verification, the web client; the clarifier-in-progress; the gateway architecture; proof capture+storage; healthchecks) vs DESIGNED-but-UNBUILT (the verification *verdict*; settlement; the TON rail; the money loop end-to-end). Read the findings + code.
- **verdict:** the **MVP definition** (`minimal-launch-concepts`: public real-money, start-small, operator-driven, points as build/test not a launch deferral, single-rail-per-task, TON-first, two-phase-hold).
- **verdict:** the established **build order** (proof-capture → verification → settlement-on-points → rail).
- **kinds:** what a "big step" is — a **component** / an **integration** / an **ops-launch** task / a **trust-polish** task.
- **stance:** **lean-launchable** vs robust; **real money** (not points-only).

**Negative spec / boundary (MQ4):**
- `~10-steps-not-exhaustive`; `MVP-scoped` (graduations OUT — USDT, contract-escrow, auto-release, HA, autoheal, object-storage); `"big"-excludes-trivia`.

## Considered Articulations

- **Item I1 — the 10-step MVP roadmap:**
  1. **The grounded sequenced roadmap:** the next ~10 big steps, ordered by the build order (proof → verify → settle → rail → end-to-end → launch), grounded in built-vs-unbuilt.
  2. **The critical-path-only:** the SMALLEST set of steps that reaches a launchable end-to-end money loop — nothing optional.
  3. **The milestone-level:** 10 big milestones/epics (components + integration + launch-ops), each with what + why.
  4. **The assess-then-plan:** state where we are (built vs unbuilt vs the MVP bar), THEN the 10 steps to close the gap.
  5. **The decision-oriented:** the 10 steps + a clear "start here next" (step 1 = the immediate next thing to build).

## Scope Check

Question covers goal. The question (the next ~10 big steps to a launchable MVP) and the goal (a sequenced, grounded roadmap to the smallest end-to-end money loop) align; the Deconstruct bounds (MVP-scoped, graduations out) match.

**Specific-vs-pattern:** the ask points at *our* specific project, and the goal holds the **grounded-in-our-state** axis (MQA) — the roadmap must be decided by the actual built-vs-unbuilt state + the findings' build order + MVP definition, NOT a generic checklist. Address the specific project state as the primary frame; surface the launch-bar openness (smallest-money-loop vs feature-complete; real-money vs points-first) for the user if it materially changes the 10 steps.

## Synthesis Trigger

This inquiry's roadmap inherits load-bearing commitments from multiple prior findings; CONCLUDE will require an `## Inherited Commitments Re-test` section. The priors and what each commits:

- `devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/finding.md` — the **MVP definition + the build order**: public real-money launch, start-small, operator-driven, `points` as a build/test backend (NOT a launch deferral), single-rail-per-task, TON-first, two-phase-hold; build order proof→verify→settle→rail.
- `devdocs/inquiries/2026-06-17_09-26__proof-capture-storage/finding.md` — proof capture+storage = the standard attachment pattern (Proof record + bytea); **proof capture is the substrate the verdict needs**; verification is next.
- `devdocs/inquiries/2026-06-17_06-41__settlement-payout-refund/finding.md` — settlement = a pure ledger state-machine; **points-first ships almost everything** (only the refund-send differs); operator-authorized release at launch.
- `devdocs/inquiries/2026-06-17_07-11__ton-rail-custodial-wallet/finding.md` — the rail's launch form = **a ledger + an operator runbook with zero platform-side TON code**; the deposit-watcher is the first automation.
- `devdocs/inquiries/2026-06-17_02-26__task-funding-escrow-hold/finding.md` — funding (the Launcher's budget → escrow); the `points` build/test strategy.
- `devdocs/inquiries/2026-06-17_02-02__wallet-linkage/finding.md` — withdrawal (the Jumper cashes out); pay-to-@username with a paste fallback.
- The clarifier findings (`2026-06-12_13-16__clarifier-component-bom`, `2026-06-16_11-45__card-resolution-fold-in`) — the task-consumer LLM (clarify + enforce); **in progress, partially built**.

Each carries commitments the roadmap will rest on (the build order; points-first as a build/test backend; operator-driven launch; the rail-as-runbook; proof-is-done-verification-is-next). Sensemaking and Critique must **re-test** these against the *current* state (e.g., is the build order still right? is points-first still the plan? is proof-capture actually built and verification actually the next gap?), not merely inherit them.

_No Layer Commitment (a project roadmap, not a discipline/protocol/framework artifact)._
