# Articulate-Simple — The TON Rail (Custodial Hot-Wallet)

## User Input

```text
The TON rail — the custodial hot-wallet, the send/confirm primitives, the deposit-comment reconciliation, and pay-to-Telegram-username. Launch: TON native. Simpler: TON only, operator sends manually. Graduates: add USDT (ideally USDT-on-TON) when stable-value demand appears; add contract escrow when liability/volume bites.

now dive deeep into this one

---
SAVE OUTPUT TO: /Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_07-11__ton-rail-custodial-wallet/articulate_simple.md
```

---

## Itemize

- **count:** 1
- **items:**
  - **Item A** — "Deep-dive the TON rail concept: the custodial hot-wallet (+ key custody), the send/confirm primitives, the deposit-comment reconciliation, and pay-to-Telegram-username — TON-native at launch (operator sends manually as the simpler form), graduating to USDT-on-TON and contract escrow."

**Keep-together rationale:** the four named sub-components (the custodial hot-wallet · the send/confirm primitives · the deposit-comment reconciliation · pay-to-Telegram-username) are the *parts of one concept* — the rail (the chain-I/O substrate beneath the money ledger): one custodial wallet, its send/confirm I/O, its receive-side comment parsing, its username-pay. They are not four independent work items (none can be specified as a separable deliverable without the others — they share the one wallet + the one key + the one rail). The launch / simpler / graduates lines are a single maturity-staging description (the same pattern the sibling money concepts used). No clause-boundary or deliverable-type split → count = 1.

---

## Item A — Per-item Articulation

**Item text:** "Deep-dive the TON rail (custodial hot-wallet + key custody; send/confirm/watch primitives; deposit-comment reconciliation; pay-to-username; TON-native launch → USDT/contract-escrow graduations)."

### Stage 2 — Meta-questions + MQA

#### MQ1 — verdict-axis: *"What is the user asking for?"*
**Answer (identified-ambiguities-list):**
- **deliverable kind:** `specify the rail concept fully` vs `decide the open sub-questions` (which TON API/library; the custodial-key custody model; the pay-to-username mechanism; the multi-rail abstraction that the USDT/contract-escrow graduations plug into) vs `decompose to buildable pieces` vs `stress-test the security/integrity failure modes`.
- **"rail" scope:** the `custodial hot-wallet` (key custody) vs the `send/confirm primitives` (the chain I/O) vs the `deposit-comment reconciliation` (receive-side parsing) vs `pay-to-Telegram-username` (the @username resolution) vs the `rail ABSTRACTION` (the interface the money concepts call, that USDT-on-TON + contract-escrow later implement) vs all of these.

#### MQ2 — context-need axis: *"What context does the response need that isn't in the statement?"*
**Answer (identified-ambiguities-list):**
- **verdict (what prior outputs/state are needed):** the settled money frame (custodial · `off | points | real_crypto` · single-rail-per-task · TON-first · two-phase-hold · public-real-money/start-small); the **three money findings** — task-funding (`devdocs/inquiries/2026-06-17_02-26__task-funding-escrow-hold/finding.md` — consumes the rail's *receive/confirm* side; quarantined the **TON-Connect funding-request + proof** API), settlement (`devdocs/inquiries/2026-06-17_06-41__settlement-payout-refund/finding.md` — its refund-send emits to the rail's *send* side; quarantined the **outbound-send seam**), wallet-linkage (`devdocs/inquiries/2026-06-17_02-02__wallet-linkage/finding.md` — **@username cash-out** quarantined the **@wallet / username→address** resolution; one TON address covers TON + USDT-on-TON jettons); project state (the `Payment` ledger has `coin_ticker` + `tx_ref`; **no wallet/key model exists yet**; the product is a Telegram bot, so @username / Telegram Wallet is reachable).
- **kinds:** whether the deliverable is a written spec, a resolved decision-set, or a rail-adapter interface + the send/confirm/watch primitives + the key-custody model + the multi-rail registry.
- **stance:** the rail abstraction — is this JUST the concrete TON rail, or the **rail INTERFACE** that funding/settlement/withdrawal call and that the USDT/contract-escrow graduations later implement? (The graduations imply a multi-rail abstraction is in view.)

