---
status: active
model: claude-opus-4-8[1m]
effort: high
impacted_by: devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/finding.md
---
# Finding: The TON Rail — Custodial Hot-Wallet

## Question

Crowdjump is a Telegram-based marketplace where task posters (**Launchers**) pay verified humans (**Jumpers**) in crypto to do small digital tasks. Three prior inquiries designed the money loop — **funding** (the Launcher's budget goes into escrow), **settlement** (the escrow is released to the Jumper or refunded), and **wallet-linkage/withdrawal** (the Jumper cashes their earnings out). But all three were designed *against a layer that doesn't exist yet*: the **rail** — the thing that actually moves coins on the blockchain.

The question: **how should the TON rail work** — the custodial hot-wallet (the platform's own wallet that holds the funds), the primitives to send and confirm transactions, reading a deposit's "comment" to recognize a payment, and paying a Jumper by their Telegram @username? The launch is TON-native (just the TON coin); a simpler form has the operator send by hand; it graduates to USDT (a dollar-stablecoin, ideally USDT-on-TON) when stable-value demand appears, and to on-chain "contract escrow" when liability and volume grow.

The goal was a rail design spec serving four things: **security** (the custodial wallet holds *all* the platform's funds behind one signing key — the single biggest loss vector in the whole system), **ship-readiness** (the rail is the lowest layer — nothing in the money loop works without it), **de-risking the external dependency** (the rail is where all three prior inquiries' deferred external-API "quarantines" come home to resolve), and **future-proofing** (the abstraction that lets USDT and contract-escrow be added later without re-architecting).

The settled frame (decided upstream, not re-opened): custodial hot-wallet, one rail per task, TON-first, a two-phase hold on the outbound payout, public real-money launch with amounts starting small, a `SETTLEMENT_BACKEND = off | points | real_crypto` switch.

## Update (2026-06-18) — Reconciled with the Telegram-bot-architecture inquiry

A later inquiry, `devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/finding.md`, refined the bot↔backend architecture this rail sits beneath. It **confirms, and sharpens the boundary of, this finding** — no correction to the rail design, one clarification to carry:

- **The architecture:** the Telegram bot is a **thin frontend (a pure API client)**; all logic — including this rail — lives in our **backend**. The platform self-hosts a **Telegram gateway** (the Local Bot API Server) that handles **Telegram I/O only** (messages + files).
- **The boundary it sharpens:** the gateway carries **only Telegram messages/files — not the rail's on-chain sends.** This rail's `send` primitive (the refund-send, the withdrawal-send), its deposit-watcher, and its seqno-ordered signing are **TON-chain operations the backend performs through the Signer/Provider**, entirely separate from the Telegram gateway. (Where the rail *does* touch Telegram — resolving an @username via the in-Telegram Wallet — that resolution is a Telegram lookup, but the crypto **send itself is TON**.) An earlier draft of the telegram-bot inquiry mistakenly folded "the rail's sends" into the gateway; that conflation was caught and corrected — recorded here so it is not re-introduced.

## Finding Summary

- **The core reframe:** the rail is a **thin chain-I/O substrate** — a small set of primitives (sign-and-send a transaction, watch-and-confirm, parse a deposit comment, resolve an @username to an address) that the money concepts call. It owns the *bytes on the chain*, but **no money decisions** — funding decides which task a deposit belongs to, settlement/withdrawal decide what to release. (The "parse-not-match" boundary: the rail reads the comment and reports it; *funding* decides ownership.)

- **The shape is the canonical one:** a **Signer** (holds the key, signs sends) + a **Provider** (reads the chain, emits deposit and confirmation events) + a **Resolver** (@username → address) — the same split every custodial crypto rail has (and that TON's SDKs already expose). Keep it thin and TON-shaped; formalize the interface only when USDT actually graduates.

- **The surprising result — the scariest piece is, at launch, the lightest.** The rail's launch form needs **no platform-side blockchain code at all**: it is a **ledger (which already exists) plus an operator runbook**. The operator signs every send from their own wallet app, reads incoming deposits, and pastes addresses by hand; the platform just records the transaction reference. The TON SDK, the deposit-watcher, the automated signer, the @username resolver — all of it is **automation layered on a working manual rail**, and all of it is the *graduation*, not a launch prerequisite. (Caveat: the deposit-watcher is the *first* automation, arriving almost immediately, because reading deposits by hand doesn't scale past a handful.)

- **All three inherited quarantines are one shape.** The three external dependencies the prior inquiries deferred — TON Connect (for funding), the outbound-send seam (for settlement/withdrawal), and the @username resolution (for withdrawal) — are each "an unvalidated external TON/Telegram API with a complete manual fallback." So the rail resolves each as a **primitive-with-a-fallback** and **ships on the manual floor with none of them validated first.** The manual fallbacks (operator-signs, paste-an-address, comment-matching) do carry known failure classes inherited from the prior inquiries — an exchange-stripped comment goes to the operator queue, a pasted address can be mistyped — but each is a complete, working path.

- **The custodial-key risk is a float-bounding problem, not a key-hardening one.** The blast-radius of a key compromise is the *hot float* — the funds currently in the hot wallet — not the platform's lifetime total. Start-small keeps per-task amounts small, but that is **not** the same as a small float (un-withdrawn balances and concurrent escrow accumulate). So the launch security posture is an **enforced hot-cap with a sweep to cold storage** when the hot balance exceeds a limit — not a passive assumption that amounts are small. MPC/multisig is the graduation when the float grows.

- **Exactly-once send is two-layer.** The database guard (from settlement) prevents *issuing* a duplicate send; TON's **seqno** (the wallet contract's nonce) prevents the *chain accepting* one. Together they make a send happen exactly once even across a crash-and-retry.

- **USDT-on-TON is a light graduation; contract-escrow is a heavy, discontinuous one.** USDT-on-TON is a "jetton" (TON's token standard) held at the *same* custodial wallet/address — it reuses the same key and custody, adding jetton-aware send/watch (real but bounded work). Contract-escrow is a different, *non-custodial* trust model where an on-chain contract holds the funds instead of the platform — the path *off* custodial liability, but a re-architecture that changes the money concepts, likely its own future inquiry.

- **The rail is greenfield** (verified: no TON/wallet/rail code exists in the codebase) — the deepest unbuilt layer. Building even its manual floor unblocks the whole money loop end-to-end.

## Finding

### Why this layer matters

The three money inquiries each end at a seam they hand to "the rail": funding consumes the rail's *receive/confirm* side, settlement and withdrawal emit to its *send* side, withdrawal asks it to *resolve* an @username. None of those seams is built — the rail is the deepest unbuilt layer, and it is also where the platform's gravest risk lives, because the custodial hot-wallet holds *all* the funds behind one signing key.

### The rail is a thin substrate, not a system

The central move is to keep the rail *thin*. It exposes four primitives — `send` (sign and broadcast a transaction), `confirm` (finality of inbound and outbound), `receive-feed` (watch incoming and report them), `resolve` (@username → address) — and it owns the bytes those primitives move, but **no money logic**. When a deposit arrives, the rail reads its comment and reports "a deposit of amount X arrived, with comment C, transaction hash H"; it is *funding* that decides comment C means task T. When settlement says "send amount X to address A," the rail signs and broadcasts; it was *settlement* that decided to release. This "parse-not-match" boundary is what keeps the rail a clean substrate beneath the money concepts rather than a tangle of money rules and chain code.

The natural shape for this is the one every custodial crypto integration converges on (and that TON's SDKs already expose): a **Signer** (key custody + signing), a **Provider** (chain reads + event emission), and a **Resolver** (address lookup). The money concepts depend on that interface, not on TON specifically — which is what lets USDT and, eventually, contract-escrow plug in. The one discipline: keep the interface *thin and TON-shaped* at launch; a heavy multi-rail framework before USDT actually graduates would be premature.

### The launch rail has no blockchain code

The most useful realization of the inquiry is that **the rail's launch form requires no platform-side blockchain code at all.** It is the `Payment` ledger (which already exists, with `coin_ticker` and `tx_ref` columns waiting for it) plus an operator runbook: the operator holds the float in their own TON wallet app, signs every send by hand, reads incoming deposits from a public TON explorer, pastes addresses, and the platform records what happened. With a handful of small tasks at launch, the entire money loop — fund, settle, withdraw — closes end-to-end with zero TON integration.

This reframes the "scary" rail: the TON SDK, the deposit-watcher, the automated signer, the @username resolver are **automation graduations**, not prerequisites. The one honest sharpening: the **deposit-watcher is the *first* automation**, arriving almost immediately — reading deposits off a block explorer by hand doesn't scale past a few and is error-prone (a mistyped amount or task corrupts the ledger). So "no TON code at launch" is a *de-risking* truth (the rail is not blocked on any TON build), not a claim that the watcher is far off.

### The three quarantines are one shape, with one manual floor

Each prior inquiry deferred an external dependency it couldn't validate: funding deferred **TON Connect** (the wallet protocol that builds a funding request and returns a proof of sender), settlement deferred the **outbound-send seam**, and wallet-linkage deferred the **@username resolution** (paying by Telegram @username, via the in-Telegram "@wallet"). Seen together, they are the *same shape*: an unvalidated external TON/Telegram API, each with a complete manual fallback —

- TON Connect's fallback is **comment-matching** (the Launcher pastes the platform's address and a task-comment by hand);
- the outbound-send's fallback is **operator-signs** (the operator broadcasts from a wallet app);
- the @username's fallback is **paste-an-address** (the Jumper provides a TON address).

So the rail resolves all three as **primitives-with-a-fallback** and ships on the manual floor with none of the three APIs validated. The external APIs become conversion/automation layers added afterward. The fallbacks are complete, but they inherit the failure classes the prior inquiries already named: an exchange that strips the comment sends a deposit to the operator queue; a pasted address can be mistyped (the loss class that @username, when it works, eliminates). These are accepted launch costs, not surprises.

### Custody: bound the float, don't (yet) harden the key

The custodial hot-wallet is the platform's single biggest loss vector, but the right frame is **float-bounding, not key-hardening.** A key compromise costs whatever is *in the hot wallet at that moment*, not the platform's lifetime volume. Start-small keeps each task's amount small — but the *float* is not automatically small: un-withdrawn Jumper balances (delayed by the two-phase hold) and many concurrent funded tasks accumulate. So the launch security posture is an **enforced hot-cap with a sweep to cold storage** when the hot balance crosses a limit — an active control, not the passive hope that amounts stay small. As the float grows, the custody hardens: MPC/multisig, and eventually contract-escrow.

A note on the leanest launch custody: the simplest form is that **the operator's own wallet app is the hot-wallet** — zero platform key-management. This is genuinely the lightest start, but it is safe **only as a trusted-founder, start-small bootstrap**: when the operator *is* the custodian, there is no system between them and the funds, so "controls" are meaningless. It is explicitly time-boxed — the moment the operator is not the trusted founder, or the float exceeds the cap, the platform must hold the key itself (with per-send limits and approval), then graduate to MPC.

### Send integrity, and the graduation path

A send must happen exactly once. This is **two-layer**: the database guard (from the settlement inquiry) prevents the platform from *issuing* a duplicate; TON's **seqno** — the wallet contract's nonce — prevents the *chain* from accepting one. A failed send can be retried with the *same* seqno (the chain rejects the duplicate), provided the platform first distinguishes a failed send from a merely-pending one. Sends from the one hot-wallet are serial (seqno-ordered) — a throughput ceiling that a TON "highload wallet" lifts at volume.

The rail's evolution is a **graduation chain, and its direction is away from custody**: operator-signs → platform-auto-signs → MPC/multisig → (eventually) contract-escrow. The early steps harden custody smoothly. **USDT-on-TON** slots in as a *light* graduation — a jetton at the same wallet/address, reusing the key and custody, adding jetton-aware send/watch. **Contract-escrow** is the *heavy, discontinuous* one — a non-custodial model where an on-chain contract holds the funds, changing what funding and settlement mean; it is correctly a far, separate piece of work.

### The buildable pieces

The rail decomposes into six pieces plus the launch slice:

- **The launch slice** — the manual floor: the operator runbook + the ledger-recording path (no TON code).
- **The security core** — the custodial wallet + key custody (the float-cap, the sweep, the operator-controls), and the custody-model decision (the trusted-founder bootstrap and its expiry triggers).
- **The automation core** — the send primitive (sign-and-send + seqno) and the watch/confirm primitive (the deposit-watcher — the first automation).
- **The transformers** — the deposit-comment parser and the @username resolver.
- **The interface** — the thin Provider/Signer/Resolver shape + the multi-rail registry.

The companion route-map (`routelister.md`, kept in this inquiry's folder) enumerates these as 11 typed onward routes.

## Inherited Commitments Re-test

This inquiry is the rail beneath the three money concepts; its `_branch.md` declared a Synthesis Trigger because it inherits commitments — especially the three deferred external-dependency quarantines — from the task-funding finding (`devdocs/inquiries/2026-06-17_02-26__task-funding-escrow-hold/finding.md`), the settlement finding (`devdocs/inquiries/2026-06-17_06-41__settlement-payout-refund/finding.md`), and the wallet-linkage finding (`devdocs/inquiries/2026-06-17_02-02__wallet-linkage/finding.md`), within the launch finding's settled frame. Each was re-tested, not absorbed.

- **Commitment:** A custodial platform hot-wallet holds the funds.
  - **Source:** the minimal-launch finding (the settled frame).
  - **Re-test status:** RE-TESTED — commitment confirmed but frame revised (bounded).
  - **Evidence:** Confirmed — one custodial hot-wallet. The re-test added the *frame*: the key's blast-radius is the hot float, so the custodial commitment is safe **only with an enforced hot-cap + sweep** (start-small alone does not bound the float, because balances and escrow accumulate). And it is *bounded in time*: the eventual contract-escrow graduation is the path off custody entirely. The custodial commitment holds, but as "bounded custody," not "custody forever."

- **Commitment:** One rail per task.
  - **Source:** the minimal-launch finding.
  - **Re-test status:** RE-TESTED — commitment confirmed.
  - **Evidence:** The multi-rail registry pins one rail per task; USDT-on-TON is a jetton-variant on the same wallet, not a competing rail, so single-rail-per-task is unaffected by the USDT graduation.

- **Commitment:** One TON address covers TON and USDT-on-TON (jettons).
  - **Source:** the wallet-linkage finding.
  - **Re-test status:** RE-TESTED — commitment confirmed.
  - **Evidence:** USDT-on-TON is a jetton at the same TON wallet address; the USDT graduation reuses the one custodial wallet, key, and address, adding only jetton-aware send/watch. The commitment is what makes USDT a *light* graduation.

- **Commitment:** The TON Connect funding API is quarantined (unvalidated; comment-matching is the fallback).
  - **Source:** the task-funding finding.
  - **Re-test status:** RE-TESTED — resolved as a primitive-with-a-fallback.
  - **Evidence:** The rail provides TON Connect as a `resolve`/funding primitive to be validated, but ships on the comment-matching manual floor without it. The quarantine becomes a buildable-with-a-fallback rather than a blocker; the fallback inherits funding's exchange-stripped-comment failure class (→ operator queue).

- **Commitment:** The outbound-send seam is quarantined (settlement's refund-send needs it).
  - **Source:** the settlement finding.
  - **Re-test status:** RE-TESTED — resolved.
  - **Evidence:** The rail's unified `send` primitive *is* the outbound seam — one sign-and-send serving both the settlement refund-send and the withdrawal-send. It is a known TON operation (operator-signs is the floor), and the seqno gives the on-chain exactly-once that complements settlement's database-level exactly-once.

- **Commitment:** The @username resolution is quarantined (wallet-linkage's @username cash-out; paste is the fallback).
  - **Source:** the wallet-linkage finding.
  - **Re-test status:** RE-TESTED — resolved as a primitive-with-a-fallback.
  - **Evidence:** The rail provides @username resolution via the Telegram Wallet (to be validated), shipping on the paste-an-address floor without it. The fallback inherits wallet-linkage's paste-typo loss class — which is exactly what the @username automation, once validated, eliminates.

## Next Actions

### MUST

- **What:** Build the manual-floor launch slice — the operator runbook + the ledger-recording path (the operator does all chain I/O by hand; the platform records `tx_ref`/`coin_ticker`).
  - **Who:** the backend (a thin ledger-recording surface) + an operator runbook doc.
  - **Gate:** condition-bound — this is the launch slice; it ships the money loop with no TON code.
  - **Why:** it unblocks the entire money loop end-to-end at start-small with zero blockchain build and zero unvalidated external API.

- **What:** Decide and implement the launch key-custody model — the trusted-founder operator-wallet bootstrap, the enforced hot-cap + sweep-to-cold, the operator per-send controls, and the explicit expiry triggers.
  - **Who:** the founder/operator + the backend (the cap/sweep enforcement).
  - **Gate:** condition-bound — before any real funds are held; the bootstrap is valid only while the operator is the trusted founder and the float is under the cap.
  - **Why:** the custodial wallet is the system's biggest loss vector; the launch posture is float-bounding (an enforced cap + sweep), and the operator-as-custodian bootstrap must carry its own expiry (operator-not-founder OR float-over-cap → platform-held key).

- **What:** Build the deposit-watcher (the watch/confirm primitive) — watch incoming, confirm finality, confirm outbound sends (`Payment.status`), idempotent on transaction hash.
  - **Who:** the backend (a TON API poller).
  - **Gate:** observable — near-immediately after the manual floor, because reading deposits by hand doesn't scale past a handful and is error-prone.
  - **Why:** it is the first automation; manual deposit-reading is the floor's weakest point.

- **What:** Build the send primitive (sign-and-send + seqno, the unified refund/withdrawal seam, two-layer exactly-once) for the automated rail.
  - **Who:** the backend (a TON SDK signer).
  - **Gate:** condition-bound — when automated signing replaces operator-signs.
  - **Why:** the seqno gives on-chain exactly-once (complementing settlement's database guard); it is the one signing path and must be secured.

### COULD

- **What:** Validate the external APIs (the Telegram @wallet for @username, TON Connect for funding, and the TON API/SDK choice) and layer them on as automation.
  - **Who:** whoever integrates each API (spikes + testnet round-trips).
  - **Gate:** condition-bound — after the manual floor ships; each has a manual fallback.
  - **Why:** they are conversion/automation optimizations, not prerequisites.
  - **Depends-on:** MUST item "the manual-floor launch slice." This COULD is GATED — the floor is the floor; the APIs improve it but do not block it.

- **What:** Build the thin rail interface + multi-rail registry (the Provider/Signer/Resolver shape), and the @username resolver automation.
  - **Who:** the backend.
  - **Gate:** condition-bound — formalize the interface only when USDT-on-TON actually graduates.
  - **Why:** premature multi-rail abstraction is YAGNI; the interface earns its keep at the second rail.

### DEFERRED

- **What:** The USDT-on-TON jetton graduation (jetton-aware send/watch on the same wallet).
  - **Gate:** condition-bound — when stable-value demand appears.
  - **Why (if revived):** stable-value payouts; a light graduation reusing the one custodial wallet/address.

- **What:** MPC/multisig key hardening, then contract-escrow (the non-custodial re-architecture).
  - **Gate:** observable — MPC when the float/liability grows past the hot-cap comfort zone; contract-escrow when custodial liability bites (likely its own inquiry).
  - **Why (if revived):** the custody-hardening chain away from a single hot-key; contract-escrow takes the platform off custodial liability entirely.

## Reasoning

The headline architecture — a thin Provider/Signer/Resolver adapter whose launch form is a ledger + an operator runbook — survived critique as the grounded core, and four independent generative lines converging on it (web3's ethers.js Provider/Signer split, the operator-wallet + ledger combination, the adapter-interface redesign, and the no-platform-chain-code-at-launch inversion) is the main reason confidence is high. The critique's defense was decisive: strip away the launch-window assumptions and the core still stands — a chain-bytes adapter that owns no money decisions, with a two-layer exactly-once send, on one custodial wallet — fully grounded in the greenfield codebase, the existing `coin_ticker`/`tx_ref` ledger fields, the three inherited money-finding seams, and the canonical web3 shape.

**What was rejected, and why:**

- **Non-custodial from day one** (contract-escrow at launch) was killed: it is a heavy re-architecture that changes the money concepts and slows launch; custodial-with-start-small is proportionate. It survives only as the *terminal* graduation.

- **A heavy multi-rail plugin framework at launch** was killed (YAGNI): the interface stays thin and TON-shaped; it formalizes only when USDT actually graduates.

- **The rail owning money decisions** (which-task, the gates) was killed by the parse-not-match boundary: the rail provides chain-bytes; the money concepts decide. Keeping this clean is what makes the rail a reusable substrate.

- **MPC/multisig at launch** was killed as disproportionate to start-small: the launch posture is float-bounding (an enforced cap + sweep), and MPC graduates when the float grows.

**The corrections the critique forced** (carried into Next Actions) are the most important reasoning to preserve:

- The innovation's "zero platform TON code at launch" was sharpened: it is true as a *de-risking* claim, but the **deposit-watcher is the first near-immediate automation** — manual deposit-reading is the floor's weakest point.

- The innovation's "start-small bounds the custodial risk" was sharpened: small per-task amounts are **not** a small float (balances and escrow accumulate), so the posture must be an **enforced hot-cap + sweep**, not a passive assumption.

- The innovation's "operator's wallet IS the hot-wallet" was refined to a **trusted-founder, time-boxed bootstrap** — when the operator is the custodian, there is no control between them and the funds, so it must carry explicit expiry triggers.

## Open Questions

### Monitoring
- **The float-accumulation curve** — how fast the hot float grows from un-withdrawn balances (delayed by the two-phase hold) plus concurrent funded-task escrow. Observable once tasks and withdrawals flow. It sets the enforced hot-cap and the sweep cadence, and it triggers the MPC graduation.

### Research Frontiers
- **Contract-escrow** — the non-custodial trust model where an on-chain contract holds the funds instead of the platform. It changes what funding and settlement mean (no custodial `escrow_hold` ledger rows), so it is a re-architecture, not a feature — likely its own future inquiry, triggered when custodial liability or volume bites.

### Refinement Triggers
- **The operator-as-custodian bootstrap expires** when the operator is not the trusted founder OR the float exceeds the hot-cap — at which point the platform must hold the key itself (with controls), then MPC/multisig.
- **The external-API automations unblock** when each is validated (the Telegram @wallet for @username; TON Connect for funding; the TON API/SDK for the watcher/signer) — each replacing a manual fallback.
- **The USDT-on-TON graduation opens** when stable-value demand appears (a light jetton graduation on the same wallet).

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
The TON rail — the custodial hot-wallet, the send/confirm primitives, the deposit-comment reconciliation, and pay-to-Telegram-username. Launch: TON native. Simpler: TON only, operator sends manually. Graduates: add USDT (ideally USDT-on-TON) when stable-value demand appears; add contract escrow when liability/volume bites.

now dive deeep into this one
```

</details>
