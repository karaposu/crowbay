---
status: active
model: claude-opus-4-8[1m]
effort: high
---
# Finding: Task Funding + Escrow-Hold

## Question

This inquiry is a deep-dive of one concept from Crowdjump's minimal-launch plan. Crowdjump is a Telegram-based marketplace where task posters (**Launchers**) pay verified humans (**Jumpers**) in crypto to perform small digital tasks. Before any Jumper can be paid, the Launcher's money has to actually be *held by the platform* against that specific task — that is "task funding + escrow-hold," the inbound side of the money loop.

The question: **how should task funding + escrow-hold work** — how does a Launcher's budget get deposited, matched to the right task, and held until the task settles? Concretely: the deposit-to-task matching mechanism, the held-money state model, the Launcher's funding flow on the bot and web clients, how points-funding differs from real-crypto funding, and the integrity / refund / expiry edge cases.

The starting sketch (from the Launcher's raw request that opened this inquiry) was: a platform hot-wallet; the Launcher sends a TON transfer whose "comment" field carries the task id so the deposit auto-matches; an operator confirms deposits by hand as the simpler form; the mechanism graduates when volume outgrows manual/comment matching.

The goal was a design spec serving four things: **ship-readiness** (no funded task → no payout → no product), **money-integrity** (matching a deposit to the wrong task, or marking a task funded before the money is actually final, corrupts escrow), **conversion** (this is the Launcher's first money action — friction here loses Launchers), and **de-risking the reconciliation problem** (deposit-matching is the classic hard part of any crypto-funding system).

The settled frame this inquiry worked inside (decided in prior inquiries, not re-opened here): public real-money launch with amounts starting small; a `SETTLEMENT_BACKEND = off | points | real_crypto` config switch; a custodial platform hot-wallet; one rail (payment coin/network) per task, TON first and USDT-on-TON second; and a two-phase hold on the *outbound* payout side.

## Finding Summary

- **The core reframe:** task funding is, at heart, a **reconciliation problem** — reliably matching an asynchronous, irreversible incoming crypto deposit to the right task — and the strongest way to solve it is to treat funding as **a crypto payment processor** (the Stripe pattern, adapted for crypto's irreversibility).

- **The organizing object is an invoice.** The platform issues an **invoice** — an expected-deposit record `{task, amount, rail, comment, deadline}` — and the Launcher pays it. That one object unifies five things that would otherwise be separate problems: matching (a deposit is matched by *joining* it to its invoice), the funded-gate (the invoice says the exact amount expected), idempotency (each deposit is processed once, keyed on its blockchain transaction hash), expiry (the invoice carries a deadline), and stray-handling (a deposit with no invoice is a stray → refund).

- **The preferred payment path moves the error off the Launcher.** Rather than asking the Launcher to paste an address and a comment correctly, the platform **constructs the exact payment** (address + amount + task-comment) and the Launcher's wallet just approves it — via TON Connect (a wallet-connection protocol). This is the inbound mirror of the outbound side's "@username" cash-out: it eliminates the wrong/missing-comment error class *and* captures the sender's address (needed for refunds). **But this path is quarantined** (see below), so a **comment + deep-link manual path is a first-class fallback, not a rare exception.**

- **A deposit either confirms an invoice or is a stray.** A finalized deposit that matches an invoice → records an `escrow_hold` and flips the task to funded. A deposit that matches nothing → goes to an **operator queue** (the irreducible human backstop) and, once confirmed a genuine stray, is refunded.

- **The funded-gate is strict and errs toward NOT-funded.** A task becomes visible to Jumpers only on a deposit that is **finalized + at-least-the-budget + matched-to-the-task + recorded-once + on-the-right-rail**. The asymmetry is decisive: a falsely-*funded* task is an unrecoverable loss (a Jumper does the work, the platform can't pay), while a falsely-*unfunded* one is a recoverable delay (an operator clears it).

- **Escrow is a ledger row, not a new subsystem** — and this is verified against the actual code: the `Payment` ledger already defines an `escrow_hold` row type (`src/db/models/payment.py:14`). Held money is an `escrow_hold` row; settlement (later, on the outbound side) is then just a ledger-internal transfer from a task's escrow to a Jumper's balance.

- **Two corrections the critique forced on the innovation** (both load-bearing):
  - **Points funding is a build/test backend, not a real-money-launch shortcut.** The minimal-launch plan's "launch on points" idea conflicts with the user's explicit "real people, real money at launch" stance. So `points` ships the whole lifecycle + ledger early and de-risks everything *except* the reconciler — but the real-money launch still needs the crypto reconciler on its critical path. It cannot be deferred.
  - **The TON Connect funding API is unvalidated and stays quarantined.** Whether it can pre-set an immutable comment and return a sender proof was not verifiable from inside this inquiry (no API access). The whole "matching becomes confirmation" win rests on it, so until it is validated, the comment-fallback + operator-queue carry the design.

- **One thing nobody can answer yet:** the **funding-mix ratio** — how many Launchers will fund from a personal TON wallet (can use TON Connect) versus from an exchange (can't; comments get stripped; the sender is the exchange's wallet). This ratio decides whether the TON-Connect path is truly "primary" by volume or whether the "fallback" actually carries the load.

## Finding

### Why this question matters before any of it can be built

Today, in the current dev build, tasks launch *unfunded* — the bot literally tells the Launcher "Escrow funding arrives with the payments component — for now tasks launch unfunded" (`src/bot/texts.py:150`). That is the gap this inquiry closes. Everything downstream — a Jumper accepting a task, doing the work, getting paid — assumes the money is already held. So funding is not a feature bolted on the side; it is the entry to the entire money loop, and the place where the platform's money-integrity is won or lost.

### The reframe: funding is a reconciliation problem, and the answer is a payment processor

The sketch that opened the inquiry — "the Launcher sends a TON transfer whose comment carries the task id" — is one (weak) mechanism for one (central) problem. The central problem is **reconciliation**: an incoming crypto deposit arrives asynchronously and irreversibly, and the platform must answer "*which task does this belong to?*" reliably, every time. Once that is answered, everything else (holding the money, gating the task, refunding) is straightforward bookkeeping.

The strong solution, which emerged by combining three independent lines of reasoning (the Stripe payment-intent pattern, a "combine the pieces into one object" move, and a from-scratch redesign — all converging), is to stop thinking of funding as "watch a wallet and guess" and start thinking of it as **a crypto payment processor**: the platform issues an **invoice** and waits for it to be paid.

The invoice is an **expected-deposit record**: `{task, amount, rail, comment, deadline}`. It is created when the Launcher starts funding, and it is the thing the rest of the system joins against. This single object is what makes the design simple instead of scary, because it unifies five concerns that a naive "watcher + matcher" would handle separately:

1. **Matching** — a deposit is matched by finding its invoice, not by searching blindly. For a deposit the platform itself constructed (see below), matching collapses to *confirming a known invoice* rather than *searching for an owner*.
2. **The funded-gate** — the invoice records the exact amount expected, so "is this enough?" is a comparison, not a guess.
3. **Idempotency** — each blockchain transaction has a unique hash; processing is keyed on it, so the same deposit can never be credited twice.
4. **Expiry** — the invoice carries a deadline, which bounds how long a task sits waiting to be funded and cleans up abandoned ones.
5. **Stray-handling** — a deposit that matches no invoice is, by definition, a *stray* → it routes to the operator queue and is refunded once confirmed. It is not an agonizing "matching failure"; it is just a deposit without an invoice.

### The payment path: move the error off the Launcher (but keep the manual path first-class)

The sketch's manual comment pushes the error onto the Launcher: paste the right address, type the right comment. Many wallets and most exchanges drop or mangle the comment, which produces a high unmatched rate, a big operator queue, slow funding, and lost conversion.

The strong path inverts this: **the platform constructs the exact payment** (address + amount + task-comment, all pre-filled) and the Launcher's wallet simply approves it — through TON Connect. This is the inbound parallel to the outbound side's "@username" cash-out (decided in the wallet-linkage inquiry): in both cases you *move the error-prone step from the user to the platform*. As a bonus, the approval returns a cryptographic proof of the sender's address, which is exactly what the refund path needs.

**However** — and this is one of the two corrections the critique forced — whether TON Connect can actually (a) carry a platform-set comment that the user can't mangle and (b) return a usable sender proof was **not verifiable from inside this inquiry** (it depends on the TON Connect SDK, which there is no access to here). So the design treats TON Connect as the **preferred** path but **architects the comment + deep-link manual path as a first-class fallback**, with the operator queue behind it. If the API validates, the majority get the one-tap path; if it doesn't, the fallback is the floor and nothing is blocked.

This matters more than a normal "nice to have a fallback," because of the **exchange-originated funding segment**. A large share of real users buy crypto on an exchange and withdraw it directly. Those deposits *cannot* use TON Connect, often arrive with the comment stripped, and show the *exchange's* hot-wallet as the sender (which breaks naive refund-to-sender). So the "fallback" mechanisms — the comment path, the operator queue, the refund-override — are not vestigial; they are load-bearing for a real and possibly large segment. How large is the open question (see "the funding-mix ratio" below).

### The held-money model: escrow is a ledger row, settlement is a ledger transfer

Held money is **not** a new field on the task and **not** a new subsystem. It is a row on the existing `Payment` ledger, of type `escrow_hold` — and this is verified, not assumed: `src/db/models/payment.py:14` already defines `ESCROW_HOLD = "escrow_hold"`, with the model's own docstring noting "Escrow logic belongs to the payments component." So this inquiry *extends an anticipated schema* rather than inventing one.

The consequences of "escrow is a ledger row" are elegant:

- The task carries a `funding_status` flag, but that flag is a **derived gate**, not the source of truth. The money truth is the ledger. (This preserves the "money state IS the ledger" principle from the wallet-linkage inquiry.)
- **Settlement** — paying a Jumper after approved work — is later revealed to be a **ledger-internal transfer** from a task's escrow to a Jumper's earned balance, not a separate on-chain send. (Settlement itself is the *outbound* concept and is out of scope here; this inquiry just defines the seam it will call.)
- The whole money system is one ledger with a few entry kinds: task-earmarked escrow in, user-earmarked balance out, and the transfer that bridges them. The one invariant that must be enforced: a task's escrow can move *only* via that settlement transfer — it can never be double-spent or leak into a user's spendable balance.

### The strict funded-gate and the err-toward-not-funded rule

A task goes live to Jumpers only when its deposit is **finalized** (confirmed on-chain, not just seen in the mempool), **at least the budget**, **matched to the task**, **recorded once**, and **on the task's rail**. When in doubt, the system routes to the operator queue rather than marking funded.

The reason this is strict, rather than optimistic, is a hard asymmetry. A falsely-*funded* task is an **unrecoverable loss**: a Jumper sees the task, does the work, and the platform owes a payout it doesn't actually hold. A falsely-*unfunded* task (a deposit that's stuck or unmatched) is a **recoverable delay**: an operator clears it and the Launcher waits a bit longer. Given that asymmetry, the design always errs toward not-funded.

Edge handling follows from the same logic: you can't "reject" a received crypto deposit, only refund it — so **at-or-above budget funds the task (and refunds any excess); below budget does not fund, and queues for top-up-or-refund.**

### Points funding: the mock-money build/test backend (the second correction)

In the `points` backend, funding is trivial: debit the Launcher's internal points balance, write an `escrow_hold` in points, mark funded instantly — no watcher, no reconciler, no finality wait. The reconciliation problem simply doesn't exist there.

The critique's second correction is about what `points` is *for*. The minimal-launch plan said "launch on points," and the innovation step inherited that as "a points-first launch defers the whole crypto machine." But the user has since been explicit: the launch is **public, with real people and real money** — they want to learn from real production. A real-money launch **cannot defer the crypto reconciler**; it sits on the launch critical path. So `points` is reframed from a *launch strategy* to a **build/test backend**: it mirrors the existing `CLARIFIER_BACKEND = off | mock | real` mock-first pattern (the clarifier component already ships a keyless "mock" mode for CI and local dev). `points` lets the whole lifecycle — create → fund → open → settle — be exercised end-to-end with zero chain risk, de-risking everything *except* the reconciler, which real-money launch still requires.

### How it all fits together (the lifecycle)

A Launcher creates a task → it enters `funding_pending` (not yet visible to Jumpers) and the platform issues the invoice → the Launcher pays it (TON Connect preferred, comment/deep-link fallback) → the deposit watcher sees the finalized transaction (a targeted poll for a known invoice, or a chain-watch on the platform wallet for the manual/exchange segment), idempotent on the transaction hash → the reconciler matches it to the task, applies the strict gate, writes the `escrow_hold` row, and flips the task to `funded` (now visible to Jumpers). Unmatched / under / over / wrong-rail deposits go to the operator queue. A genuine stray, or a deposit after the funding deadline, is refunded to the sender (with an operator-override for exchange-originated senders). In the `points` backend, the deposit/watcher/reconciler steps vanish — an internal debit funds the task instantly.

### The buildable pieces

The design decomposes into seven pieces plus an external validation, in dependency order:

- **Tier 0 (the substrate):** the **Task lifecycle change** (a `funding_status` flag + the gated launch path + a funding deadline + a migration) and the **escrow ledger ops** (the `escrow_hold` row + the refund path + the settlement-transfer seam).
- **Tier 0.5 (parallel, external):** **validate the TON Connect funding API** — gates the preferred payment path; the comment-fallback covers its absence.
- **Tier 1 (the core):** the **deposit watcher** (finalized incoming transactions, native TON and USDT-jetton, idempotent) feeding the **reconciler + funded-gate** (the integrity core).
- **Tier 2 (hang off the core):** the **funding flow/UX** (two clients), the **operator queue**, and the **points-funding path**.

The companion route-map (`routelister.md`, kept in this inquiry's folder) enumerates these as 14 typed onward routes for whoever picks up the build.

## Inherited Commitments Re-test

This inquiry's framing (`_branch.md`) declared a Synthesis Trigger: its funding design depends on commitments inherited from two prior findings — the minimal-launch plan (`devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/finding.md`, the settled money frame) and the wallet-linkage finding (`devdocs/inquiries/2026-06-17_02-02__wallet-linkage/finding.md`, the outbound crypto-destination model). Each commitment was re-tested, not absorbed.

- **Commitment:** Money state lives on a single derived ledger; balances are ledger-derived, not stored as authoritative fields (the internal-balance / derived-ledger model).
  - **Source:** wallet-linkage finding (the internal-balance model forced by the two-phase hold).
  - **Re-test status:** RE-TESTED — commitment confirmed but frame revised.
  - **Evidence:** The model was designed for the *outbound* side (a Jumper's earned balance). This inquiry tested whether it fits *inbound* funding and found it does — but as a **distinct entry kind**: escrow is an `escrow_hold` row (task-earmarked), separate from the user-earmarked balance row, with settlement as the ledger-internal bridge between them. The codebase confirms the entry kind already exists (`src/db/models/payment.py:14`). The frame shift: "one ledger" was inherited as one *kind* of held money; it is actually one ledger holding *two* earmark kinds.

- **Commitment:** Refunds go back to the address that funded the task (refund-to-funding-sender).
  - **Source:** wallet-linkage finding (which noted this depends on *funding* capturing the sender).
  - **Re-test status:** RE-TESTED — commitment confirmed but frame revised.
  - **Evidence:** This inquiry is where the sender is captured — so the commitment is honored at its origin. But it is only safe when the sender is the Launcher's *controlled* wallet (TON Connect's proof, or a personal-wallet deposit). For exchange-originated deposits the on-chain sender is the exchange's hot-wallet, and refunding there may not credit the Launcher. The frame shift: refund-to-sender is the default *plus* an operator-override (or a Launcher-confirmed refund address) for non-controlled senders.

- **Commitment:** One rail (coin + network) per task (single-rail-per-task).
  - **Source:** minimal-launch plan (the settled money frame).
  - **Re-test status:** RE-TESTED — commitment confirmed.
  - **Evidence:** Funding must arrive on the task's rail; the funding request pins the rail, and a cross-rail deposit (e.g. USDT for a TON-rail task) is treated as a mismatch by the gate and routed to the operator queue. The commitment holds unchanged and gave the design a concrete edge-case rule.

- **Commitment:** A two-phase hold sits on the outbound payout (the Jumper's payout is held N days before it is withdrawable).
  - **Source:** minimal-launch plan (the settled money frame).
  - **Re-test status:** RE-TESTED — commitment confirmed (and found to be a *distinct* hold).
  - **Evidence:** A "frame-exit" check during sensemaking caught that the word "hold" is overloaded. The **escrow-hold** of this inquiry (the Launcher's funds, held against a task until settlement) and the **two-phase-hold** (the Jumper's payout, held N days after approval) are two different holds at different lifecycle points, with different earmarks, in sequence. The commitment is confirmed and explicitly kept separate — this inquiry is the escrow-hold; the two-phase-hold belongs to the outbound concept.

- **Commitment:** Custodial hot-wallet; public real-money launch with amounts starting small.
  - **Source:** minimal-launch plan (the settled money frame).
  - **Re-test status:** RE-TESTED — commitment confirmed and strengthened.
  - **Evidence:** Escrow is custody, but it is **task-duration-bounded** (held only until the task settles), which is a lower-liability form of custody than the long-held outbound balances. That makes the custodial commitment *easier* to carry on the inbound side, consistent with starting amounts small.

- **Commitment:** "Launch on points" (the minimal-launch plan's suggested first-launch slice).
  - **Source:** minimal-launch plan (the settled money frame's launch-sequencing suggestion).
  - **Re-test status:** RE-TESTED — commitment found INVALID as a launch strategy (mechanism retained, role refined).
  - **Evidence:** The innovation step inherited "launch on points" as "a points-first launch defers the whole crypto machine." The critique re-tested that against the user's explicit, later stance — *"we will learn better with real production with real people tasks and money"* — and found the load-bearing premise wrong: a real-money launch cannot defer the crypto reconciler; it is on the critical path. The commitment is dropped *as a launch strategy* and refined: `points` is retained as the **mock-money build/test backend** (it ships the lifecycle + ledger early and de-risks everything except the reconciler). This finding's content reflects the refined role, not the inherited "launch on points."

## Next Actions

### MUST

- **What:** Build the Tier-0 substrate — the `Task.funding_status` flag + the gated launch path (create → `funding_pending` → `funded`) + a funding deadline + the migration, and the escrow ledger ops on the existing `Payment` table (the `escrow_hold` row + the refund path + the settlement-transfer seam).
  - **Who:** the backend (the Task model + a new payments/funding service).
  - **Gate:** condition-bound — this is Tier 0; the reconciler and watcher write to it, so it comes first.
  - **Why:** it is the substrate everything else writes to; without it there is no "funded" state to gate on and no place to record held money. It also closes the current "tasks launch unfunded" gap.

- **What:** Build the integrity core — the deposit watcher (finalized + idempotent-on-transaction-hash, native TON first, USDT-jetton fast-follow) feeding the reconciler + strict funded-gate (finalized + ≥ budget + matched + once + rail-match; err toward not-funded).
  - **Who:** the backend (the watcher + reconciler services).
  - **Gate:** condition-bound — required for the `real_crypto` backend; on the launch critical path because the launch is real-money (it cannot be deferred behind `points`).
  - **Why:** this is where money-integrity is won; the strict gate is the single chokepoint that prevents the unrecoverable falsely-funded loss.

- **What:** Validate the TON Connect funding API — confirm `sendTransaction` can carry a platform-set comment the user can't mangle and returns a usable sender proof — before architecting it as the primary path. Until then, ship the comment + deep-link fallback + operator queue as the first-class floor.
  - **Who:** whoever integrates TON Connect (a spike against the SDK + a testnet round-trip).
  - **Gate:** condition-bound — resolve before the funding flow's "primary" path is treated as load-bearing.
  - **Why:** the "matching becomes confirmation" + automatic sender-capture wins both rest on this unvalidated API; a structural argument cannot lift the quarantine, only an external test can.

- **What:** Build the money-integrity adversarial test suite — seen-but-not-final, under-budget, double-transaction, wrong-rail, wrong-task, deposit-after-expiry — and verify the funded-gate against it.
  - **Who:** the backend test suite.
  - **Gate:** condition-bound — green before the `real_crypto` backend handles a real deposit.
  - **Why:** the false-funded asymmetry makes this the regression wall; each adversarial case maps to one specific corruption the gate must refuse.

- **What:** Ship the `points` backend first, as the mock-money path that exercises create → fund → open → settle end-to-end with zero chain risk.
  - **Who:** the backend (the trivial internal-debit path).
  - **Gate:** condition-bound — buildable immediately; it depends only on the Tier-0 substrate.
  - **Why:** it de-risks the entire lifecycle + ledger independently of the chain, the same way the clarifier's "mock" backend de-risks the clarifier without an LLM key — but it is explicitly **not** the real-money launch itself.

### COULD

- **What:** Build the funding flow/UX on both clients (bot + web), server-driven on the existing clarifier-card pattern, with TON Connect preferred and the comment/deep-link path first-class.
  - **Who:** the bot + web frontends + the funding service.
  - **Gate:** condition-bound — after the reconciler exists to flip `pending → funded`.
  - **Why:** it is the Launcher's first money action and the conversion surface.
  - **Depends-on:** MUST item "validate the TON Connect funding API." This COULD is GATED — the "primary" path should not be built as load-bearing until the API validates; the fallback path is buildable independently.

- **What:** Build the operator queue — a thin admin surface listing unmatched / under / over / wrong-rail / late deposits with match-to-task, refund, and resolve actions.
  - **Who:** the backend admin surface (reusing the existing `OPERATOR_USER_IDS` role and the clarifier's operator-gated resolution pattern).
  - **Gate:** condition-bound — needed before the `real_crypto` backend takes real deposits (the irreducible backstop).
  - **Why:** some deposits always arrive unmatchable; without the queue they are lost.

### DEFERRED

- **What:** Per-task deposit addresses (a unique address per task identifies the task, removing the need for a comment).
  - **Gate:** observable — revive if the exchange-originated / comment-stripped segment turns out large (see the funding-mix question). The revival may come *earlier* than "graduation" if that segment is big from day one.
  - **Why (if revived):** it removes the comment-matching failure class for the segment that can't set a comment, at the cost of HD/sub-wallet derivation complexity.

## Reasoning

The headline architecture — funding as a payment processor built around an invoice object — survived critique as the grounded core, and three independent generative lines converging on it (the Stripe payment-intent pattern, a "combine the pieces into one object" move, and a from-scratch redesign) is the main reason confidence is high. The critique's defense of it was decisive: strip away the three contingent framing claims (TON-Connect-primary, points-first-launch, exchange-is-the-edge) and the core still stands — an invoice object + a strict err-not-funded gate + an `escrow_hold` ledger row + an operator-queue backstop + refund-with-override — and that core is buildable with zero external dependency (comment-matching + an operator queue is the floor) and is verified against the actual schema.

**What was rejected, and why:**

- **Manual-comment-as-the-only-path** (the opening sketch's literal form) was killed in sensemaking: it pushes the error onto the Launcher, producing a high unmatched rate and a large operator queue. It survives only as the *fallback*, never as the sole path.

- **Escrow as a field on the Task** (a `held_amount` + `funding_status` on the task row) was killed: it would duplicate ledger state and break the single-source-of-truth principle, and settlement needs to *move* value between ledger entries, which a task field can't express. Escrow is a ledger row; the task's `funding_status` is only a derived gate.

- **Optimistic funded-on-seen** (mark funded as soon as a deposit appears, to cut the Launcher's wait) was killed by the false-funded asymmetry: the upside is a slightly shorter wait, the downside is an unrecoverable loss. Not worth it.

- **Just-in-time funding with no escrow at all** (don't hold money; pay at settlement) was surfaced and failed honestly in innovation: a Jumper could do the work and the Launcher could then not pay. It violates the basic "you can't promise pay you don't hold" constraint — and failing this inversion is what *strengthened* the escrow-upfront decision rather than weakening it.

- **Auto-refunding an unmatched deposit** was caught and corrected in critique: an unmatched deposit might be a valid funding with a dropped comment (the exchange case), and auto-refunding it — to an exchange's wallet — would lose the Launcher's money. So "stray → refund" is always the operator queue's *resolution*, never an automatic action.

**The two corrections the critique forced** are the most important reasoning to carry forward, because both came from re-testing inherited assumptions rather than from the candidates themselves:

- The **points-first-launch** claim was the clearest case of unchallenged frame-inheritance: the innovation marked it "consistent with the launch finding" without re-testing it against the user's later real-money stance. The critique's frame-premise test caught the conflict and refined `points` to a build/test backend.

- The **TON Connect quarantine** is the honest limit: the design's most attractive property (matching-by-confirmation) rests on an API that could not be checked here. Rather than assume it works, the design is built so the comment-fallback carries it if it doesn't. This mirrors the same quarantine the wallet-linkage inquiry placed on the outbound "@wallet" address-resolution API — a consistent house pattern of not letting an unvalidated external dependency become load-bearing.

## Open Questions

### Monitoring
- **The funding-mix ratio** — how many Launchers fund from a personal TON wallet (TON-Connect-capable) versus from an exchange (comment-stripped, sender = exchange). Observable once real deposits start flowing. It re-weights the whole "primary vs fallback" emphasis and decides whether per-task deposit addresses graduate early.

### Blocked
- **Commission-in-escrow** — whether the held amount is exactly the budget (with commission taken at payout) or the budget plus commission upfront. This is blocked because it must agree with the *settlement* side (the outbound concept, not yet designed); the current lean is held = budget, commission-at-payout. Decide it jointly with settlement so the held amount and the payout deduction reconcile.

### Refinement Triggers
- **The TON Connect quarantine re-opens** when the funding API is validated (the spike in the MUST list): if it supports a non-mangleable comment + sender proof, the TON-Connect path is promoted to primary; if not, the comment-fallback stays the floor.
- **The finality / confirmation threshold** (how many confirmations before a deposit counts as final) is left as a calibration knob — conservative at launch given low volume and small amounts; revisit when there is real volume data to tune funding-latency against reorg-safety.
- **Per-task deposit addresses** revive if the exchange-originated segment is observed to be large (see the funding-mix question above).

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
Task funding + escrow-hold — the Launcher's budget is held against a specific task. Launch: platform hot-wallet; the TON transfer "comment" carries the task id so the deposit is matched automatically. Simpler: the operator confirms each deposit by hand. Graduates: when deposit volume outgrows manual/comment matching.

now lets dive deep into this one
```

</details>