#### MQ3 — intent-axis (WHAT): *"What action-endpoint is plausible?"*
**Answer (identified-ambiguities-list):**
- a `design spec covering the nuances` vs a `key-custody decision` (single hot-wallet key / HD-derived / MPC / multisig; hot-vs-cold split; operator-signs vs platform-signs) vs a `build decomposition` vs a `security-risk map` (the custodial key is the concentration point).
- **which part:** the `custodial wallet/key` vs the `send/confirm I/O` vs the `deposit reconciliation` vs `pay-to-username` vs the `multi-rail abstraction`.
- **the pay-to-username mechanism (load-bearing sub-ambiguity):** WHAT exactly is "pay-to-Telegram-username" — TON Connect / the Telegram **Wallet (@wallet)** / a username→address resolution service? This is the same dependency the wallet-linkage finding quarantined.

#### MQ4 — boundary-axis: *"What is the user explicitly excluding?"*
**Answer (identified-ambiguities-list):** the statement carries no in-line exclusions, but the settled frame + the three money findings make these extrinsic exclusions perceivable:
- the **money-accounting layer** (the ledger, the escrow/balance/two-phase-hold, the gates) — the rail is the chain-I/O *beneath* it; the money concepts own the accounting, the rail owns the bytes-on-chain.
- the **reconciliation/release LOGIC** (which-task-owns-a-deposit; the funded-gate; the release-gate) — owned by funding/settlement; the rail provides only the *receive feed + comment parsing* and the *send*, not the decisions.
- **re-deciding** the settlement-backend shape, the launch stance, or single-rail-per-task (settled).
- the **USDT + contract-escrow graduations** as *launch* scope — they are named as *later* (the launch is TON-native); whether the design must *accommodate* them now (the abstraction) vs *defer* them entirely is the open boundary.

