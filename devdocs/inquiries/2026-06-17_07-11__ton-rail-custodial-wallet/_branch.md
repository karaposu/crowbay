# Branch: The TON Rail — Custodial Hot-Wallet

## Source Input

The user's raw request, preserved verbatim (also in `articulate_simple.md`'s `## User Input`):

```text
The TON rail — the custodial hot-wallet, the send/confirm primitives, the deposit-comment reconciliation, and pay-to-Telegram-username. Launch: TON native. Simpler: TON only, operator sends manually. Graduates: add USDT (ideally USDT-on-TON) when stable-value demand appears; add contract escrow when liability/volume bites.

now dive deeep into this one
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-17_07-11__ton-rail-custodial-wallet/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** Item A — "Deep-dive the TON rail (custodial hot-wallet + send/confirm primitives + deposit-comment reconciliation + pay-to-username; TON-native → USDT/contract-escrow)"
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none

## Question

**Item A (literal-statement):** "The TON rail — the custodial hot-wallet, the send/confirm primitives, the deposit-comment reconciliation, and pay-to-Telegram-username. Launch: TON native. Simpler: TON only, operator sends manually. Graduates: add USDT (ideally USDT-on-TON) when stable-value demand appears; add contract escrow when liability/volume bites. Now dive deep into this one."

**What KIND of ask this is (MQ1, verdict-axis — preserved as ambiguities):**
- `deliverable kind`: fully **specify** the rail concept **vs** **decide** the open sub-questions (which TON API/library; the custodial-key custody model; the pay-to-username mechanism; the multi-rail abstraction the USDT/contract-escrow graduations plug into) **vs** **decompose** to buildable pieces **vs** **stress-test** the security/integrity failure modes.
- `"rail" scope`: the **custodial hot-wallet** (key custody) **vs** the **send/confirm primitives** (the chain I/O) **vs** the **deposit-comment reconciliation** (receive-side parsing) **vs** **pay-to-Telegram-username** (the @username resolution) **vs** the **rail ABSTRACTION** (the interface the money concepts call, that USDT-on-TON + contract-escrow later implement) **vs** all.

**What action-endpoint is plausible (MQ3, intent-axis WHAT — preserved as ambiguities):**
- a **design spec covering the nuances** **vs** a **key-custody decision** (single hot-wallet key / HD-derived / MPC / multisig; hot-vs-cold split; operator-signs vs platform-signs) **vs** a **build decomposition** **vs** a **security-risk map** (the custodial key is the concentration point);
- `which part`: the **custodial wallet/key** **vs** the **send/confirm I/O** **vs** the **deposit reconciliation** **vs** **pay-to-username** **vs** the **multi-rail abstraction**;
- `the pay-to-username mechanism` (**load-bearing sub-ambiguity**): WHAT exactly is "pay-to-Telegram-username" — TON Connect / the Telegram **Wallet (@wallet)** / a username→address resolution? (the same dependency the wallet-linkage finding quarantined.)

## Goal

**Deliverable shape (Deconstruct):** a **deep design spec of the TON rail** (the chain-I/O substrate beneath the money ledger) — the **custodial hot-wallet + key-custody model**, the **send/confirm/watch primitives** (outbound sign-and-send; inbound + outbound finality confirmation), the **deposit-comment reconciliation** (receive-side comment parsing → a deposit event), the **pay-to-Telegram-username** (@username → address resolution), the **rail-abstraction/interface** (that funding/settlement/withdrawal call; that USDT-on-TON + contract-escrow graduate into), and a **multi-rail registry**. Bounds: the rail / chain-I/O layer *beneath* the money ledger, within the settled frame; **serves** the three money concepts (receive/confirm → funding; send → settlement + withdrawal; @username → withdrawal); **excludes** the money-accounting + the reconciliation/release logic (those *call* the rail).

**What motivations a good answer might serve (MultiDepth WHY-axis — preserved as ambiguities):**
- `security / key-custody-safety` — the custodial hot-wallet is the platform's single biggest security concentration: all escrow + all balances behind one signing key; a key compromise is total loss. The rail's defining risk.
- `ship-readiness` — the rail is the **lowest layer**; nothing in the money loop works without it (no receive → no funding; no send → no settlement-refund / no withdrawal). It is the foundation the three money findings all stand on.
- `de-risk-the-external-dependency` — the rail is where **all three prior money inquiries' quarantines live** (TON-Connect-funding, the outbound-send seam, the @wallet @username resolution); this inquiry resolves them or consciously re-defers them.
- `future-proofing / extensibility` — the multi-rail abstraction (USDT-on-TON + contract-escrow graduations) lets the platform add stable-value + on-chain escrow later without re-architecting the money loop.

**Context a good answer needs (MQ2, context-need — preserved as ambiguities):**
- `verdict`: the settled frame (custodial · `off | points | real_crypto` · single-rail-per-task · TON-first · two-phase-hold) + the **three money findings** — task-funding (consumes the rail's *receive/confirm*; quarantined the **TON-Connect funding-request + proof** API), settlement (its refund-send emits to the rail's *send*; quarantined the **outbound-send seam**; the refund-send is the sole irreversible act), wallet-linkage (**@username cash-out** quarantined the **@wallet / username→address** resolution; one TON address covers TON + USDT-on-TON jettons) + project state (the `Payment` ledger has `coin_ticker` + `tx_ref`; **no wallet/key model exists yet**; the product is a Telegram bot → @username / Telegram Wallet is reachable).
- `kinds`: whether the deliverable is a written spec, a resolved decision-set, or a rail-adapter interface + the send/confirm/watch primitives + the key-custody model + the multi-rail registry.
- `stance`: the rail abstraction — JUST the concrete TON rail, or the **rail INTERFACE** that funding/settlement/withdrawal call and that the USDT/contract-escrow graduations later implement.

**Negative spec — what would explicitly fail (MQ4, boundary-axis):**
- the **money-accounting layer** (the ledger, the escrow/balance/two-phase-hold, the gates) — the rail is the chain-I/O *beneath* it; the money concepts own the accounting, the rail owns the bytes-on-chain;
- the **reconciliation/release LOGIC** (which-task-owns-a-deposit; the funded-gate; the release-gate) — owned by funding/settlement; the rail provides only the *receive feed + comment parsing* and the *send*, not the decisions;
- **re-deciding** the settlement-backend shape, the launch stance, or single-rail-per-task (settled);
- the **USDT + contract-escrow graduations** as *launch* scope — named as *later* (the launch is TON-native); whether the design must *accommodate* them now (the abstraction) vs *defer* them is the open boundary.

## Considered Articulations

The downstream pipeline operates over this set, not over one chosen reading.

- **Item A — "Deep-dive the TON rail":**
  1. **Design-spec-with-nuances (literal):** specify the TON rail fully — the custodial hot-wallet + key-custody, the send/confirm/watch primitives, the deposit-comment reconciliation, the pay-to-username — within the settled frame.
  2. **Rail-abstraction-first:** design the **rail INTERFACE** that funding/settlement/withdrawal call (receive · confirm · send · resolve-username) and that USDT-on-TON + contract-escrow later implement; the concrete TON rail is the first implementation.
  3. **Key-custody-security-first:** design the custodial hot-wallet's key model (single-key / HD / MPC / multisig; hot-vs-cold split; operator-signs vs platform-signs) as the security chokepoint, and let the primitives follow.
  4. **Resolve-the-quarantines:** nail down the three external dependencies the prior money inquiries quarantined — the TON-Connect funding-request + proof, the outbound-send seam, the @username→address (@wallet) resolution — validating the APIs and defining the fallbacks.
  5. **Build-decomposition:** decompose the rail into the custodial wallet/key, the send primitive, the watch/confirm primitive, the comment-reconciliation parser, the username-resolver, and the multi-rail registry — with interfaces and dependency order.
  6. **Minimal-throwaway:** specify only the leanest TON-native form (one hot-wallet, operator-signs manually, watch incoming for comments, pay @username) and name precisely when/why USDT and contract-escrow graduate.

## Scope Check

**Question covers goal.** The question (deep-dive the TON rail — the custodial wallet, the send/confirm I/O, the deposit reconciliation, pay-to-username) maps onto the deliverable bounds (a rail design spec beneath the money ledger, serving the three money concepts, within the settled frame).

**Specific-vs-pattern check:** the input names a specific concept (the rail) with a specific sketch (custodial hot-wallet · send/confirm · comment-reconciliation · pay-to-username · TON-native → USDT/contract-escrow). Read as the **concept itself, fully** — the wallet/key model + the primitives + the reconciliation + the username-pay + the multi-rail abstraction — treating the sketch as the starting point, not the scope ceiling.

**Two open axes preserved (not resolved here):**
- **deliverable-shape** — spec-with-nuances vs rail-abstraction-first vs key-custody-security-first vs resolve-the-quarantines vs decomposition vs minimal-throwaway;
- **the rail-abstraction sub-decision** — the concrete TON rail vs the rail INTERFACE that accommodates the USDT-on-TON + contract-escrow graduations (with TON as the first implementation); coupled to whether the graduations are accommodated-now vs deferred.

## Synthesis Trigger

This inquiry is the **rail beneath the three money concepts** — it inherits the load-bearing commitments (and especially the **deferred external-dependency quarantines**) from three prior findings (MQ2's verdict sub-axis named all three as needed context). The rail is where those quarantines get resolved or consciously re-deferred.

- `devdocs/inquiries/2026-06-17_02-26__task-funding-escrow-hold/finding.md` — funding **consumes the rail's receive/confirm side**; it quarantined the **TON-Connect funding-request + proof** API (the rail must resolve it or define the comment-fallback); the deposit-comment reconciliation lives here.
- `devdocs/inquiries/2026-06-17_06-41__settlement-payout-refund/finding.md` — settlement's refund-send **emits to the rail's send side**; it quarantined the **outbound-send seam** (the rail must provide it); the refund-send is the sole irreversible act; the rail's send is shared between refund + withdrawal.
- `devdocs/inquiries/2026-06-17_02-02__wallet-linkage/finding.md` — withdrawal's **@username cash-out** quarantined the **@wallet / username→address** resolution (the rail must resolve it or define the paste-fallback); **one TON address covers TON + USDT-on-TON jettons** (the multi-rail constraint).
- (transitive) `devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/finding.md` — the settled frame: **custodial hot-wallet**, **single-rail-per-task**, **TON-first**, `off|points|real_crypto`.

CONCLUDE will require an `## Inherited Commitments Re-test` section. Sensemaking and Critique must actually re-test these — in particular: (a) do the **three quarantines** (TON-Connect-funding, the outbound-send seam, the @username resolution) get RESOLVED here, or re-deferred — and what fallback does each carry? (b) does **single-rail-per-task + one-TON-address-covers-jettons** shape the multi-rail abstraction (the USDT-on-TON graduation reuses the same address/wallet)? (c) is the **custodial hot-wallet** key model safe enough for public real-money (the security concentration the whole loop rests on)? (d) does the rail's **send seam** correctly unify the refund-send (settlement) + the withdrawal-send (wallet-linkage) as one signing path?
