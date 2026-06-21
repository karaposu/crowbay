# Articulate-Simple — Settlement Engine Design

## User Input

```
[recap: "one engine, that runs many settlements over the life of the platform, each guaranteed to pay exactly once."] lets dive deep into this how it should be and how it shouldnt be and make sure we dont have meaning gaps.

CONTEXT: Crowdjump. The SETTLEMENT ENGINE = the code that, when a task resolves, moves money EXACTLY ONCE — on approve: pay the Jumper (share minus commission) from the Launcher's held funds; on reject/expiry: refund the Launcher. Build item #1 (highest-correctness), against a STUB verdict (operator approve button — no gateway/criterion), backend-agnostic (points/crypto differ only in the final send). SPINE exists: ledger.py (record_payment/credit/balance), settlement_backend.py (off|points|real_crypto), payment.py (Numeric; ESCROW_HOLD/PAYOUT/COMMISSION/DEPOSIT/WITHDRAWAL; tx_ref). Tasks: total_budget / you_earn / num_jumpers; jumps ACTIVE→submitted→verified|rejected|forfeited. Ask: how it SHOULD work, how it SHOULDN'T, surface every meaning gap (unit, commission, refund triggers, exactly-once, hold conservation, atomicity, finality) BEFORE building.
```

---

## Stage 1 — Itemize

- **count:** 1
- **items:** `[I1: "deep-dive the settlement-engine design — how it should be, how it shouldn't be, and surface every meaning gap before building"]`

Should-be / shouldn't-be / gap-audit are three facets of one design-prep deliverable. Keep-together holds.

---

## Item I1 — the settlement-engine design

### Stage 2 — Meta-questions + MQA

**MQ1 (verdict-axis) — what is the user asking for?**
identified-ambiguities-list:
- `ask-type`: a **normative design** (do's + don'ts) / a buildable **spec** / a **MEANING-GAP audit** (the open decisions to settle *before* building — the user emphasizes "make sure we don't have meaning gaps") / **all**.
- `depth`: the engine's **CORE** (exactly-once release) vs the **surrounding decisions** (commission / refund-triggers / unit-of-settlement).

**MQ2 (context-need axis) — what context does the response need?**
identified-ambiguities-list:
- `verdict`: the **existing spine** (ledger / payment-types / settlement_backend) + the **task/jump models** — what the engine *consumes* vs *adds*.
- `kinds`: the **money-flows** (payout / commission / refund) + the **resolution events** (approve / reject / expire / forfeit / partial-fill / cancel) + the **exactly-once concerns** (key / lock / atomicity / idempotency / conservation).
- `stance`: **correctness-first** (money — never double-pay, never pay-and-refund, never over-release) + **points-first** + **launch** (stub verdict, final settlement, claw-back deferred).

**MQ3 (intent-axis, WHAT) — what is the user trying to accomplish?**
identified-ambiguities-list: `[guarantee-money-CORRECTNESS (exactly-once + conservation + atomicity) vs guarantee-COMPLETENESS (every resolution path settles — no money stuck/lost) vs guarantee-BACKEND-AGNOSTICISM vs surface-the-PRODUCT-decisions (commission / refund-policy) — all, with money-correctness + the gap-surfacing emphasized]`.

**MQ4 (boundary-axis) — what is the user explicitly excluding?**
identified-ambiguities-list: `[EXPLICIT exclusions: the verdict/criterion (STUB at launch), the crypto SEND (points/stub), claw-back/reversal (DEFERRED), the gateway; the "how it SHOULDN'T be" anti-patterns are IN scope; design + the gap-list, not full implementation-now]`.

**MQA:** **surface** — irreducible overlap. The load-bearing joint axis is the **MONEY-CONSERVATION INVARIANTS**: (i) each settlement fires **exactly-once**; (ii) the sum of releases **never exceeds the hold** (no over-pay); (iii) **every resolution path eventually settles** (no money stuck/lost). The **should-be IS these invariants**; the **shouldn't-be is their violation**; the **meaning-gaps are the decisions** (commission, refund-triggers, unit) that determine the flows the invariants govern. Named, not collapsed.

### Stage 3 — Deconstruct + MultiDepth

**Deconstruct:** tuple = `(deliverable: a normative design + a meaning-gap audit — the should-be (invariants + flows) + shouldn't-be (anti-patterns) + the open decisions; kinds: prose + the money-flow spec + the exactly-once mechanism + the gap-list with USER-decisions flagged; bounds: the settlement ENGINE — the release logic on the existing spine, stub-verdict, points/backend-agnostic)`. *No late-split.*

**MultiDepth:**
- **literal-statement:** "lets dive deep into this how it should be and how it shouldnt be and make sure we dont have meaning gaps."
- **purpose-motivation-ambiguities (WHY-axis):** identified-ambiguities-list: `[money-correctness-BEFORE-building (the engine moves money — get the invariants right first; the user explicitly fears meaning gaps in the scariest code) vs completeness (no money stuck/lost across all paths) vs avoid-costly-rework (a settlement bug is expensive + reputation-killing) vs build-readiness (a spec clear enough to build without ambiguity)]`.

### Stage 4 — Rephrase (considered articulations)

1. **Invariant-first** — define the money-conservation invariants (exactly-once, hold-never-over-released, every-path-settles) as the should-be; derive the engine + the anti-patterns from them.
2. **Flow-enumeration** — enumerate every resolution path (approve→pay, reject→refund, expire→refund, forfeit→refund, partial-fill→refund-remainder, cancel) + what money moves in each; the gaps are the under-decided flows.
3. **Gap-audit-led** — lead with the open decisions (the commission model; the refund-trigger set; the settlement unit per-jump-vs-per-task) flagged for the user, then the engineering spine.
4. **Mechanism-first** — design the exactly-once mechanism (a unique per-(jump,outcome) key + an atomic DB transaction + a row-lock + idempotent retry) riding the existing ledger.
5. **Full design** — the invariants + the flow-enumeration + the exactly-once mechanism + the commission/refund decisions + the anti-patterns + the gap-list.

---

## Self-Check (LAYER 1, single light pass)

- Mode 1/2 (split): not fired (count=1, one deliverable).
- Mode 4 (missing field): not fired.
- Mode 5/6 (MQ2 axes): not fired (verdict/kinds/stance present).
- Mode 7 (2-shape): not fired — all identified-ambiguities; MQ4 carries explicit exclusions.
- Mode 8 (nature conflation): not fired — MQ3 = WHAT (design endpoints), MultiDepth = WHY.
- Mode 9 (variant drift): not fired — all five preserve deliverable=design+gap-audit, span the invariant/flow/mechanism/decision axes, honor the stub-verdict/no-clawback exclusions.

Friction: low.

## Verdict

**HIGH-PROCEED** — clean, one well-framed item. Carried notes: (1) the load-bearing axis is the **money-conservation invariants** (exactly-once · no-over-release · every-path-settles); (2) the **meaning-gaps are a first-class deliverable** (the user explicitly fears them); (3) the **COMMISSION model is likely the one genuine USER decision** (gross/net, %/flat, from-payout/on-top) — the rest (refund-triggers, exactly-once mechanism, conservation, atomicity, finality) are enumerable/engineering and defaultable, but must be surfaced.