#### MQA — Meta-question alignment
**reconcile** + **surface:**
- **Reconcile (joint axis):** MQ1's "rail scope → the rail ABSTRACTION" and MQ3's "which part + the multi-rail abstraction" and MQ4's "the USDT/contract-escrow graduations" all name the **same underlying axis — the rail-abstraction axis**: is the deliverable the *concrete TON rail*, or the *rail INTERFACE* that funding/settlement/withdrawal call and that the USDT-on-TON + contract-escrow graduations plug into (with the TON rail as the first implementation)? Folded into one axis. This is the inquiry's load-bearing ambiguity. Preserved, not resolved.
- **Surface (irreducible overlap):** MQ3's "pay-to-username mechanism" overlaps with MQ2's verdict sub-axis (the wallet-linkage finding's **@wallet quarantine**): "pay-to-Telegram-username" is the same external dependency the wallet-linkage finding deferred — the overlap is named (this inquiry is where that quarantine gets resolved or re-deferred), not forced into a single reading.

### Stage 3 — Deconstruct + MultiDepth

#### Deconstruct
**Tuple `(deliverable, kinds, bounds)`:**
- **deliverable:** a deep design spec of the TON rail (the chain-I/O substrate beneath the money ledger).
- **kinds:** a custodial hot-wallet + key-custody model + the send/confirm/watch primitives (outbound sign-and-send; inbound + outbound finality confirmation) + the deposit-comment reconciliation (receive-side comment parsing → a deposit event) + pay-to-Telegram-username (@username → address resolution) + the rail-abstraction/interface (that funding/settlement/withdrawal call; that USDT-on-TON + contract-escrow graduate into) + a multi-rail registry.
- **bounds:** the rail / chain-I/O layer *beneath* the money ledger, within the settled frame; **serves** the three money concepts (receive/confirm → funding; send → settlement + withdrawal; @username → withdrawal); **excludes** the money-accounting + the reconciliation/release logic (those call the rail).

**Late-split check:** the four sub-components are NOT four items — they share one custodial wallet, one key, one rail; each is a facet of the single rail concept. Keep-together holds; count remains 1.

#### MultiDepth
**Literal-statement:** "The TON rail — the custodial hot-wallet, the send/confirm primitives, the deposit-comment reconciliation, and pay-to-Telegram-username. Launch: TON native. Simpler: TON only, operator sends manually. Graduates: add USDT (ideally USDT-on-TON) when stable-value demand appears; add contract escrow when liability/volume bites. Now dive deep into this one."

**Identified-purpose-motivation-ambiguities (WHY-axis):**
- **security / key-custody-safety** — the custodial hot-wallet is the platform's single biggest security concentration: all escrow + all balances sit behind one signing key; a key compromise is total loss. This is the rail's defining risk.
- **ship-readiness** — the rail is the **lowest layer**; nothing in the money loop works without it (funding can't receive a deposit, settlement can't refund, withdrawal can't send). It is the foundation the three money findings all stand on.
- **de-risk-the-external-dependency** — the rail is where **all three prior money inquiries' quarantines live** (TON-Connect-funding, the outbound-send seam, the @wallet @username resolution); this inquiry is where those quarantines get resolved or consciously re-deferred.
- **future-proofing / extensibility** — the multi-rail abstraction (the USDT-on-TON + contract-escrow graduations) is what lets the platform add stable-value and on-chain escrow later without re-architecting the money loop.

### Stage 4 — Rephrase (Considered Articulations)

Bounded by: deliverable = a design spec; identified ambiguities = the rail-abstraction axis (concrete-TON vs the rail-interface), the key-custody model, the pay-to-username mechanism, the quarantine-resolution, the multi-rail graduation; NOT-list = the money-accounting / the reconciliation-release logic / re-deciding-the-stance; substrate = warm (the three money findings + the settled frame).

1. **Design-spec-with-nuances (literal):** specify the TON rail fully — the custodial hot-wallet + key-custody, the send/confirm/watch primitives, the deposit-comment reconciliation, the pay-to-username — within the settled frame.
2. **Rail-abstraction-first:** design the **rail INTERFACE** that funding/settlement/withdrawal call (receive · confirm · send · resolve-username) and that USDT-on-TON + contract-escrow later implement; the concrete TON rail is the first implementation.
3. **Key-custody-security-first:** design the custodial hot-wallet's key model (single-key / HD / MPC / multisig; hot-vs-cold split; operator-signs vs platform-signs) as the security chokepoint, and let the primitives follow.
4. **Resolve-the-quarantines:** nail down the three external dependencies the prior money inquiries quarantined — the TON-Connect funding-request + proof, the outbound-send seam, the @username→address (@wallet) resolution — validating the APIs and defining the fallbacks.
5. **Build-decomposition:** decompose the rail into the custodial wallet/key, the send primitive, the watch/confirm primitive, the comment-reconciliation parser, the username-resolver, and the multi-rail registry — with interfaces and dependency order.
6. **Minimal-throwaway:** specify only the leanest TON-native form (one hot-wallet, operator-signs manually, watch incoming for comments, pay @username) and name precisely when/why USDT and contract-escrow graduate.

---

## Statement-Level Bundle

- **Itemize count:** 1
- **Per-item identifiers:** Item A — "Deep-dive the TON rail (custodial hot-wallet + send/confirm primitives + deposit-comment reconciliation + pay-to-username; TON-native → USDT/contract-escrow)."
- **LAYER 1 self-check (single LIGHT pass):**
  - Mode 1 Premature-split — not fired (count = 1; the 4 sub-components share one wallet/key/rail).
  - Mode 2 Late multi-item — not fired (checked at Deconstruct; facets of one concept).
  - Mode 3 MQ bounded-extensibility — not fired (no fifth axis).
  - Mode 4 Per-operation firing missed — not fired (all operations emitted).
  - Mode 5 MQ2 missing verdict/kinds/stance — not fired (all three present).
  - Mode 6 MQ2 missing kinds/stance specifically — not fired.
  - Mode 7 2-shape violation — not fired (every MQ answer is an identified-ambiguities-list; no commitments).
  - Mode 8 AMBIGUITY-NATURE conflation — not fired (MQ3 = WHAT/endpoints; MultiDepth = WHY/motivations; clean).
  - Mode 9 Considered-articulations drift — not fired (all 6 preserve the spec deliverable-shape, span identified ambiguities, exclude NOT-list vocab, stay within the warm substrate).
- **Friction:** low — the concept is well-scoped, the three money findings give strong warm substrate, and the load-bearing ambiguities (the rail-abstraction axis + the pay-to-username/@wallet quarantine) are cleanly identifiable.

## Self-Assessment Verdict

**HIGH-PROCEED** — clean self-check (zero fires) + low friction. The two load-bearing opennesses (the **rail-abstraction axis** — concrete-TON-rail vs the rail-interface-that-accommodates-USDT/contract-escrow — and the **pay-to-username mechanism** = the wallet-linkage @wallet quarantine) are preserved as ambiguities for the downstream pipeline, not adjudicated here.
