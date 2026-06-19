# Surfacing — Task Funding + Escrow-Hold

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_02-26__task-funding-escrow-hold/_branch.md`

Purpose (from `_branch.md` Goal): surface the design elements of **task funding + escrow-hold** (the inbound side — how a Launcher's budget is deposited, matched to a specific task, and held until settlement) across reconciliation / hold-state / finality / flow / edge-cases / refund / budget, within the settled **custodial · `off|points|real_crypto` · single-rail-per-task · TON-first · two-phase-hold** frame; serving ship-readiness / money-integrity / conversion / de-risk-reconciliation.

## Mode + Entry

- **Mode:** `possibility` (candidate design elements; grounded in the codebase + TON facts). **Entry:** `signal-first`. **Territory:** `abstract-bounded` (the inbound funding+hold concept + TON substrate + project anchors). Boundary-discovery **skipped**.
- **Relevance key:** `core` = load-bearing for the design spec · `sub` = a sub-piece · `side` = adjacent/deferrable · `umbrella` = a cross-cutting pivot.

---

## Traversal Trace

| # | Region | Item id | Relevance | Conf | Step note |
|---|---|---|---|---|---|
| 1 | R1 matching | `M-COMMENT` (TON transfer comment = task id; auto-match) | core | HIGH | the sketch's launch form; TON natively carries a text comment |
| 2 | R1 matching | `M-TONCONNECT-INITIATED` (Launcher's wallet sends via TON Connect with the comment pre-set) | core | HIGH | **eliminates the missing/wrong-comment error class** — the inbound parallel to @username eliminating paste-error |
| 3 | R1 matching | `M-PERTASK-ADDR` (a unique deposit address per task; the address identifies the task) | sub | MED | the no-memo alternative (needed for chains without comments); heavier (subwallet derivation) |
| 4 | R1 matching | `M-OPERATOR` (operator confirms each deposit by hand) | core | HIGH | the sketch's simpler form; also the inevitable backstop for unmatched deposits |
| 5 | R1 matching | `M-DEEPLINK` (`ton://transfer?address&amount&text=taskid` prefills the comment) | core | HIGH | reduces user error in setting the memo; the bot/web hand it to the Launcher |
| 6 | R1 matching | `M-POINTS-DEBIT` (points funding: debit the Launcher's points balance — no deposit) | sub | HIGH | for the `points` backend the whole reconciliation problem vanishes |
| 7 | R2 hold-state | `S-ESCROW-LEDGER` (held amount = a `Payment` ledger row, type `escrow_hold`) | core | HIGH | **the `Payment` ledger ALREADY defines an `escrow_hold` type** (backbone) — reuse; inbound counterpart of the wallet-linkage internal-balance model |
| 8 | R2 hold-state | `S-TASK-STATUS` (a funding status: unfunded → funding_pending → funded → settled/refunded) | core | HIGH | the `Task` status enum needs a funded state; "launch unfunded" today |
| 9 | R2 hold-state | `S-FUNDED-GATE` (a task goes live to Jumpers only when funded) | core | HIGH | **changes the launch gate** — today tasks launch unfunded; now funding precedes visibility |
| 10 | R2 hold-state | `S-EARMARK` (held funds earmarked to one task; not double-spendable across tasks) | core | MED | escrow integrity — the held amount is committed |
| 11 | R3 finality | `F-WATCHER` (a deposit-watcher polling/subscribing to the platform wallet's incoming txs) | core | HIGH | the automation under M-COMMENT; reuses the rail's receive/confirm side |
| 12 | R3 finality | `F-CONFIRM-FINAL` (mark funded only on finalized, not mempool-seen) | core | HIGH | money-integrity; TON finality ~5s but wait for the masterchain block |
| 13 | R3 finality | `F-IDEMPOTENT-TX` (process each tx hash once — no double-credit) | core | HIGH | watcher idempotency on tx hash |
| 14 | R3 finality | `F-REORG` (TON reorg risk) | side | LOW | low probability; a confirmations buffer covers it |
| 15 | R4 flow | `FL-BOT-FUND` (bot: show amount + deposit target / deep-link; "I've paid" → watcher) | core | HIGH | the primary client |
| 16 | R4 flow | `FL-WEB-FUND` (web: QR / TON Connect / deep-link) | core | MED | the second client; consistent with the bot |
| 17 | R4 flow | `FL-PENDING-UX` ("waiting for your deposit to confirm" state) | sub | HIGH | the latency between send and finalized-funded |
| 18 | R5 edge | `E-MISSING/WRONG-COMMENT` (deposit with no/garbled/wrong comment → can't auto-match) | core | HIGH | the #1 reconciliation failure → the operator queue (M-OPERATOR); TON-Connect-initiated (M2) prevents it |
| 19 | R5 edge | `E-WRONG-AMOUNT` (under → not funded; over → refund excess or credit) | core | HIGH | money-integrity; partial vs overpay handling |
| 20 | R5 edge | `E-LATE` (deposit after the task expired/cancelled → refund) | core | MED | refund-to-sender path |
| 21 | R5 edge | `E-WRONG-RAIL` (USDT deposit for a TON task — single-rail-per-task mismatch) | core | MED | the funding flow must pin the rail + reject/handle cross-rail |
| 22 | R5 edge | `E-DOUBLE` (two deposits for one task → refund the second / credit) | sub | MED | idempotency at the task level, not just tx level |
| 23 | R5 edge | `E-DUST-SPAM` (tiny junk deposits to the platform wallet) | side | MED | filter; don't let them clog the watcher/queue |
| 24 | R6 refund | `R-REFUND-SENDER` (refund to the funding sender — captured at funding) | core | HIGH | **the wallet-linkage commitment: funding MUST capture the sender address — this is WHERE it's captured** |
| 25 | R6 refund | `R-CANCEL-REFUND` (Launcher cancels a funded task before any Jumper → refund held) | core | MED | the held amount returns to the sender |
| 26 | R6 refund | `R-UNFUND-EXPIRY` (an unfunded task that's never funded → expire/cancel) | sub | MED | cleanup; a funding deadline |
| 27 | R6 refund | `R-PARTIAL-REFUND` (some slots filled → refund the rest) | sub | MED | ties to settlement (C3); partial completion |
| 28 | R8 budget | `B-HELD=BUDGET` (the held amount = the task budget = num_jumpers × you_earn) | core | HIGH | what exactly is escrowed |
| 29 | R8 budget | `B-COMMISSION` (is commission funded upfront/held, or taken at payout?) | umbrella | MED | **pivot:** wallet-linkage settlement said payout = budget − commission (taken at payout) → escrow holds the budget, commission deducts at payout (consistent) — confirm |
| 30 | R8 budget | `B-TOPUP` (can a Launcher add slots / top up a funded task?) | side | LOW | incremental funding against one task; defer |
| 31 | R9 anchor | `A-PAYMENT-LEDGER` (`Payment` rows: deposit/escrow_hold/payout/commission — `escrow_hold` exists) | core | HIGH | **the escrow representation is already anticipated** in the backbone schema |
| 32 | R9 anchor | `A-TASK-MODEL` (`Task`: owner, total_budget, you_earn, num_jumpers, status; no funding fields) | core | HIGH | where the funding status + escrow link land; a migration |
| 33 | R9 anchor | `A-OPERATOR` (operator role for manual confirm + the unmatched-deposit queue) | sub | HIGH | reuse `OPERATOR_USER_IDS` |
| 34 | R10 TON | `TON-COMMENT` (native optional text comment on transfers — no per-task address needed) | core | HIGH | why M-COMMENT is viable on TON (unlike memo-less chains) |
| 35 | R10 TON | `TON-JETTON-DEPOSIT` (USDT-on-TON = a jetton transfer; detected differently than native TON) | sub | MED | the watcher must handle jetton transfers + their forward-comment |

---

## State Summary

- **Territory echo:** task funding + escrow-hold (inbound) — reconciliation, hold-state, finality, the Launcher flow, integrity edges, refund/unfund, the budget/commission model, the TON substrate; within the settled frame.
- **Purpose echo:** a deep funding+escrow design spec serving ship-readiness / money-integrity / conversion / de-risk-reconciliation.

**Coverage map (per region · aggregate relevance):**
- R1 matching — confirmed · core (the mechanism pivot)
- R2 hold-state — confirmed · core (the `escrow_hold` ledger row already exists)
- R3 finality — confirmed · core (+ side: reorg)
- R4 flow — confirmed · core (two-client)
- R5 edge — confirmed · core-dominant (money-integrity lives here)
- R6 refund — confirmed · core (R-REFUND-SENDER is the wallet-linkage hinge)
- R8 budget — confirmed · core + umbrella (commission-in-escrow pivot)
- R9 anchors — confirmed · core (Payment ledger + Task model)
- R10 TON — confirmed · core (native comment) + sub (jetton)

**Confirmed out-of-scope (relevant-but-bounded-out):** settlement/payout (C3 — outbound), wallet-linkage/withdrawal (the Jumper destination), the rail's on-chain SEND internals, KYC (C8), re-deciding the settlement-backend/launch-stance.

**Concept-names list:** 35 items — 6 matching mechanisms, 4 hold-state, 4 finality, 3 flow, 6 edges, 4 refund, 3 budget, 3 anchors (Payment ledger / Task / operator), 2 TON.

**Recency distribution:** all 35 are possibility-mode design elements / platform facts → `{source: none, value: null}`. `{all-regions: {no-mtime-count: 35, total-items: 35}}`.

**Frontier flags (the design pivots for sensemaking):**
- **The matching mechanism** (`M-COMMENT` vs `M-PERTASK-ADDR` vs `M-TONCONNECT-INITIATED` vs `M-OPERATOR`) — the core decision; TON-Connect-initiated could eliminate the wrong-comment error class (the inbound parallel to @username).
- **Escrow representation** — a `Payment` `escrow_hold` ledger row (reuse the wallet-linkage internal-balance model) vs a `Task` field; the schema already anticipates the ledger row.
- **Commission-in-escrow** — held = budget (commission at payout) vs held = budget + commission upfront; affects the held amount and must agree with the settlement side.
- **Finality threshold** — confirmations before `funded` (TON is fast but not instant-final).
- **The unmatched-deposit operator queue** — the inevitable manual backstop for missing/wrong-comment deposits; even the automated path needs it.
- **The funded-gate change** — tasks currently launch unfunded; funding-precedes-visibility is a real lifecycle change.

**Workspace-populated status:** `{populated: true, populated-at: 2026-06-17_02-3x, extent: 35 design elements across 9 regions, all tagged}`.

---

## Telemetry

- Mode: `possibility` · entry: `signal-first` · sub-phase fired: no
- Cycles: 9 (one per region) · items enumerated: 35 · tagged — core 21, sub 9, side 4, umbrella 1
- Convergence: territory swept at design-element granularity; no item filtered at uncertain-relevance; rejections: none at HIGH-confidence
- Workspace-overload trigger: not fired
- Failure modes checked: Missed-relevance · Surfaced-irrelevance · Over-coverage · Territory-mis-binding · Workspace-overload · Artifact-under-specification · Workspace-artifact-desync · Recency-Equates-Idleness · Recency-Bias-Filter — none fired
- `items_with_mtime`: 0 · `items_without_mtime`: 35
- **Self-assessment verdict: PROCEED**

## Frontier (open for downstream)

- The matching-mechanism pivot (esp. **TON-Connect-initiated funding** as the wrong-comment-error eliminator) + the **unmatched-deposit operator queue** as the always-present backstop.
- The escrow-as-`Payment`-`escrow_hold`-row reuse (the inbound counterpart of the wallet-linkage internal-balance model — a Synthesis Trigger re-test: does the outbound model fit inbound?).
- The **money-integrity chain**: F-CONFIRM-FINAL → F-IDEMPOTENT-TX → S-EARMARK → exact-amount-match — how each prevents a wrong/early/double `funded`.
- The commission-in-escrow + funded-gate decisions (cross-cutting with settlement + the task lifecycle).
