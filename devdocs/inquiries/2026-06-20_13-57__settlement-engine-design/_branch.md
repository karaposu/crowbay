# Branch: Settlement Engine Design

## Source Input

```text
[recap: "one engine, that runs many settlements over the life of the platform, each guaranteed to pay exactly once."] lets dive deep into this how it should be and how it shouldnt be and make sure we dont have meaning gaps.

CONTEXT: Crowdjump. The SETTLEMENT ENGINE = the code that, when a task resolves, moves money EXACTLY ONCE — on approve: pay the Jumper (share minus commission) from the Launcher's held funds; on reject/expiry: refund the Launcher. Build item #1 (highest-correctness), against a STUB verdict (operator approve button — no gateway/criterion), backend-agnostic (points/crypto differ only in the final send). SPINE exists: ledger.py (record_payment/credit/balance), settlement_backend.py (off|points|real_crypto), payment.py (Numeric; ESCROW_HOLD/PAYOUT/COMMISSION/DEPOSIT/WITHDRAWAL; tx_ref). Tasks: total_budget / you_earn / num_jumpers; jumps ACTIVE→submitted→verified|rejected|forfeited. Ask: how it SHOULD work, how it SHOULDN'T, surface every meaning gap (unit, commission, refund triggers, exactly-once, hold conservation, atomicity, finality) BEFORE building.
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-20_13-57__settlement-engine-design/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** [I1]
- **Verdict:** HIGH-PROCEED
- **Flagged conditions:** none. Carried notes — (1) the load-bearing axis is the **money-conservation invariants** (exactly-once · no-over-release · every-path-settles); (2) the **meaning-gaps are a first-class deliverable**; (3) the **COMMISSION model is likely the one genuine USER decision**; the rest are enumerable/engineering but must be surfaced.

## Question

**Literal:** "lets dive deep into this how it should be and how it shouldnt be and make sure we dont have meaning gaps."

One work item — a **settlement-engine design deep-dive**. Ask-type is open (MQ1): a **normative design** (do's + don'ts) / a buildable **spec** / a **meaning-gap audit** (the decisions to settle before building) / all. Depth: the engine's **CORE** (exactly-once release) vs the **surrounding decisions** (commission / refund-triggers / unit).

The action-endpoint (MQ3) spans: guarantee **money-correctness** (exactly-once + conservation + atomicity) / **completeness** (every path settles, no money stuck) / **backend-agnosticism** / surface the **product decisions** (commission/refund) — with money-correctness + the gap-surfacing emphasized.

## Goal

**Deliverable (Deconstruct):** a normative design + a meaning-gap audit — `(the should-be (invariants + flows) + shouldn't-be (anti-patterns) + the open decisions, with USER-decisions flagged)`, bounded to the settlement ENGINE (the release logic on the existing spine, stub-verdict, points/backend-agnostic).

**Why this is wanted (WHY-axis, preserved open):** `[money-correctness-BEFORE-building (the scariest code; the user explicitly fears meaning gaps) vs completeness (no money stuck/lost) vs avoid-costly-rework (a settlement bug is expensive + reputation-killing) vs build-readiness (a spec clear enough to build without ambiguity)]`.

**Context the answer needs (MQ2):**
- `verdict`: the existing spine (ledger / payment-types / settlement_backend) + the task/jump models — what the engine consumes vs adds.
- `kinds`: the money-flows (payout/commission/refund) + the resolution events (approve/reject/expire/forfeit/partial-fill/cancel) + the exactly-once concerns (key/lock/atomicity/idempotency/conservation).
- `stance`: correctness-first (money) + points-first + launch (stub verdict, final settlement, claw-back deferred).

**Joint axis (MQA surface):** the **money-conservation invariants** — (i) each settlement exactly-once; (ii) the sum of releases ≤ the hold; (iii) every resolution path eventually settles. The should-be IS these; the shouldn't-be is their violation; the meaning-gaps are the decisions (commission, refund-triggers, unit) that determine the flows.

**Negative spec (MQ4):** EXPLICIT exclusions — the verdict/criterion (STUB), the crypto SEND (points/stub), claw-back/reversal (DEFERRED), the gateway. The "how it shouldn't be" anti-patterns are IN scope. Design + the gap-list, not full implementation-now.

## Considered Articulations

**Item I1 — the settlement-engine design:**
1. **Invariant-first** — define the money-conservation invariants as the should-be; derive the engine + anti-patterns from them.
2. **Flow-enumeration** — enumerate every resolution path + what money moves; the gaps are the under-decided flows.
3. **Gap-audit-led** — lead with the open decisions (commission model; refund-trigger set; settlement unit) flagged for the user, then the engineering spine.
4. **Mechanism-first** — design the exactly-once mechanism (per-(jump,outcome) key + atomic transaction + row-lock + idempotent retry) riding the existing ledger.
5. **Full design** — invariants + flow-enumeration + exactly-once mechanism + commission/refund decisions + anti-patterns + the gap-list.

## Scope Check

Question covers goal. IN-scope (Deconstruct bounds) = the settlement engine (the release logic, exactly-once, the flows, the conservation invariants) + the gap-audit. OUT-of-scope (MQ4) = the verdict/criterion (stub), the crypto send (points), claw-back (deferred), the gateway, full implementation-now.

**Specific-vs-pattern:** the gap list (unit/commission/refund/exactly-once/conservation/atomicity/finality) is the *checklist to cover*, but the scope is the general settlement-engine design — surface ANY meaning gap, not only the listed ones.

## Relationships
- CONTINUES FROM / RELATED: `devdocs/inquiries/2026-06-20_01-32__project-progress-gaps-priorities/` (build item #1) + `devdocs/inquiries/2026-06-20_02-05__proof-verdict-design/` (the verdict that triggers settlement — stubbed here).
- BUILDS ON: the settlement-backend step-1 spine (committed: ledger + SETTLEMENT_BACKEND flag).
