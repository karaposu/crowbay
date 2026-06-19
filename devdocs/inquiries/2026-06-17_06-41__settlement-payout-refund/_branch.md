# Branch: Settlement — Payout + Fee, or Refund

## Source Input

The user's raw request, preserved verbatim (also in `articulate_simple.md`'s `## User Input`):

```text
now Settlement (payout + fee, or refund) — on a "verified" verdict the Jumper is paid the budget minus commission; on "rejected"/expiry the Launcher is refunded. Launch: the operator clicks pay/refund; the platform signs the send. Simpler: the operator sends from a wallet app and marks it settled. Graduates: automatic release on verdict when trust/volume warrants. This is the piece where money-safety concentrates (no double-release; idempotent on the held balance). 

dive into this one
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-17_06-41__settlement-payout-refund/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** Item A — "Deep-dive the settlement concept (payout/refund release; operator-authorized → auto; idempotent no-double-release)"
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none

## Question

**Item A (literal-statement):** "Settlement (payout + fee, or refund) — on a 'verified' verdict the Jumper is paid the budget minus commission; on 'rejected'/expiry the Launcher is refunded. Launch: the operator clicks pay/refund; the platform signs the send. Simpler: the operator sends from a wallet app and marks it settled. Graduates: automatic release on verdict when trust/volume warrants. This is the piece where money-safety concentrates (no double-release; idempotent on the held balance). Now dive into this one."

**What KIND of ask this is (MQ1, verdict-axis — preserved as ambiguities):**
- `deliverable kind`: fully **specify** the concept **vs** **decide** the open sub-questions (the no-double-release/idempotency mechanism; the operator-clicks-platform-signs vs operator-sends-from-wallet split; the auto-release graduation trigger) **vs** **decompose** to buildable pieces **vs** **stress-test** the money-safety failure modes.
- `"settlement" scope`: the **payout path** (Jumper paid budget − commission) **vs** the **refund path** (Launcher refunded) **vs** the **commission/fee computation** **vs** the **release-authorization model** (operator-clicks / platform-signs / auto) **vs** the **release-boundary** (where settlement stops) **vs** all of these.

**What action-endpoint is plausible (MQ3, intent-axis WHAT — preserved as ambiguities):**
- a **design spec covering the nuances** **vs** a **release-authorization decision** (operator-clicks-+-platform-signs vs operator-sends-from-a-wallet-app-+-marks vs auto-release-on-verdict) **vs** a **build decomposition** **vs** a **money-safety-risk map** (idempotency / no-double-release centered);
- `which settlement`: **payout** **vs** **refund** **vs** **both as one symmetric release mechanism**;
- `where settlement STOPS` (**the load-bearing endpoint ambiguity**): at the **ledger transfer** (escrow_hold → the Jumper's internal balance / the Launcher's refund credit — the seam the task-funding finding named) **vs** **including the on-chain send** (actually moving coins out). "The platform signs the send" pulls toward includes-send; the inherited internal-balance + two-phase-hold model pulls toward stops-at-the-ledger-transfer.

## Goal

**Deliverable shape (Deconstruct):** a **deep design spec of settlement** (the release side of the money loop) — a **release state-machine** (held → released / refunded), the **ledger ops** (escrow_hold → payout + commission, or escrow_hold → refund), an **idempotency / no-double-release guard** on the held balance, the **release-authorization model** (operator-clicks / platform-signs / auto), a **points-vs-crypto** split, and the **operator UX**. Bounds: the settlement (release) side — payout + commission + refund — within the settled frame; **consumes** the `escrow_hold` the task-funding concept produces (the escrow→balance transfer interface it defined); **hands off** the Jumper's credited internal balance to the wallet-linkage/withdrawal concept.

**What motivations a good answer might serve (MultiDepth WHY-axis — preserved as ambiguities):**
- `money-safety / integrity` — the user names this as the dominant motivation: settlement is where held money irreversibly leaves escrow, so a double-release or a wrong-release is the most expensive bug class ("no double-release; idempotent on the held balance").
- `ship-readiness` — settlement is the **exit** of the money loop; funded escrow is dead money until settlement releases it; no settlement → no Jumper is ever paid, no Launcher ever refunded.
- `trust / fairness` — the marketplace's core promise: the Jumper reliably paid on verified, the Launcher reliably refunded on rejected/expiry. Settlement is where the platform keeps or breaks its word.
- `operational-simplicity-at-launch` — operator-authorized release at launch, graduating to auto-release only when trust/volume warrants.

**Context a good answer needs (MQ2, context-need — preserved as ambiguities):**
- `verdict`: the settled frame (custodial · `off | points | real_crypto` · single-rail-per-task · TON-first · two-phase-hold · public-real-money/start-small) + the **task-funding finding** (escrow is an `escrow_hold` `Payment` row; it defined "settlement = a ledger-internal transfer escrow→balance" as a *seam THIS concept implements*; the err-toward-not-X integrity discipline; it left **commission-in-escrow** open and *blocked on this settlement concept*) + the **wallet-linkage finding** (payout accrues to an *internal balance*; withdrawal/cash-out is separate; the two-phase-hold forces internal-balance) + project state (the `Payment` ledger with payout/commission types; the verdict/verification component emitting "verified"/"rejected"; `OPERATOR_USER_IDS`; no settlement built yet).
- `kinds`: whether the deliverable is a written spec, a resolved decision-set, or a model + the release state-machine + the ledger ops + the operator UX + the points path.
- `stance`: the settlement backend — `points`-settlement (a trivial internal transfer) vs `real_crypto`-settlement; AND, within `real_crypto`, whether settlement is the **ledger transfer** (escrow→internal balance) or **includes the on-chain send**.

**Negative spec — what would explicitly fail (MQ4, boundary-axis):**
- the **verdict/verification mechanism** (HOW "verified"/"rejected" is produced — the screen-recording-verification component, upstream of settlement);
- the **withdrawal / cash-out** (the Jumper moving their accrued internal balance off-platform — the wallet-linkage concept) — likely out if settlement = the ledger transfer; this is the same settlement-boundary ambiguity the Question raises;
- the **funding / escrow-creation** (the inbound side — the task-funding concept, already deep-dived);
- **re-deciding** the settlement-backend shape, the commission rate/policy, or the two-phase-hold duration (settled / set elsewhere).

## Considered Articulations

The downstream pipeline operates over this set, not over one chosen reading.

- **Item A — "Deep-dive the settlement concept":**
  1. **Design-spec-with-nuances (literal):** specify settlement fully — the release state-machine (held → released/refunded), the payout-minus-commission and refund computations, the no-double-release idempotency on the held balance, the operator authorization at launch with the auto-release graduation, and the points-vs-crypto split — within the settled frame.
  2. **Money-safety-first:** design settlement as the integrity chokepoint — exactly-once release, idempotent on the `escrow_hold`, no double-release, **err toward NOT-released** (the release-side mirror of the funding gate's err-toward-not-funded) — and let the rest follow.
  3. **Release-authorization-decision-first:** decide who authorizes and who signs each release (operator-clicks-+-platform-signs vs operator-sends-from-a-wallet-app-+-marks-settled vs auto-release-on-verdict) and at what trust/volume threshold the auto-release graduation fires; the spec follows.
  4. **Settlement-boundary-decision-first:** decide where settlement stops — a ledger-internal transfer (escrow_hold → the Jumper's internal balance, the seam the task-funding finding defined) versus settlement-includes-the-on-chain-send — because that decision sets the whole shape and fixes settlement's relationship to the wallet-linkage withdrawal concept.
  5. **Build-decomposition:** decompose settlement into the release state-machine, the ledger ops (escrow→payout+commission / escrow→refund), the idempotency / no-double-release guard, the operator authorization UX, and the points path — with interfaces and dependency order.
  6. **Minimal-throwaway:** specify only the leanest safe form (the operator clicks pay/refund; the platform records the escrow→balance transfer idempotently and exactly once) and name precisely when/why it graduates to automatic release on verdict.

## Scope Check

**Question covers goal.** The question (deep-dive settlement — how a held escrow is released as payout-minus-commission or refund, safely and exactly once) maps onto the deliverable bounds (a settlement design spec within the settled money frame, consuming the escrow_hold and handing off the internal balance).

**Specific-vs-pattern check:** the input names a specific concept (C3) with a specific sketch (operator-clicks/platform-signs · operator-sends-from-wallet · auto-release graduation · idempotent-on-held-balance). Read as the **concept itself, fully** — release model + ledger ops + idempotency + authorization + points-vs-crypto + edges — treating the sketch as the starting point, not the scope ceiling.

**Two open axes preserved (not resolved here):**
- **deliverable-shape** — spec-with-nuances vs money-safety-map vs release-authorization-decision vs settlement-boundary-decision vs decomposition vs minimal-throwaway;
- **the settlement-boundary sub-decision** — ledger-transfer-only (escrow→internal balance; the send is the withdrawal concept) vs settlement-includes-the-on-chain-send (coupled to the points-vs-crypto stance: in `points` there is no send; in `real_crypto` the question is live).

## Synthesis Trigger

This inquiry inherits load-bearing commitments from two prior findings that its settlement design depends on (MQ2's verdict sub-axis named both as needed context):

- `devdocs/inquiries/2026-06-17_02-26__task-funding-escrow-hold/finding.md` — the **inbound counterpart**. It commits to: escrow is an `escrow_hold` `Payment` ledger row; **"settlement is a ledger-internal transfer from a task's escrow to a Jumper's earned balance"** (it defined this as the seam THIS concept implements); the strict err-toward-not-X integrity discipline (the funding gate's "err toward not-funded"); the single unified ledger with an enforced earmark invariant (a task's escrow moves *only* via the settlement transfer); and it left **commission-in-escrow** as an open question **explicitly blocked on this settlement concept** (held = budget, commission-at-payout — to be decided jointly here).
- `devdocs/inquiries/2026-06-17_02-02__wallet-linkage/finding.md` — the **outbound destination model**. It commits to: payout accrues to an **internal balance** (the two-phase-hold forces internal-balance because you cannot hold an irreversible on-chain send); **withdrawal/cash-out is a separate step** (settlement ≠ withdrawal); **refund-to-funding-sender** (the refund branch of settlement uses this, with the exchange-override).

CONCLUDE will require an `## Inherited Commitments Re-test` section. Sensemaking and Critique must actually re-test these — in particular: (a) does **"settlement = a ledger transfer escrow→balance"** hold, or does the user's "the platform signs the send" force settlement to include the on-chain send (which would contradict the two-phase-hold/internal-balance model)? (b) does the **err-toward-not-X** discipline transfer from the funding gate (err-not-funded) to the release gate (err-not-released), and what does "no double-release / idempotent on the held balance" require to enforce it? (c) is **commission-at-payout** (held = budget, commission deducted when the payout settles) the right resolution of the task-funding finding's blocked open question? (d) does **refund-to-funding-sender** (+ exchange-override) carry cleanly into settlement's refund branch?
