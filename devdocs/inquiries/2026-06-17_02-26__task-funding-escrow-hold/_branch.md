# Branch: Task Funding + Escrow-Hold

## Source Input

The user's raw request, preserved verbatim (also in `articulate_simple.md`'s `## User Input`):

```text
Task funding + escrow-hold — the Launcher's budget is held against a specific task. Launch: platform hot-wallet; the TON transfer "comment" carries the task id so the deposit is matched automatically. Simpler: the operator confirms each deposit by hand. Graduates: when deposit volume outgrows manual/comment matching.

now lets dive deep into this one
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-17_02-26__task-funding-escrow-hold/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** Item A — "Deep-dive task funding + escrow-hold"
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none

## Question

**Item A (literal-statement):** "Task funding + escrow-hold — the Launcher's budget is held against a specific task. Launch: platform hot-wallet; the TON transfer 'comment' carries the task id so the deposit is matched automatically. Simpler: the operator confirms each deposit by hand. Graduates: when deposit volume outgrows manual/comment matching. Now let's dive deep into this one."

**What KIND of ask this is (MQ1, verdict-axis — preserved as ambiguities):**
- `deliverable kind`: fully **specify** the concept **vs** **decide** the open sub-questions (the deposit→task matching mechanism; when a task counts as funded) **vs** **decompose** to buildable pieces **vs** **stress-test** the failure modes.
- `"concept" scope`: the **deposit→task reconciliation** mechanism **vs** the **escrow-hold state model** **vs** the **Launcher funding UX** **vs** all three.

**What action-endpoint is plausible (MQ3, intent-axis WHAT — preserved as ambiguities):**
- a **design spec covering the nuances** **vs** a **matching-mechanism decision** (TON transfer-comment/memo vs a unique per-task deposit address vs an internal points-debit vs both) **vs** a **build decomposition** **vs** a **reconciliation-risk map**;
- `which funding`: **points-funding** (likely trivial) **vs** **real-crypto-funding** (the deposit-matching problem — the load-bearing complexity).

## Goal

**Deliverable shape (Deconstruct):** a **deep design spec of task funding + escrow-hold** — the **deposit→task reconciliation** mechanism (comment/memo vs per-task address vs internal), the **escrow-hold state model** (how a task moves to `funded`; held-until-settlement; its relationship to the internal-balance `Payment` ledger from the wallet-linkage finding), the **Launcher funding flow** on bot+web, **points-vs-crypto** funding, and the **edge cases** (wrong / partial / over / late / double deposit; unfunded-task expiry; refund path; who-pays-gas; on-chain confirmation/finality). Bounds: the inbound funding + hold side, within the settled public-real-money / `off|points|real_crypto` / custodial / TON-first / two-phase-hold frame.

**What motivations a good answer might serve (MultiDepth WHY-axis — preserved as ambiguities):**
- `ship-readiness` — funding is the **entry to the entire money loop**; no funded task, no payout.
- `money-integrity / correctness` — matching a deposit to the **wrong** task, or marking `funded` before funds are confirmed-final, **corrupts escrow** — an integrity problem.
- `conversion` — the Launcher's **first money action**; friction here loses Launchers before any task runs.
- `de-risk-reconciliation-complexity` — deposit-matching is the classic crypto-funding hard problem; the comment-memo sketch hides finality / partial / double / late nuances.

**Context a good answer needs (MQ2, context-need — preserved as ambiguities):**
- `verdict`: the settled frame + the **wallet-linkage finding** (internal-balance/derived-`Payment`-ledger; refund-to-funding-sender; one TON address) + project state (a `Task` model with no funding fields; the `Payment` ledger; "tasks launch unfunded").
- `kinds`: whether the deliverable is a written spec, a resolved decision-set, or a model + endpoints + reconciler + UX.
- `stance`: funding mode — points-funding vs real-crypto-funding vs both (the hard part is `real_crypto`).

**Negative spec — what would explicitly fail (MQ4, boundary-axis):**
- the **settlement / payout** side (C3 — outbound) and the **wallet-linkage / withdrawal** (the prior inquiry — the Jumper's payout destination);
- the **rail's on-chain send** internals (the rail adapter) — though funding uses the rail's **receive/confirm** side;
- **re-deciding** the settlement-backend shape or the launch stance (settled);
- **KYC / identity** (concept C8).

## Considered Articulations

The downstream pipeline operates over this set, not over one chosen reading.

- **Item A — "Deep-dive task funding + escrow-hold":**
  1. **Design-spec-with-nuances (literal):** specify the concept — reconciliation mechanism, hold state model, Launcher flow on bot+web, points-vs-crypto, edge cases — within the settled frame.
  2. **Matching-mechanism-decision-first:** decide how a deposit binds to a task (comment/memo vs unique per-task address vs internal points-debit vs both), justified on integrity, friction, feasibility; the spec follows.
  3. **Money-integrity-first:** no task is `funded` unless the exact amount is confirmed-final and matched to it; design against wrong / partial / over / double / late deposits.
  4. **Build-decomposition:** decompose into the deposit-watcher/reconciler, the escrow-hold state on `Task`, the funding flow, the points path, the refund/expiry — interfaces + dependency order.
  5. **Minimal-throwaway:** specify only the leanest form (operator confirms each deposit by hand; comment-memo as a hint) and name exactly when/why it graduates to an automated watcher / per-task addresses.

## Scope Check

**Question covers goal.** The question (deep-dive task funding + escrow-hold — how a Launcher's budget is deposited, matched to a task, and held) maps onto the deliverable bounds (a funding+escrow design spec within the settled money frame).

**Specific-vs-pattern check:** the input names a specific concept (C2) with a specific sketch (hot-wallet / comment-memo / operator / graduation). Read as the **concept itself, fully** — model + reconciliation + flow + edges — treating the sketch as the starting point, not the scope ceiling.

**Two open axes preserved (not resolved here):**
- **deliverable-shape** — spec-with-nuances vs mechanism-decision vs decomposition vs integrity-map vs minimal-throwaway;
- **the deposit→task matching-mechanism sub-decision** — TON transfer-comment/memo vs unique per-task deposit address vs internal points-debit vs both.

## Synthesis Trigger

This inquiry inherits load-bearing commitments from two prior outputs that its funding design depends on (MQ2's verdict sub-axis named both as needed context):

- `devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/finding.md` — the settled money frame: **custodial** hot-wallet, **`off|points|real_crypto`** settlement, **single rail per task**, **two-phase hold**, **public real-money / start-small**.
- `devdocs/inquiries/2026-06-17_02-02__wallet-linkage/finding.md` — the **internal-balance / derived-`Payment`-ledger** model (forced by the two-phase hold), **refund-to-funding-sender** (which depends on *funding* capturing the sender), and **one TON address covers TON + USDT-on-TON**.

CONCLUDE will require an `## Inherited Commitments Re-test` section. Sensemaking and Critique must actually re-test these — in particular: (a) does the internal-balance/derived-ledger model (designed for the *outbound* payout side) fit the *inbound* funding+hold side, or does funding need a different escrow representation? (b) does **refund-to-funding-sender** hold given how funding actually captures the sender address (and the comment/per-task-address mechanism choice)? (c) does **single-rail-per-task** constrain how funding is matched (the deposit must arrive on the task's rail)?
