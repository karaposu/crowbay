# Branch: Admin Dashboard (meaning layer)

## Source Input

```text
there are things we do manually till we reach to 250 tasks
approving task proof videos
extracting info from attribute proof videos. 

and these are extremely important concepts for this bot to work. 

and also I would like to be manually approve payments, see the users and how much they made, how many tasks they done. Also opened disputes
also when there is dispute, i would like to be able to give back the money as well. 

also how busy the system is, how much coins/points system wallet have (probably we will have multiple wallets)

So we need a admin dashboard logic to enable visibility of all these things.  And it is extremely importnat.

lets dive deep into this meaning layer only, how it should be
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-20_23-09__admin-dashboard-meaning/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** `I1` (the admin dashboard, meaning layer)
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none

## Question

**Literal statement (I1):** Until ~250 tasks Crowdjump runs manually — approving task proof videos, extracting info from attribute proof videos (extremely important for the bot to work). The operator also wants to manually approve payments; see users with how much they made and how many tasks they did; see opened disputes and be able to give the money back on a dispute; and see how busy the system is and how much the system wallet(s) hold (probably multiple wallets). "We need admin dashboard logic to enable visibility of all these things." **Dive deep into the meaning layer only — how it should be.**

**What KIND of ask this carries (MQ1, preserved as ambiguities — do not collapse):**
- `define-the-dashboard's-essence` — what the admin dashboard IS as a concept.
- `enumerate-the-capability-surfaces` — the inventory of what must be visible/actionable.
- `define-the-operator-role` — who the operator IS and their relationship to the system in the manual phase.
- `the-unit-of-the-dashboard` — one unified console vs many concern-specific views (note "multiple wallets").

**What action-endpoint is sought (MQ3, WHAT-axis, preserved as ambiguities):**
- `be-the-manual-engine` (the human performing the not-yet-built automation) ·
- `be-the-observer` (situational visibility) ·
- `be-the-money-authority` (the trusted hand on payouts + dispute reversal) ·
- `be-the-trust-&-safety-officer` (fraud-catching, dispute adjudication).

**MQA joint axis (load-bearing for the whole inquiry):** **DASHBOARD-COHERENCE** — is the dashboard a UNIFIED operator-role (one purpose from which the capabilities derive as facets) or an ENUMERATED capability-bag (independent concerns sharing a screen)? The meaning-layer answer must take a position here; the four MQ3 endpoints are candidate unifying purposes.

## Goal

**Deliverable shape (Deconstruct):** a conceptual model / meaning-layer definition — what the admin dashboard IS and what it is FOR. Kinds: essence/purpose statement · operator-role definition · the entity+action taxonomy at the meaning level · the operator↔system relationship · the coherence position. **Bounds: meaning-layer ONLY**, scoped to the manual cold-start phase (≤ ~250 tasks).

**Motivations a good answer might serve (MultiDepth WHY-axis, preserved as ambiguities):**
- `survive-cold-start` — the human IS the automation that doesn't exist yet.
- `build-trust-&-safety` — a hand on money + fraud-catching at launch; existential for a money marketplace.
- `learn-to-automate` — the manual phase generates the spec for what to automate at 250.
- `liability-control` — real money moving; the operator gates it to bound risk.

**Context the answer needs (MQ2, preserved as ambiguities):**
- **verdict:** relationship to what's ALREADY built — the money loop (settlement, operator verdict trigger, POINTS faucet, fund-at-launch, cancel/closeout), `OPERATOR_USER_IDS`, proof-verification R3; the **dispute path is NOT yet built**. The dashboard sits on top of these.
- **verdict:** whether "250 tasks" is a HARD automation-cutover or a SOFT scaling signal.
- **kinds:** entity types (user/task/jump/proof/payment/dispute/wallet) and action types (approve/refund/extract/view).
- **stance:** throwaway-manual-scaffold vs permanent trust-&-safety console; single-operator vs a multi-operator team.

**Negative spec — what would explicitly FAIL the ask (MQ4 exclusions):**
- The **structural layer** (schema / endpoints / UI / component design) — out of scope.
- The **process layer** (operator step-by-step workflows, build sequence) — out of scope.
- The **automated replacements** for the manual ops — out of scope (the dashboard is the PRE-automation human stand-in).

## Considered Articulations

**Item I1 — the admin dashboard (meaning layer):**
1. **Operator's control room** — the single place a human performs every not-yet-automated function and sees everything needed to do so; essence = "the human stand-in for the automation we'll build at 250."
2. **Trust-&-safety console** — fraud-prevention and money-integrity: the operator's eyes and veto over the money loop, centered on keeping the marketplace honest while small.
3. **Observability surface** — system visibility: a live model of who the users are, what they've earned/done, how busy the system is, what the wallets hold; actions secondary to the seeing.
4. **Settlement / money-authority console** — centered on the money: the trusted hand approving payments and reversing disputes, with multiple system wallets as the accounting backbone; visibility serves the money decisions.
5. **Learning instrument** — operating manually until 250 generates the automation spec; the dashboard makes the manual work observable so its patterns become the automation requirements.
6. **Unified operator-role model** — a single concept ("the operator is the marketplace's manual trust + settlement + verification engine during cold-start") from which the whole capability-set derives as facets, not as an enumerated bag.

## Scope Check

**Question covers goal.** The Question (meaning of the admin dashboard, with its essence/endpoint ambiguities) maps onto the Goal's deliverable (a meaning-layer conceptual model) within the stated bounds (meaning-only, manual phase). The MQ4 exclusions (structural / process / automation layers) are honored — the inquiry stays at the meaning plane.

**Specific-vs-pattern check:** the statement points at SPECIFIC capabilities (proof approval, attribute extraction, payment approval, user/earnings/task views, disputes+refund, busyness, wallets). The user's framing ("admin dashboard logic ... for all these things", "how it should be") asks for the **BROADER PATTERN** those examples illustrate — the meaning-model of the dashboard — not a per-capability spec. **Default applied: address the broader pattern**, treating the enumerated capabilities as the evidence/facets the meaning-model must account for, not as the deliverable itself.

## Layer Commitment

**Trigger present** — the ask targets an artifact (the admin dashboard) for from-scratch meaning-definition ("how it should be"), and MQ1 surfaces `define-the-dashboard's-essence`. The user **explicitly declared the layer**: *"dive deep into this meaning layer only."*

**Primary layer — MEANING.** What the admin dashboard IS as a concept/operation: its essence, the operator-role it defines, the operator↔system relationship, the coherence position (unified-role vs capability-bag), and what motivations it serves. The disciplines adjudicate name/definition/purpose, not artifact shape or procedure.

**Other layers — explicitly OUT of scope for this run** (per MQ4):
- **Structural** — the dashboard's schema/endpoints/UI/views. Out: the user excluded it ("meaning only"); a structural pass is the natural NEXT inquiry once the meaning is fixed.
- **Process** — the operator's workflows + the build sequence. Out: same exclusion; sequencing follows once the meaning + structure exist.

**Sequential plan:** Meaning (this run) → Structural (what the dashboard exposes, as schema/views) → Process (the operator workflows + build order). This run fixes the meaning so the later layers have a stable referent.
