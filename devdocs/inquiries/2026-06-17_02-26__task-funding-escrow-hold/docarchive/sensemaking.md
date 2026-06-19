# Sensemaking — Task Funding + Escrow-Hold

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_02-26__task-funding-escrow-hold/_branch.md` (with `surfacing.md`'s 35 elements + 6 pivots; the `_branch` declared a **Synthesis Trigger** — inherited commitments are re-tested below).

---

## SV1 — Baseline Understanding

Task funding lets a Launcher deposit their task budget into the platform's hot wallet, matched to the specific task by a TON transfer comment, and held until the task settles. The deep-dive = specify it fully (the matching, the hold, the flow, the edge cases).

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- **C1** — a task must NOT go live to Jumpers until its budget is **confirmed-funded** (you can't promise pay you don't hold).
- **C2** — crypto deposits are **irreversible + asynchronous**; the platform learns of one by watching the chain; finality matters.
- **C3** — **single-rail-per-task**: the deposit must arrive on the task's rail (TON, or USDT-on-TON); cross-rail is a mismatch.
- **C4** — the `Payment` ledger **already defines an `escrow_hold` type** (backbone) — escrow representation is anticipated; reuse.
- **C5** — **refund-to-funding-sender** (inherited from wallet-linkage) *requires* funding to capture the sender's address → funding is WHERE that capture happens (a requirement on this concept, not free).
- **C6** — two clients (bot + web).
- **C7** — today tasks launch **unfunded** → funding-precedes-visibility is a change to the existing launch path.

**Key Insights**
- **KI1** — **Funding is fundamentally a reconciliation problem:** "which task does this incoming deposit belong to?" Everything else (hold, gate, refund) is straightforward bookkeeping once you answer that reliably.
- **KI2** — **The matching mechanism has the same shape — and the same winning move — as the wallet-linkage mechanism.** Outbound, @username (the Telegram identity) eliminated the paste-error class. Inbound, **TON-Connect-initiated funding** (the platform constructs the exact payment — address + amount + comment — and the Launcher's wallet just approves) eliminates the **missing/wrong-comment error class** (the #1 reconciliation failure). The parallel: *move the error-prone step from the user to the platform.*
- **KI3** — **There is ALWAYS an unmatched-deposit backstop.** Some deposits arrive wrong (manual paste drops the comment; an exchange strips it). An **operator queue** is irreducible; the mechanism choice changes how many land there, never whether it exists.
- **KI4** — **Escrow is a held entry on the existing `Payment` ledger, not a new subsystem** — the inbound counterpart of the wallet-linkage internal-balance model. A deposit = an `escrow_hold` row crediting the task's escrow; settlement debits it to payouts; a refund debits it back to the sender.
- **KI5** — **The funded-gate is the real product change.** create → funding_pending (deposit instructions) → funded (visible to Jumpers) only on a finalized deposit. A funding step is inserted between create and open.
- **KI6** — the **integrity chain** = finalized + exact-amount + idempotent-per-tx + earmarked. Each link prevents a specific corruption (early-funded, under-funded, double-credited, cross-task-leaked).

**Structural Points**
- **SP1** — lifecycle: create → funding_pending → [watcher sees a finalized deposit, matches, records `escrow_hold`] → funded (open to Jumpers) → settled (escrow → payouts) / refunded (escrow → sender); expiry if never funded.
- **SP2** — three sub-systems + a backstop: the **reconciler** (deposit → task), the **escrow ledger** (hold/release/refund as `Payment` rows), the **funding flow/UX**, plus the **operator queue** (unmatched).
- **SP3** — points-funding is degenerate: no deposit, no reconciliation; debit the Launcher's points, record an `escrow_hold` in points, instant-funded. The reconciliation problem exists **only for `real_crypto`**.

**Foundational Principles**
- **FP1** — house style: reuse the `Payment` ledger; config knobs; operator backstop; mock-first.
- **FP2** — money-integrity-first: never mark funded prematurely.
- **FP3** — minimize Launcher error: the platform constructs the payment; the Launcher approves.

**Meaning-Nodes**
- **MN1** funding = the reconciliation problem · **MN2** escrow = a held `Payment` entry · **MN3** platform-constructs-the-payment = the inbound error-eliminator · **MN4** the operator queue = the irreducible backstop.

*Meta-Inspection after SV2 — H4 (concept names): "reconciliation problem," "platform-constructs-the-payment," "funded-gate," "operator queue" are grounded structural distinctions. H5 (motivating examples): the sketch's manual-comment is ONE (weak) mechanism; the deep-dive must generalize past it to platform-constructs-the-payment.*

### SV2 — Anchor-Informed Understanding
Task funding is at its core a **reconciliation problem** — matching an async, irreversible inbound deposit to the right task — wrapped in escrow bookkeeping (a held `Payment` entry) and a lifecycle change (funding precedes go-live). The sketch's manual TON-comment is the weak form; the strong form is **the platform constructs the exact payment (TON Connect / a prefilled deep-link) and the Launcher approves** — the inbound parallel to @username. An operator queue is the irreducible backstop. Points-funding is trivial.

---

## Phase 2 — Perspective Checking

- **Technical** — a watcher subscribes to the platform wallet's incoming txs (TON APIs: toncenter / TON API / lite-server); per finalized tx, read the comment (native TON) or the jetton forward-comment (USDT-on-TON), match to a task, record `escrow_hold` idempotently on tx hash. **TON Connect builds a transaction request (to, amount, comment) the Launcher signs AND returns a proof of the sender.** *New anchor: TON-Connect funding solves matching + sender-capture together (satisfies C5).*
- **Human/User** — the Launcher's first money action; "tap to fund with your TON wallet" (one approve) beats copy-address-and-comment. *New anchor: TON-Connect funding is the conversion win AND the integrity win — same alignment as @username outbound.*
- **Strategic** — the watcher + operator queue are the scaling concerns; at launch (low volume, small amounts) the operator clears the unmatched few by hand. *New anchor: phase-staged — launch: TON-Connect-primary + comment-fallback + operator-queue; graduate: per-task addresses, tuned confirmations.*
- **Risk/Failure** — the integrity failures: funded-too-early (not final), funded-wrong-amount, funded-twice, funded-wrong-task, cross-rail. The worst money-loss: a **falsely-funded task** → a Jumper does the work → no funds to pay. *New anchor: the funded-gate is the chokepoint; **false-funded is an unrecoverable loss, false-unfunded a recoverable delay** → err toward not-funded.*
- **Resource/Feasibility** — a TON deposit-watcher is a known build (poll/subscribe); TON Connect is an SDK; escrow reuses `Payment`; the operator queue is a small admin view; USDT-on-TON jetton-detection is slightly more work. *New anchor: native-TON-comment-watcher + TON-Connect is buildable; jetton-watch is the fast-follow (matches TON-first/USDT-fast-follow).*
- **Ethical/Systemic** — escrow is custody, but **short-lived** (held only until the task settles) — lower liability than long-held outbound balances. *New anchor: escrow custody is bounded by task duration (a start-small plus).*
- **Definitional/Internal-Consistency** — escrow-as-`Payment`-row vs the wallet-linkage internal-balance: **same ledger, two entry kinds** — `escrow_hold` (task-earmarked, inbound) and earned-balance (user-earmarked, outbound). **Settlement is the bridge: it transfers value from a task's escrow to a Jumper's balance** — a ledger-internal move, not a separate send. *(Inherited-commitment re-test PASSED + enriched.)*
- **Definitional/Frame-exit Completeness** — gating fires (inherited terms; "hold" used at ≥2 values). **Existence enumeration of "hold":** (a) **escrow-hold** = the Launcher's funds held against a task until settlement; (b) **two-phase-hold** = the Jumper's payout held N days before withdrawable. **Role assessment:** both are "held funds" but differently earmarked (task vs user) and timed (until-settlement vs N-days-post-approval); they are **sequential** (escrow-hold → settlement → two-phase-hold). **Verdict:** distinct, not the same — name both, keep separate. *(Frame-exit catch: "hold" is overloaded; this inquiry is the escrow-hold.)*
- **Phase/Calibration-State** (required — matching mechanism + finality are phase-dependent) — launch: TON-Connect-primary + comment-fallback + operator-queue + conservative finality (wait for a finalized block); graduate: per-task addresses, tuned confirmations. *New anchor: phase-staged, launch-leanest-safe.*

*Meta-Inspection after SV3 — H1 (candidate set): the matching mechanisms are **layered** (TON-Connect primary + comment/deep-link fallback + operator-queue backstop + per-task-address graduation), not co-equal siblings. H2 (frame): in = reconciliation + escrow-ledger + funding-flow + funded-gate + refund + integrity; out = settlement/payout (the ledger-transfer seam), the rail's send, KYC. H3: "task funding + escrow-hold" is accurately named (unlike wallet-linkage). H7: handled.*

### SV3 — Multi-Perspective Understanding
Task funding resolves into **(reconciler + escrow-ledger + funding-flow + funded-gate + operator-queue)**, where the strong design is **TON-Connect-initiated funding** (the platform builds the payment — address+amount+comment — and the Launcher approves; this auto-matches AND captures the sender for refunds), with **comment/deep-link as the manual fallback** and an **operator queue as the irreducible backstop**. Escrow is a held `escrow_hold` row (the inbound counterpart of the internal-balance model; **settlement is then a ledger-internal transfer escrow→balance**). The **funded-gate (finalized + sufficient + matched) is the integrity chokepoint — err toward NOT-funded.** Points-funding is trivial. **"Escrow-hold" and "two-phase-hold" are distinct, sequential holds.**

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 — matching mechanism: TON-Connect-initiated vs manual-comment vs per-task-address vs operator?
**Counter:** manual-comment (the sketch) is simplest to build — show an address + a comment string.
**Why TON-Connect-primary wins (structural):** manual-comment pushes the error onto the Launcher (paste the comment correctly; many wallets/exchanges drop or mangle it) → a high unmatched rate → a big operator queue → slow funding → lost conversion + integrity risk. TON Connect lets the **platform construct the payment** (address+amount+comment pre-set) so the Launcher can't get it wrong, AND it returns a **proof capturing the sender** (satisfies refund-to-sender). The inbound parallel to @username — move the error-prone step from user to platform. Manual-comment + the queue remain for Launchers not using TON Connect.
**Confidence:** MED-HIGH. **Resolution:** **TON-Connect-initiated = primary; comment/deep-link = manual fallback; an operator queue = backstop; per-task-addresses = graduation.** **No longer allowed:** relying on a manual Launcher-set comment as the only path.

### Ambiguity 2 — escrow representation: a `Payment` `escrow_hold` row vs a `Task` field?
**Counter:** a `held_amount` + `funding_status` field on `Task` is simpler.
**Why the ledger row wins (structural):** the `Payment` ledger already has an `escrow_hold` type; a `Task` field would duplicate ledger state and break single-source-of-truth (the wallet-linkage derived-ledger principle — money state IS the ledger). And settlement must *move* value from escrow to a Jumper's balance — a ledger transfer, not a field edit.
**Confidence:** HIGH *(re-tests the inherited internal-balance commitment → FITS inbound)*. **Resolution:** **escrow = `escrow_hold` `Payment` rows; `Task.funding_status` is a derived gate flag, not the source of truth.**

### Ambiguity 3 — funded-gate strictness: when is a task "funded"?
**Counter:** mark funded optimistically (deposit seen) to cut the Launcher's wait.
**Why strict wins (structural):** a falsely-funded task → a Jumper does the work → the platform owes a payout it can't cover → **irreversible loss / stiffed Jumper**. A falsely-UNfunded task (deposit stuck) is **recoverable** (operator clears it). The asymmetry is decisive.
**Confidence:** HIGH. **Resolution:** the funded-gate requires **finalized + amount ≥ budget + matched-to-task + recorded-once**; **err toward not-funded.**

### Ambiguity 4 — wrong / partial / over deposit?
**Counter:** reject anything not exactly the budget.
**Why a tolerant-but-safe rule wins (structural):** you can't "reject" a received crypto deposit, only refund it. So: **amount ≥ budget → funded (refund/credit the excess to the sender); amount < budget → not funded, queued for top-up-or-refund.**
**Confidence:** MED-HIGH. **Resolution:** as stated.

### Ambiguity 5 (load-bearing concept test) — is "escrow-hold" the same as "two-phase-hold"?
**No.** Escrow-hold (Launcher funds held against a task, until settlement) and two-phase-hold (Jumper payout held N days before withdrawable) are **distinct, sequential** holds at different lifecycle points with different earmarks. This inquiry is escrow-hold; the two-phase-hold is the outbound concept's. **Confidence:** HIGH.

### Ambiguity 6 (re-test inherited refund-to-sender) — does refund-to-sender hold given the matching mechanism?
**Counter:** the sender isn't always the Launcher — a manual deposit from an exchange shows the *exchange's* hot-wallet address, and refunding there may not credit the Launcher.
**Structural:** TON-Connect funding returns a proof = the Launcher's actual wallet (safe sender). Manual/comment funding captures the on-chain sender — **safe for a personal wallet, unsafe for an exchange-originated deposit.**
**Confidence:** MED. **Resolution:** **refund-to-sender is the default (safe for TON-Connect/personal senders); an operator-override (or a Launcher-confirmed refund address) applies for exchange-originated / non-controlled senders.** *(Inherited commitment holds, frame-revised.)*

### SV4 — Clarified Understanding
Task funding = reconciler + escrow-ledger + funding-flow + strict funded-gate + operator-queue. Primary = **TON-Connect-initiated funding** (platform builds the payment, Launcher approves; auto-matches + captures sender), with **comment/deep-link manual fallback** + **operator-queue** backstop + **per-task-addresses** graduation. Escrow = `escrow_hold` `Payment` rows (`Task.funding_status` is a derived gate); settlement later = a ledger transfer escrow→balance. Funded-gate strict (finalized + sufficient + matched + once; err not-funded). Wrong-amount: ≥budget funds (refund excess), <budget queues. Refund-to-sender default + exchange-override. Points-funding = trivial internal debit. Escrow-hold ≠ two-phase-hold.

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed:** reconciler + escrow-ledger + funding-flow + funded-gate + operator-queue · TON-Connect primary + comment/deep-link fallback + per-task-address graduation · escrow = `escrow_hold` `Payment` rows + derived `Task.funding_status` · strict funded-gate (finalized + sufficient + matched + idempotent; err-not-funded) · ≥budget funds / <budget queues · refund-to-sender + exchange-override · points = internal debit · single-rail-per-task pins the deposit rail (E-WRONG-RAIL handled) · funding-precedes-visibility · escrow-hold distinct from two-phase-hold.

**Eliminated:** manual-comment-as-only-path · escrow-as-`Task`-field-source-of-truth · optimistic funded-on-seen · reject-non-exact deposits · conflating the two holds.

**Open:** the exact **finality/confirmation threshold** (calibration) · **commission-in-escrow** (held=budget + commission-at-payout, vs held=budget+commission upfront — leans to the former, must agree with settlement) · the **TON-Connect-funding API specifics** (validate, like the @wallet quarantine).

### SV5 — Constrained Understanding
The solution space is **reconciler (TON-Connect-primary + comment-fallback + operator-queue) + `escrow_hold`-ledger + strict-funded-gate + refund-to-sender(+override)**, points trivial. Open: finality threshold, commission-in-escrow, the TON-Connect-funding API validation.

---

## Phase 5 — Conceptual Stabilization

**Accommodation check:** converged — the reconciliation-problem framing, the TON-Connect-eliminates-the-error-class parallel, and the escrow-as-ledger-row reuse all fell into place; the inherited commitments re-tested cleanly (internal-balance FITS inbound; refund-to-sender holds with an override; the two holds are distinct). No thrash.

### SV6 — Stabilized Model

**Task funding is, at its core, a reconciliation problem — reliably matching an asynchronous, irreversible inbound crypto deposit to the right task — wrapped in escrow bookkeeping (a held entry on the existing `Payment` ledger) and a lifecycle change (a task goes live to Jumpers only once funded).** The strong design moves the error-prone step off the Launcher, exactly as the outbound side did with @username: **TON-Connect-initiated funding** — the platform constructs the exact payment (address + amount + task-comment) and the Launcher's wallet simply approves it — which **auto-matches the deposit AND captures the sender's address** (satisfying the inherited refund-to-sender commitment). A **comment/deep-link manual path** is the fallback, and an **operator queue for unmatched deposits is the irreducible backstop** (the mechanism changes how many land there, never whether the queue exists).

Escrow is a held **`escrow_hold` row on the `Payment` ledger** (the schema already anticipates the type) — the inbound counterpart of the wallet-linkage internal-balance model; **`Task.funding_status` is a derived gate flag, not the source of truth**; and **settlement is later revealed as a ledger-internal transfer** from a task's escrow to a Jumper's earned balance. The **funded-gate is the integrity chokepoint** — a task is funded only on a **finalized, sufficient (≥budget), task-matched, recorded-once** deposit, and the design **errs toward NOT-funded** because a falsely-funded task is an unrecoverable loss while a falsely-unfunded one is a recoverable delay. Wrong-amount: ≥budget funds (excess refunded), <budget queues. Refund-to-sender is the default with an operator override for exchange-originated senders. Points-funding is a trivial internal debit. And **"escrow-hold" (this concept) is a distinct, earlier hold** from the outbound "two-phase-hold" — sequential, differently earmarked.

**How SV6 differs from SV1:** SV1 read it as "the Launcher deposits to the hot-wallet, matched by a comment." SV6 reframes it as a **reconciliation problem** whose strong solution is **platform-constructs-the-payment (TON Connect)** rather than the sketch's manual comment; reveals **escrow as a ledger entry** (not a `Task` field) that makes **settlement a ledger transfer**; names the **strict funded-gate** as the integrity chokepoint with the false-funded-is-unrecoverable asymmetry; and **disentangles escrow-hold from two-phase-hold**.

**Inherited Commitments re-test (for CONCLUDE):**
- **internal-balance / derived-ledger** (wallet-linkage): RE-TESTED — **confirmed but frame revised** — escrow is the same ledger, an `escrow_hold` entry kind; the ledger holds task-earmarked escrow AND user-earmarked balance, and settlement bridges them.
- **refund-to-sender** (wallet-linkage): RE-TESTED — **confirmed but frame revised** — safe for TON-Connect/personal senders; needs an operator-override for exchange-originated deposits.
- **single-rail-per-task** (launch finding): RE-TESTED — **confirmed** — funding must arrive on the task's rail; E-WRONG-RAIL handled by pinning the rail in the funding request.
- **two-phase-hold** (launch finding): RE-TESTED — **confirmed distinct** — escrow-hold ≠ two-phase-hold.
- **custodial / start-small** (launch finding): RE-TESTED — **confirmed + strengthened** — escrow custody is task-duration-bounded, lower liability than outbound balances.

**Open (flagged):** the finality/confirmation threshold; commission-in-escrow (held=budget vs +commission); the TON-Connect-funding API validation (a quarantine, like the @wallet one outbound).

---

## Telemetry

- **SV delta (SV1→SV6):** large — "deposit matched by a comment" → "a reconciliation problem solved by platform-constructs-the-payment, with escrow as a ledger entry and a strict integrity gate."
- **Perspective saturation:** Risk (the false-funded asymmetry), Technical (TON Connect solves matching + sender-capture together), and Definitional (escrow=ledger; "hold" overloaded) produced the load-bearing anchors; others sharpened. Approaching saturation.
- **Ambiguity resolution ratio:** 6 collapsed (3 HIGH, 2 MED-HIGH, 1 MED); 3 OPEN (finality threshold, commission-in-escrow, TON-Connect API). Plus 5 inherited commitments re-tested (2 confirmed-frame-revised, 3 confirmed).
- **Anchor diversity:** all five types across seven perspectives.
- **Failure modes watched:** Status-quo (n/a) · Premature-stabilization (the matching-mechanism + funded-gate tested with real counters) · Anchor-dominance (the reconciliation framing is load-bearing, but the escrow-as-ledger, the funded-gate asymmetry, and the two-holds distinction are independent pillars) · Perspective-blindness (the Definitional perspective caught the overloaded "hold" + the escrow=ledger consistency) · Clean-resolution (Ambiguity 1 + 6 kept MED, not forced) · Self-reference (n/a).
- **Verdict: PROCEED** to Decomposition (the reconciler, the escrow-ledger ops, the funding flow, the funded-gate, the operator-queue, points — as buildable pieces).
