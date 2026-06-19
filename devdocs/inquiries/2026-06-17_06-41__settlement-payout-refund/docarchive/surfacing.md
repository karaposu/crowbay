# Surfacing — Settlement (Payout + Fee, or Refund)

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_06-41__settlement-payout-refund/_branch.md`

Purpose (from `_branch.md` Goal): surface the design elements of **settlement** (the release side — releasing a held `escrow_hold` as **payout-minus-commission** on a verified verdict, or **refund** on rejected/expiry, **safely and exactly once**) across release-trigger / release-state-machine / ledger-ops / idempotency-no-double-release / commission / release-authorization / settlement-boundary / refund / points-vs-crypto / edge-cases, within the settled **custodial · `off|points|real_crypto` · single-rail-per-task · TON-first · two-phase-hold** frame; serving **money-safety / ship-readiness / trust-fairness / operational-simplicity**.

## Mode + Entry

- **Mode:** `possibility` (candidate design elements; grounded in the codebase + the two sibling findings + TON facts). **Entry:** `signal-first`. **Territory:** `abstract-bounded` (the settlement/release concept + the inherited ledger substrate + project anchors). Boundary-discovery **skipped**.
- **Relevance key:** `core` = load-bearing for the design spec · `sub` = a sub-piece · `side` = adjacent/deferrable · `umbrella` = a cross-cutting pivot.

---

## Traversal Trace

| # | Region | Item id | Relevance | Conf | Step note |
|---|---|---|---|---|---|
| 1 | R1 trigger | `T-VERIFIED-PAYOUT` (a "verified" verdict on a submission → release payout to the Jumper) | core | HIGH | the happy-path trigger; consumes the verdict component's output |
| 2 | R1 trigger | `T-REJECTED-REFUND` (a "rejected" verdict → that slot's budget returns to the refund pool) | core | HIGH | the reject trigger; a rejected slot is unconsumed budget |
| 3 | R1 trigger | `T-EXPIRY-REFUND` (task expiry / unfilled slots → refund the unconsumed budget) | core | HIGH | the timeout trigger; ties to the funding deadline + unfilled slots |
| 4 | R1 trigger | `T-PER-SLOT` (settlement is **per-slot / per-submission**, not per-task — a 20-slot task settles up to 20 times) | core | HIGH | **key structural catch:** a task's escrow is released piecemeal as each slot is verified/rejected; partial settlement is the norm, not an edge |
| 5 | R2 state | `S-ESCROW-RELEASE-STATES` (each held slot-amount: held → released(paid) / refunded; terminal, one-way) | core | HIGH | the per-slot release lifecycle |
| 6 | R2 state | `S-TASK-SETTLE-STATUS` (`Task`: funded → settling → settled; with partial-settled) | core | MED | the task-level rollup of per-slot releases |
| 7 | R2 state | `S-SUBMISSION-STATE` (a submission/claim: submitted → verified → paid, or → rejected) | core | HIGH | the per-Jumper claim state that drives the release |
| 8 | R2 state | `S-PARTIAL-SETTLE` (a task with some slots paid, some refunded, some still open) | sub | HIGH | the normal mid-life state of a multi-slot task |
| 9 | R3 ledger | `L-PAYOUT-ROW` (a payout `Payment` row: debit escrow_hold → credit the Jumper's balance, net of commission) | core | HIGH | the core ledger movement; reuses the `Payment` ledger |
| 10 | R3 ledger | `L-COMMISSION-ROW` (a commission `Payment` row: the platform's cut recorded as its own entry) | core | HIGH | commission is a ledger entry, not an implicit subtraction |
| 11 | R3 ledger | `L-REFUND-ROW` (a refund `Payment` row: debit escrow_hold → the funding sender) | core | HIGH | the refund branch's ledger movement |
| 12 | R3 ledger | `L-SETTLE-TRANSFER` (the escrow→balance transfer the task-funding finding defined as a seam — **settlement IMPLEMENTS it**) | core | HIGH | **this concept is the realization of task-funding's named seam** |
| 13 | R3 ledger | `L-DOUBLE-ENTRY` (debit escrow + credit balance + credit commission must sum to zero — balanced) | sub | MED | accounting integrity; the held amount fully accounted |
| 14 | R4 idempotency | `I-EXACTLY-ONCE` (release each held slot-amount **exactly once** — the user's "no double-release") | core | HIGH | **the money-safety core**; the dominant stated motivation |
| 15 | R4 idempotency | `I-RELEASE-GUARD` (a state guard: release only from a `held` state; a released/refunded hold cannot re-release) | core | HIGH | the structural enforcer of exactly-once (the state machine IS the idempotency) |
| 16 | R4 idempotency | `I-IDEMPOTENT-KEY` (keyed on the slot / submission / escrow_hold id — a duplicate release request is a no-op) | core | HIGH | idempotency at the request level (operator double-click; retry) |
| 17 | R4 idempotency | `I-ERR-NOT-RELEASED` (on any doubt, DON'T release — the release-side mirror of funding's err-toward-not-funded) | core | HIGH | **inherited integrity discipline:** false-release = unrecoverable loss; false-hold = recoverable delay |
| 18 | R4 idempotency | `I-CONCURRENCY` (two operators, or operator + auto-release, both firing → a race on the held balance) | core | MED | needs a DB transaction / row-lock on the escrow_hold |
| 19 | R5 commission | `C-COMMISSION-AT-PAYOUT` (held = budget; commission deducted **when the payout settles**, not held separately) | umbrella | HIGH | **resolves the task-funding finding's blocked open question** (commission-in-escrow); must agree across the two concepts |
| 20 | R5 commission | `C-WHO-BEARS-FEE` (does commission come off the Jumper's `you_earn`, or is it added on top to the Launcher's budget?) | core | MED | the `you_earn` model — what the Jumper sees vs what the Launcher pays |
| 21 | R5 commission | `C-COMMISSION-ROUNDING` (rounding the commission on small amounts) | side | MED | start-small amounts make rounding non-trivial |
| 22 | R6 authz | `A-OPERATOR-CLICKS` (operator clicks pay/refund; the platform's hot-wallet signs/executes) | core | HIGH | the launch form |
| 23 | R6 authz | `A-OPERATOR-WALLET` (leaner: the operator sends from a wallet app by hand + marks it settled) | core | HIGH | the simpler launch form; the ledger records a settle the operator executed off-system |
| 24 | R6 authz | `A-AUTO-RELEASE` (graduation: automatic release on verdict when trust/volume warrants) | core | HIGH | the graduation target; removes the operator from the loop |
| 25 | R6 authz | `A-PLATFORM-SIGNS` (the custodial hot-wallet signs the send — the key-custody concentration point) | core | HIGH | where signing-key security concentrates (the custodial risk) |
| 26 | R6 authz | `A-GRADUATION-TRIGGER` (what trust/volume threshold flips operator→auto) | sub | MED | a calibration knob, like funding's finality threshold |
| 27 | R7 boundary | `B-LEDGER-TRANSFER-ONLY` (settlement = escrow_hold → the Jumper's **internal balance**; the on-chain send is the separate withdrawal concept) | umbrella | HIGH | **the load-bearing axis (reading 1)** — fits the inherited two-phase-hold/internal-balance model |
| 28 | R7 boundary | `B-INCLUDES-ON-CHAIN-SEND` (settlement = the on-chain send to the Jumper — the user's "platform signs the send" reading) | umbrella | HIGH | **the load-bearing axis (reading 2)** — but the two-phase-hold says the paid balance is held N days, which an irreversible send can't do |
| 28b | R7 boundary | `B-REFUND-IS-A-SEND` (the **refund** branch, unlike payout, has no Launcher internal-balance to credit → it likely IS an on-chain send back to the funding sender) | core | MED | asymmetry: payout accrues to a Jumper balance; refund returns to the Launcher's external wallet |
| 29 | R8 refund | `RF-REFUND-TO-SENDER` (refund the held escrow to the captured funding sender — inherited from wallet-linkage) | core | HIGH | the refund destination is the funding sender (captured at funding) |
| 30 | R8 refund | `RF-EXCHANGE-OVERRIDE` (operator-override / Launcher-confirmed address for exchange-originated senders) | sub | MED | the inherited exchange-segment hedge |
| 31 | R8 refund | `RF-PARTIAL-REFUND` (some slots filled, some not → refund only the **unconsumed** slots) | core | HIGH | ties to T-PER-SLOT; the refund is per-unconsumed-slot, not all-or-nothing |
| 32 | R9 points/crypto | `P-POINTS-SETTLE` (points backend: a trivial internal points transfer escrow→balance; no send, no finality, instant) | core | HIGH | the degenerate path; the mock-money build/test backend |
| 33 | R9 points/crypto | `P-CRYPTO-SETTLE` (real_crypto: the boundary question is live — ledger transfer vs send) | core | HIGH | where the B-axis actually bites |
| 34 | R10 edge | `E-DOUBLE-VERDICT` (a verdict re-fires / flips after a slot already settled — can't un-pay) | core | MED | settled is terminal; a late verdict-change is an operator/dispute case |
| 35 | R10 edge | `E-SETTLE-FAILED` (the on-chain send or the ledger write fails mid-settlement → a stuck/partial release) | core | MED | the release must be atomic / resumable; a failed send must not lose the held balance |
| 36 | R10 edge | `E-VERDICT-AFTER-EXPIRY` (a verified verdict arrives after the task expired + refunded — conflict) | sub | MED | trigger-ordering: refund and payout race for the same slot |
| 37 | R10 edge | `E-DISPUTE` (a Launcher disputes a verified payout, or a Jumper disputes a rejection → the operator/dispute path) | side | MED | adjacent; a dispute resolution is its own concern, lands on the operator |
| 38 | R11 anchor | `A-PAYMENT-LEDGER` (`Payment` rows: `escrow_hold` exists; **verify** the `payout`/`commission`/`refund` `PaymentType` members) | core | HIGH | the ledger this concept writes to; member-set to confirm in sensemaking/critique |
| 39 | R11 anchor | `A-VERDICT-COMPONENT` (the verification component emitting "verified"/"rejected" — the upstream trigger; the interface IN, not built here) | core | MED | settlement consumes its output; out of scope to build |
| 40 | R11 anchor | `A-OPERATOR-ROLE` (`OPERATOR_USER_IDS` + the clarifier's operator-gated pattern — reuse for pay/refund authz) | core | HIGH | the authz substrate already exists |
| 41 | R11 anchor | `A-TASK-MODEL` (`Task`: status, num_jumpers, you_earn — where settle-status + per-slot accounting land) | core | HIGH | the model that gains settle-state; couples to the funding `funding_status` |
| 42 | R11 anchor | `A-TWO-PHASE-HOLD` (the outbound hold: the Jumper's **paid** balance is held N days before withdrawable — settlement CREDITS it; the hold is downstream) | core | HIGH | **settlement feeds the two-phase-hold**; the hold is the next concept, not this one |
| 43 | R12 UX | `U-PAY-REFUND-SURFACE` (an admin surface listing settle-eligible submissions with pay/refund actions) | core | MED | the operator's launch tool |
| 44 | R12 UX | `U-JUMPER-NOTIFY` (the Jumper is told "you were paid"; the Launcher "you were refunded") | sub | MED | the trust/fairness surface — closing the loop visibly |

---

## State Summary

- **Territory echo:** settlement (the release side) — the trigger (verified→payout / rejected/expiry→refund), the per-slot release state machine, the ledger ops, the no-double-release idempotency core, the commission model, the release-authorization (operator→auto), the settlement-boundary axis, the refund branch, points-vs-crypto, the integrity edges, the anchors; within the settled frame.
- **Purpose echo:** a deep settlement design spec serving money-safety / ship-readiness / trust-fairness / operational-simplicity.

**Coverage map (per region · aggregate relevance):**
- R1 trigger — confirmed · core (the per-slot catch is load-bearing)
- R2 state — confirmed · core (per-slot release lifecycle + task rollup)
- R3 ledger — confirmed · core (settlement IMPLEMENTS task-funding's escrow→balance seam)
- R4 idempotency — confirmed · core-dominant (**the money-safety core lives here**)
- R5 commission — confirmed · core + umbrella (commission-at-payout resolves task-funding's blocked question)
- R6 authz — confirmed · core (operator→auto staging + the custodial signing point)
- R7 boundary — confirmed · umbrella (**the load-bearing ledger-transfer-vs-send axis**)
- R8 refund — confirmed · core (refund-to-sender + per-unconsumed-slot)
- R9 points/crypto — confirmed · core
- R10 edge — confirmed · core (double-verdict, settle-failed) + side (dispute)
- R11 anchors — confirmed · core (Payment ledger, verdict component, operator role, Task, two-phase-hold)
- R12 UX — confirmed · core (operator pay/refund surface) + sub (notify)

**Confirmed out-of-scope (relevant-but-bounded-out):** the verdict/verification mechanism (how "verified"/"rejected" is produced — upstream); the withdrawal/cash-out (the Jumper moving their internal balance off-platform — wallet-linkage, downstream of settlement); the funding/escrow-creation (task-funding, inbound); re-deciding the settlement-backend / commission rate / two-phase-hold duration.

**Concept-names list:** 45 items — 4 trigger, 4 state, 5 ledger, 5 idempotency, 3 commission, 5 authz, 3 boundary, 3 refund, 2 points/crypto, 4 edge, 5 anchors, 2 UX.

**Recency distribution:** all 45 are possibility-mode design elements / platform facts → `{source: none, value: null}`. `{all-regions: {no-mtime-count: 45, total-items: 45}}`.

**Frontier flags (the design pivots for sensemaking):**
- **The settlement-boundary axis** (`B-LEDGER-TRANSFER-ONLY` vs `B-INCLUDES-ON-CHAIN-SEND`) — the load-bearing decision; the inherited two-phase-hold/internal-balance model strongly implies ledger-transfer-only for payout, but the **refund branch** (`B-REFUND-IS-A-SEND`) may be asymmetric (an on-chain send back to the Launcher), and the user's "platform signs the send" keeps includes-send open. Sensemaking must resolve this against the two-phase-hold.
- **Per-slot settlement** (`T-PER-SLOT`) — a task's escrow is released piecemeal as each of its N slots is verified/rejected; partial settlement is the norm. This reshapes the state machine from per-task to per-slot.
- **The idempotency/no-double-release core** (`I-EXACTLY-ONCE` → `I-RELEASE-GUARD` → `I-IDEMPOTENT-KEY` → `I-CONCURRENCY` + `I-ERR-NOT-RELEASED`) — how each prevents a double/wrong release; the state-guard IS the idempotency.
- **Commission-at-payout** (`C-COMMISSION-AT-PAYOUT`) — resolving task-funding's blocked open question (held=budget, commission-at-payout); must agree across the two concepts.
- **The settlement→two-phase-hold seam** (`A-TWO-PHASE-HOLD`) — settlement credits the Jumper's held balance; the two-phase hold (then the withdrawal) are the downstream concepts. Where settlement STOPS bounds this.
- **Settle-failed atomicity** (`E-SETTLE-FAILED`) — a release must be atomic/resumable so a failed send never loses or double-spends the held balance.

**Workspace-populated status:** `{populated: true, populated-at: 2026-06-17_06-4x, extent: 45 design elements across 12 regions, all tagged}`.

---

## Telemetry

- Mode: `possibility` · entry: `signal-first` · sub-phase fired: no
- Cycles: 12 (one per region) · items enumerated: 45 · tagged — core 30, sub 8, side 3, umbrella 4
- Convergence: territory swept at design-element granularity; no item filtered at uncertain-relevance; rejections: none at HIGH-confidence
- Workspace-overload trigger: not fired
- Failure modes checked: Missed-relevance · Surfaced-irrelevance · Over-coverage · Territory-mis-binding · Workspace-overload · Artifact-under-specification · Workspace-artifact-desync · Recency-Equates-Idleness · Recency-Bias-Filter — none fired
- `items_with_mtime`: 0 · `items_without_mtime`: 45
- **Self-assessment verdict: PROCEED**

## Frontier (open for downstream)

- The **settlement-boundary axis** (ledger-transfer-only for payout vs the refund-is-a-send asymmetry vs includes-send) — the central pivot; resolve against the inherited two-phase-hold/internal-balance model.
- **Per-slot settlement** as the unit (not per-task) — reshapes the whole state machine; partial settlement is normal.
- The **no-double-release integrity chain** (`I-*`) — the state-guard-as-idempotency + concurrency lock + err-toward-not-released; the money-safety core the user named.
- **Commission-at-payout** — resolving the inherited blocked question; the `who-bears-the-fee` (`you_earn`) sub-decision.
- **Settle-failed atomicity** + the verdict-trigger-ordering edges (`E-SETTLE-FAILED`, `E-VERDICT-AFTER-EXPIRY`, `E-DOUBLE-VERDICT`) — where a release can be lost, doubled, or raced.
- The **anchors to verify** (the `PaymentType` member-set for payout/commission/refund; the verdict component's interface) — for sensemaking/critique's external-anchor check.
