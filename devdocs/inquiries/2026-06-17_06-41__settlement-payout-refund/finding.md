---
status: active
model: claude-opus-4-8[1m]
effort: high
impacted_by: devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/finding.md
---
# Finding: Settlement — Payout + Fee, or Refund

## Question

This inquiry is a deep-dive of one concept from Crowdjump's minimal-launch plan. Crowdjump is a Telegram-based marketplace where task posters (**Launchers**) pay verified humans (**Jumpers**) in crypto to perform small digital tasks. The money loop has three stages: **funding** (the Launcher's budget is deposited and held in escrow — covered by a prior inquiry), **settlement** (this one), and **withdrawal** (a Jumper cashes their earnings out to their own wallet — a separate prior inquiry). Settlement is the middle stage: the moment held escrow is actually released.

The question: **how should settlement work** — when a Jumper's work is judged "verified," they should be paid the budget minus the platform's commission; when it's "rejected" or the task expires, the Launcher should be refunded. How does that release happen, safely and exactly once?

The starting sketch (the Launcher's raw request that opened this inquiry): at launch an operator clicks pay/refund and the platform signs the send; a simpler form is the operator sending from a wallet app by hand and marking it settled; it graduates to automatic release on the verdict when trust and volume warrant. The request named the crux directly: **"this is the piece where money-safety concentrates — no double-release; idempotent on the held balance."**

The goal was a design spec serving four things: **money-safety** (releasing held money is the most expensive place to have a bug — a double-release or a wrong-release loses real money), **ship-readiness** (settlement is the *exit* of the money loop — without it, no Jumper is ever paid and no Launcher is ever refunded), **trust-fairness** (the marketplace's core promise: the Jumper reliably paid on verified, the Launcher reliably refunded otherwise), and **operational-simplicity** (operator-driven at launch, automatic later).

The settled frame this inquiry worked inside (decided in prior inquiries, not re-opened here): public real-money launch with amounts starting small; a `SETTLEMENT_BACKEND = off | points | real_crypto` config switch; a custodial platform hot-wallet; one rail (coin/network) per task, TON first; and a two-phase hold on the outbound payout (a Jumper's paid balance is held for a window before it becomes withdrawable).

## Update (2026-06-18) — Reconciled with the Telegram-bot-architecture inquiry

A later inquiry, `devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/finding.md`, refined the bot↔backend architecture this settlement design runs on. It **confirms this finding** — no correction — with one boundary clarification:

- **The architecture:** the Telegram bot is a **thin frontend (a pure API client)**; all settlement logic — the release engine, the exactly-once gate, the ledger ops — lives in our **backend**. The platform self-hosts a **Telegram gateway** (the Local Bot API Server) handling **Telegram I/O only** (messages + files).
- **The boundary it clarifies:** settlement's **refund-send** — the only irreversible on-chain act this finding owns — is a **TON-rail operation the backend signs and broadcasts**, *not* something the bot or the Telegram gateway performs. The operator pay/refund surface the bot shows is a thin frontend view; the release decision, the unique-constraint + row-lock gate, and the refund-send all execute in the backend, against the TON rail. The Telegram gateway never touches a crypto send.

## Finding Summary

- **The core reframe:** settlement is a **pure ledger state-machine, not a payment.** Releasing a slot is an atomic transition on the platform's money ledger (held → released), not the act of sending coins. This single reframe is what makes money-safety tractable.

- **The deep insight:** the boundary question ("where does settlement stop?") and the money-safety goal turn out to be **the same decision.** Keeping settlement a ledger operation — not an on-chain send — is *also* the safest design, because it defers the one irreversible step (the on-chain send) to the latest, most-guarded point.

- **Payout and refund are asymmetric.** A **verified** Jump credits the Jumper's *internal balance* with a `PAYOUT` (their pay) + a `COMMISSION` row (the platform's cut) — and stops there; the actual coins are sent later by the separate **withdrawal** concept. A **rejected/expired** Jump triggers a **refund-send** to the Launcher's funding wallet — because a Launcher, unlike a Jumper, has no internal balance to credit. So the refund-send is **the only irreversible, on-chain act settlement owns.**

- **The unit of settlement is the slot, not the task.** A task with 20 slots settles up to 20 times, one per Jumper's claim (a `Jump`) as each is verified or rejected. **Partial settlement is the normal state**, not an edge case. This is grounded in the existing `Jump` model, which already carries the per-slot verified/rejected verdict.

- **Exactly-once must be enforced by the database, not by vigilance.** "No double-release" is achieved structurally: the release is a *terminal state transition*, guarded by a **unique constraint on the release ledger key** (so the database itself rejects a second release) **plus a row-lock** on the held escrow. This is the inquiry's one load-bearing refinement — the innovation said "idempotent by construction" without specifying *how*, and the critique pinned that *how*.

- **Everything reuses what already exists.** The `Payment` ledger already defines `PAYOUT`, `COMMISSION`, and `WITHDRAWAL` as distinct types with a *derived* balance (verified in code); the `Jump` model already carries the verdict; the operator role already exists. Settlement is a **thin orchestration** over storage that is already there — no new money tables.

- **Commission is taken at payout** (held = budget; the `PAYOUT` + `COMMISSION` rows sum to the slot's budget), which resolves a question the funding inquiry left explicitly blocked on this one.

- **Two staged decisions:** at launch an **operator authorizes each release**; it graduates to **automatic release on the verdict** — but that graduation is a *risk* decision gated on how trustworthy the verdict is (the false-verified rate), **not merely a volume threshold.**

- **Points-first ships almost everything.** The whole release lifecycle (verdict → release → ledger → status) is identical in the `points` backend and the `real_crypto` backend — **only the refund-send differs.** So `points` settlement ships the entire release engine + gate + ledger + operator surface with zero on-chain send, and turning on `real_crypto` adds essentially just the refund-send.

## Finding

### Why this question matters, and where it sits

Funding puts the Launcher's money into escrow; withdrawal takes a Jumper's earnings off-platform. Settlement is the hinge between them — the act that decides the escrowed money's fate. A funded task whose work is done but never settled is dead money; a settlement that pays the wrong party, or pays twice, is a direct, unrecoverable loss. That is why the Launcher's own sketch said money-safety "concentrates here."

### The reframe: settlement is a ledger state-machine, not a payment

The sketch's mental model — "the operator clicks pay, the platform signs the send" — bundles two things that are actually separate: the *decision/recording* of a release, and the *on-chain movement* of coins. The central move of this inquiry is to pull them apart.

Settlement is the **release of a held escrow slot** — a state transition on the platform's `Payment` ledger, from `held` to `released` (paid) or `refunded`. It is triggered by a verdict, it records ledger rows, and it is reversible up to a point. It is **not**, in itself, the act of sending coins on-chain.

This is not a wordgame; it is what the existing schema already says. The `Payment` ledger defines `PAYOUT` and `WITHDRAWAL` as *distinct* types, and there is *no stored balance column* — a Jumper's balance is **derived** by summing their completed `PAYOUT` credits minus their `WITHDRAWAL`s. So a `PAYOUT` is a ledger credit (internal); a `WITHDRAWAL` is the coins leaving (external). They were always two different operations. (This mirrors how a payment processor like Stripe separates an internal "balance transaction" from an external "payout" to a bank.)

### The deep insight: the boundary and money-safety are the same decision

The load-bearing question this inquiry had to answer was: *does settlement stop at the ledger credit, or does it include the on-chain send?* The user's "platform signs the send" pulled toward "include the send."

It resolves firmly to **ledger-only for payouts**, for two independent reasons that turn out to be one:

1. **The two-phase hold requires it.** The settled frame holds a Jumper's *paid* balance for a window before it can be withdrawn. You cannot "hold" an irreversible on-chain send — once coins are sent, they're gone. So the thing being held must be an *internal balance*, which means settlement must credit a balance, not send coins.

2. **Money-safety prefers it.** A ledger credit is correctable (an operator or a compensating entry can fix a mistake); an on-chain send is not. By keeping settlement a ledger operation, the design **defers the single irreversible step** (the on-chain send) to the latest, most-guarded point — the withdrawal, which has its own two-phase-hold guard.

These are the same decision. "Where settlement stops" and "how settlement stays safe" have the same answer: **stop at the ledger; let the send happen later, elsewhere, once.** That is the finding's central realization.

### The payout/refund asymmetry

The two branches are not symmetric, because the two parties are not symmetric:

- A **verified** Jump: the Jumper *accrues earnings*, so settlement credits their **internal balance** — a `PAYOUT` row (their pay) plus a `COMMISSION` row (the platform's cut). No coins move. The coins leave later, when the Jumper withdraws (a separate concept).

- A **rejected or expired** Jump: the Launcher is *getting their money back*, and a Launcher has no internal balance to accrue into (Launchers don't earn). So the refund is an **on-chain send** back to the wallet that funded the task — reusing the captured funding-sender address (with an operator override for the awkward case where the original deposit came from an exchange's wallet).

The consequence is sharp: **the refund-send is the only irreversible, key-touching act settlement owns.** All of settlement's custodial-key risk — the risk that concentrates in any custodial system — sits in that one low-frequency branch. The high-frequency path (verified payouts) never touches the signing key at all. That is why the design treats the refund-send as the most-guarded step: an operator signs it at launch, it is the last thing to be automated, and it is the one piece with an external dependency (the rail's outbound send, which must be validated the same way the funding inquiry quarantined its wallet APIs).

### The money-safety core: exactly-once by the database

The user's stated fear is double-release. The design answers it **structurally**, not by careful checking.

A "check before paying" ("has this slot been paid?") races: under ordinary database isolation, two concurrent release attempts can both read "not yet paid" and both pay. A check is not a guard.

Instead, the release is made a **terminal, one-way state transition**, enforced at the database level:

- A **unique constraint on the release ledger key** (e.g. one release row per `(jump_id, payment_type)`). The database itself rejects a second release insert for the same slot — exactly-once becomes a property of the schema, not of the code's vigilance.
- A **row-lock** (`SELECT FOR UPDATE`) on the slot's held escrow for the read-decide-write, so the branch decision (pay vs refund) is serialized under concurrency.
- An **err-toward-NOT-released** default: on any doubt, leave the slot held. This is the release-side mirror of the funding inquiry's "err toward not-funded," and it rests on the same asymmetry — a false *release* is an unrecoverable loss, a false *hold* is a recoverable delay an operator clears.

Pinning this database mechanism is the inquiry's one genuinely load-bearing refinement. The innovation correctly said "make exactly-once a property of the state machine, not a check," but stopped at the principle; the critique insisted on the concrete mechanism, because "by construction" is only true once the constraint and the lock are actually specified.

### Per-slot, partial settlement, and disputes

Because each `Jump` (a Jumper's claim on one slot) is verified or rejected independently, settlement is **per-slot**, and a task moves through `funded → settling → settled` as its slots resolve. Partial settlement — some slots paid, some refunded, some still open — is the normal mid-life state.

A verdict that flips *after* a slot has settled is handled as a **compensating ledger entry** (a balanced correction), not an "un-pay." This is clean only while the money is still in the Jumper's internal balance — i.e., **before they withdraw.** That makes a real constraint on the (out-of-scope) two-phase-hold: **the hold window must be at least as long as the dispute window**, or a reversal after withdrawal becomes an unrecoverable debt.

### Authorization: operator now, automatic later — but gated on trust

At launch, an operator authorizes each release (and signs the refund-send), reusing the existing operator role. The sketch's two launch forms — "operator clicks, platform signs" and "operator sends from a wallet app and marks it settled" — are both supported; they differ only in who executes the on-chain send.

It graduates to **automatic release on the verdict**. Mechanically this is a *trigger-flip*: the exactly-once gate is identical; only *who fires it* changes (the verdict instead of the operator), and the operator becomes the exception-handler for disputes. But the graduation is a **risk decision, not a volume milestone**: auto-releasing means a wrong or gamed verdict auto-loses money with no human in the loop. So automatic release is safe only once the verdict is trustworthy enough — i.e., gated on the false-verified rate, which settlement cannot measure itself (the verdict comes from the upstream verification component). Until that's known, operator-gated release is the safe default.

### Points-first: almost the whole thing, with no coins

In the `points` backend, settlement is a trivial internal transfer (debit escrow, credit points), with no send and no finality wait. The important observation is that the **release lifecycle is identical** in points and crypto — the gate, the ledger ops, the per-slot accounting, the operator surface are all the same; **only the refund-send differs** (points refunds are internal; crypto refunds are on-chain).

So `points` is the **mock-money build/test backend** (the same role the funding inquiry assigned it): it ships the entire release engine end-to-end with zero on-chain risk, and turning on `real_crypto` adds essentially just the refund-send. As with funding, this is a build/test strategy — **not** a real-money-launch deferral; the user wants real money, and real-money settlement still needs the refund-send and a real-coin-backed balance.

### The buildable pieces

The design decomposes into six pieces plus the pinned mechanism, in dependency order:

- **Tier 0 (substrate):** the **Task settle-status + per-slot accounting** and the **settlement ledger ops** (the `PAYOUT`/`COMMISSION`/refund rows on the existing `Payment` table, commission-at-payout).
- **Tier 1 (the core):** the **release engine + exactly-once gate** (consuming a resolved `Jump`), with the **database exactly-once mechanism** pinned (the unique constraint + row-lock).
- **Tier 2 (hang off the core):** the **refund-send** (the one outbound piece, validating the rail's send seam), the **release authorization + operator UX**, and the **points-settlement path**.

The companion route-map (`routelister.md`, kept in this inquiry's folder) enumerates these plus the sharpening routes as 11 typed onward routes.

## Inherited Commitments Re-test

This inquiry's framing (`_branch.md`) declared a Synthesis Trigger: its settlement design depends on commitments inherited from the task-funding finding (`devdocs/inquiries/2026-06-17_02-26__task-funding-escrow-hold/finding.md`, the inbound counterpart) and the wallet-linkage finding (`devdocs/inquiries/2026-06-17_02-02__wallet-linkage/finding.md`, the outbound destination model), within the launch finding's settled frame. Each was re-tested, not absorbed.

- **Commitment:** "Settlement is a ledger-internal transfer from a task's escrow to a Jumper's earned balance" (the seam this concept implements).
  - **Source:** task-funding finding.
  - **Re-test status:** RE-TESTED — commitment confirmed but frame revised.
  - **Evidence:** Confirmed for the **payout** branch (escrow → the Jumper's internal balance, a `PAYOUT` row; verified against `PaymentType` in code). Frame-revised for the **refund** branch: a Launcher has no internal balance, so a refund is a ledger debit **plus an on-chain refund-send**, not a balance transfer. The seam holds; the destination differs by branch.

- **Commitment:** A Jumper's payout accrues to an internal balance; withdrawal (cashing out) is a separate step.
  - **Source:** wallet-linkage finding.
  - **Re-test status:** RE-TESTED — commitment confirmed and strengthened.
  - **Evidence:** The codebase has `PAYOUT` (a credit) and `WITHDRAWAL` (the send) as *distinct* `PaymentType` members with *no balance column* (balance is derived). This is direct schema evidence that settlement (which writes `PAYOUT`) is not withdrawal (which writes `WITHDRAWAL`), with the two-phase hold sitting between them. The commitment is not just preserved; it is what makes the whole ledger-only reframe sound.

- **Commitment:** Err toward not-doing-the-irreversible-thing (funding's "err toward not-funded").
  - **Source:** task-funding finding.
  - **Re-test status:** RE-TESTED — commitment confirmed.
  - **Evidence:** Transfers to the release side as **err-toward-not-released**: a false release is unrecoverable, a false hold is a recoverable operator action. It is the same asymmetry that justified the strict funding gate, applied to the strict release gate.

- **Commitment:** Commission is taken at payout (held = budget), left explicitly blocked on this settlement inquiry.
  - **Source:** task-funding finding (its open question).
  - **Re-test status:** RE-TESTED — commitment confirmed and resolved.
  - **Evidence:** At each verified Jump, settlement writes a `PAYOUT` (the Jumper's pay) + a `COMMISSION` row (the cut), together accounting for the slot's budget; `COMMISSION` is a distinct existing `PaymentType`. This discharges the funding finding's blocked question. (The commission *rate / who-bears-it* stays open and is set elsewhere — see Open Questions.)

- **Commitment:** Refunds go to the funding sender, with an operator override for exchange-originated deposits.
  - **Source:** wallet-linkage finding.
  - **Re-test status:** RE-TESTED — commitment confirmed.
  - **Evidence:** The refund branch sends to the captured funding-sender address, with the inherited operator-override for the case where that address is an exchange's wallet rather than the Launcher's own.

- **Commitment:** A two-phase hold sits on the outbound payout (the Jumper's paid balance is held N days before it is withdrawable).
  - **Source:** launch finding (the settled frame).
  - **Re-test status:** RE-TESTED — commitment confirmed, with a new constraint surfaced.
  - **Evidence:** The hold is load-bearing here in a way the prior inquiries didn't surface: it is the **dispute/recovery window** that makes a post-settlement verdict reversal a clean compensating entry rather than an unrecoverable debt. This produces a new constraint *on* the two-phase-hold concept: **its window must be ≥ the dispute window.** The hold's own design stays out of scope.

- **Commitment:** `points` is a mock-money build/test backend, not a real-money-launch deferral.
  - **Source:** task-funding finding (its load-bearing correction).
  - **Re-test status:** RE-TESTED — commitment confirmed and sharpened.
  - **Evidence:** It carries identically into settlement, and sharpens: because the release lifecycle is the same in points and crypto and *only the refund-send differs*, `points` settlement is an unusually clean test backend — it ships the entire release engine minus one piece. Confirmed as a build/test strategy; the real-money launch still needs the refund-send.

## Next Actions

### MUST

- **What:** Build the Tier-0 substrate — the `Task` settle-status + per-slot accounting (`funded → settling → settled`), and the settlement ledger ops on the existing `Payment` table (the `PAYOUT` + `COMMISSION` rows summing to the slot budget; the refund debit).
  - **Who:** the backend (the `Task` model + a settlement service).
  - **Gate:** condition-bound — Tier 0; the release engine writes to it, so it comes first.
  - **Why:** it is the substrate everything writes to; it also closes the money loop's exit (a funded, worked task can finally be paid out).

- **What:** Build the release engine + exactly-once gate, **and pin the database-level exactly-once mechanism** — a unique constraint on the release ledger key (e.g. `(jump_id, payment_type)`) plus a `SELECT FOR UPDATE` row-lock on the held escrow; err toward not-released.
  - **Who:** the backend (the release service + a migration adding the constraint).
  - **Gate:** condition-bound — required before any real release; this is the integrity core.
  - **Why:** this is the user's stated dominant concern (no double-release). "By construction" is only real once the constraint + lock are in place; without them, concurrency double-pays.

- **What:** Ship the `points` settlement path first — exercise verdict → release → ledger → settle-status end-to-end with zero on-chain send.
  - **Who:** the backend (the trivial internal-transfer path).
  - **Gate:** condition-bound — buildable immediately on the Tier-0 substrate.
  - **Why:** it de-risks the entire release engine + gate independently of the chain, the same way `points` funding de-risks funding; `real_crypto` then adds essentially just the refund-send.

- **What:** Build the refund-send for `real_crypto`, and validate its outbound seam (the rail's on-chain send), securing the single signing path it shares with withdrawal.
  - **Who:** whoever integrates the rail's send side (a spike + testnet round-trip).
  - **Gate:** condition-bound — before `real_crypto` handles a real rejected/expired slot.
  - **Why:** the refund-send is settlement's only irreversible, key-touching act; it is the one external dependency and the place custodial-key risk concentrates.

- **What:** Ship operator-authorized release for launch (operator clicks pay/refund, or sends-from-wallet-and-marks); keep automatic release **off** until verdict-reliability is known.
  - **Who:** the backend + a thin admin surface (reusing `OPERATOR_USER_IDS`).
  - **Gate:** condition-bound — operator-gated is the safe launch default.
  - **Why:** money-safety over throughput at launch; a human is the last check on a release until the verdict is trusted enough to automate.

### COULD

- **What:** Build the operator settlement UX — an admin surface listing settle-eligible resolved Jumps with pay/refund/mark actions, plus Jumper "you were paid" / Launcher "refunded" notifications.
  - **Who:** the backend admin surface + the bot.
  - **Gate:** condition-bound — alongside the operator-authorized release.
  - **Why:** it is the operator's launch tool and the trust-fairness surface (closing the loop visibly).

- **What:** Consolidate the unified money-ledger model — funding writes `escrow_hold`, settlement folds it into `PAYOUT`/`COMMISSION` or a refund, withdrawal sends out — as one coherent ledger picture across the three concepts.
  - **Who:** a short design note over the three findings.
  - **Gate:** condition-bound — useful once funding + settlement are both being built.
  - **Why:** it keeps the three money concepts coherent; but build them against the shared *integrity discipline* (err-toward-not-X + idempotency), **not** one literal shared gate function — the predicates genuinely differ.

### DEFERRED

- **What:** Automatic release on the verdict (the operator→auto graduation).
  - **Gate:** observable — revive when the verdict-reliability signal (the false-verified rate from the verification component) is known and acceptable.
  - **Why (if revived):** removes the operator from the high-frequency path; mechanically just a trigger-flip on the same gate.

- **What:** The dispute / re-verdict compensating-entry handling.
  - **Gate:** condition-bound — when a dispute path is actually needed, and once the two-phase-hold window is set (it must be ≥ the dispute window).
  - **Why (if revived):** handles a verdict that flips after settlement as a balanced correction rather than an un-pay.

## Reasoning

The headline architecture — settlement as a pure ledger state-machine — survived critique as the grounded core, and four independent generative lines converging on it (a "state machine not a payment" lens, the "settlement never touches the chain for payouts" inversion, the Stripe balance-transaction-vs-payout transfer, and the one-ledger combination) is the main reason confidence is high. The critique's defense was decisive: strip away the contingent supports (the two-phase-hold, the verdict's trustworthiness, the un-pinned exactly-once mechanism) and the core still stands — release a held slot exactly once, payout→credit / refund→send, on the existing ledger, erring toward not-released — fully grounded in the verified schema and buildable with zero new storage.

**What was rejected, and why:**

- **Settlement-includes-the-on-chain-payout-send** (the literal reading of "the platform signs the send") was killed in sensemaking: it would break the two-phase hold (you can't hold an irreversible send) and contradicts the schema's distinct `PAYOUT` and `WITHDRAWAL` types. Settlement is the ledger credit; the payout-send is the separate withdrawal.

- **Per-task settlement** (settle once when the task completes) was killed: the `Jump` model carries per-slot verdicts, and a single per-task settlement can't express "3 of 20 slots verified, 2 rejected, 15 open." Settlement is per-slot; partial settlement is normal.

- **A read-then-write "has it been paid?" check** was killed: it races under concurrency. Exactly-once must be a database-enforced terminal transition (the unique constraint + lock), not a check.

- **Commission held separately or taken at funding** was killed: the funding inquiry settled held = budget, and a distinct `COMMISSION` row at payout is both auditable and already supported by the schema.

- **Refund to a Launcher balance** (symmetric with the Jumper's payout) was killed: Launchers don't accumulate earnings; a refund must reach their external wallet via the refund-send.

**The corrections the critique forced** (carried into Next Actions) are the most important reasoning to preserve:

- The innovation said exactly-once is "idempotent by construction" but never said *how*. The critique pinned the mechanism (unique constraint on the release key + row-lock). This is the inquiry's single load-bearing refinement, because it is exactly where the user's stated concern lives.

- The innovation framed auto-release as a harmless "trigger-flip." The critique sharpened it: graduating to automatic release is a *risk* decision gated on verdict-reliability, not a volume milestone, because automatic release means a bad verdict auto-loses money. This connects to the one quarantined frame-premise — settlement trusts a verdict it cannot itself verify.

- The innovation's "one shared release-gate primitive" was split: "one unified ledger" survives (schema-grounded), but the gates of funding and settlement check genuinely different facts (chain facts vs ledger facts), so they share an integrity *discipline*, not one literal function.

## Open Questions

### Monitoring
- **The verdict-reliability signal** — the false-verified rate of the upstream verification component. Observable once verdicts flow. It gates the operator→auto graduation: automatic release is only safe once a wrong verdict is rare enough to auto-lose money on. Until then, operator-gated release stands.

### Blocked
- **The commission rate and who bears it** — whether the Jumper's `you_earn` is net of commission, or commission is the slack between `total_budget` and `you_earn × num_jumpers`. This is set elsewhere (out of scope here); the ledger shape (a distinct `COMMISSION` row at payout) accommodates whichever policy is chosen.
- **The two-phase-hold window vs the dispute window** — settlement requires the hold window to be at least the dispute window (so a reversed verdict is recoverable before withdrawal). The hold's own duration is set by the two-phase-hold concept; this finding contributes the constraint, not the value.

### Refinement Triggers
- **The auto-release decision re-opens** when the verdict-reliability signal is known and judged acceptable (revives the deferred automatic-release graduation).
- **The refund-send re-opens / unblocks** when the rail's outbound send API is validated (the one external dependency, the same quarantine shape as the funding inquiry's wallet APIs); the operator-executed refund is the floor until then.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
now Settlement (payout + fee, or refund) — on a "verified" verdict the Jumper is paid the budget minus commission; on "rejected"/expiry the Launcher is refunded. Launch: the operator clicks pay/refund; the platform signs the send. Simpler: the operator sends from a wallet app and marks it settled. Graduates: automatic release on verdict when trust/volume warrants. This is the piece where money-safety concentrates (no double-release; idempotent on the held balance). 

dive into this one
```

</details>
