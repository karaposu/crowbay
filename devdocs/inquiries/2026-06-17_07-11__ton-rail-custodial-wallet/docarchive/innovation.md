# Innovation — The TON Rail (Custodial Hot-Wallet)

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_07-11__ton-rail-custodial-wallet/_branch.md` (seed = the 6 decomposition pieces; the sketch named the leanest form "TON only, operator sends manually").

## Seed + Methodology-Mode

**Seed:** the rail pieces (P1 custodial-wallet+key · P2 send · P3 watch/confirm · P4 parse · P5 resolve · P6 interface/registry), reframed by sensemaking as **a thin chain-I/O substrate over one custodial wallet, shippable on the manual floor** (the three quarantines are one shape), seqno-protected send, USDT a light jetton-graduation, **greenfield**. Where are the emergent collapses, inversions, simplifications?
**Inherited mode:** Standard-default. **Alternative named:** Contrarian-rethink — challenge whether the platform needs a custodial wallet at all (non-custodial from day one). **What follows:** harder pressure on the custody + the manual floor → surfaces the operator-wallet-as-the-rail + the no-platform-chain-code-at-launch reframe. **Decision:** Standard-default, route the contrarian work through the **Inherited Frame Audit**.

**Central assumptions (audit):** A1 the rail is custodial · A2 the rail is a thin substrate (no money decisions) · A3 the manual floor ships the rail · A4 the send is seqno-protected (on-chain exactly-once) · A5 TON-first, one wallet, single-rail-per-task.

---

## Phase 2 — Generate (7 mechanisms × generic / focused / contrarian)

**1. Lens Shifting (Framer)**
- *generic* — under a **"the rail is a driver, not a system"** lens: it's a thin adapter (like a DB driver or a payment-gateway SDK) the money concepts plug into; all the intelligence is above it.
- *focused (P1)* — under a **"start-small bounds the custody"** lens: the hot-wallet's risk is proportional to the float, and the float is bounded by start-small → the custodial key is a *small-blast-radius* concern at launch, a *large* one at scale (hence MPC/contract-escrow).
- *contrarian* — under a **"non-custodial from day one"** lens: TON Connect + on-chain escrow, the platform never holds a key. (challenges A1.) → fails for launch (contract-escrow is heavy; custodial-with-start-small is proportionate) but names the terminal graduation.

**2. Combination (Generator)**
- *generic* — **the operator's own TON wallet app + the platform's ledger = the leanest custody**: the operator's wallet IS the hot-wallet at launch (the platform tracks the ledger; the operator signs in their app) — no key in the platform at the very start.
- *focused* — **seqno (P2) + the DB-exactly-once (settlement) = a two-layer exactly-once send**: the DB guard prevents *issuing* a duplicate; the seqno prevents the chain *accepting* one; an idempotency-key→seqno mapping makes a send replay-safe end-to-end.
- *contrarian* — **the manual floor + the ledger = a complete rail with zero chain-automation**: the platform writes ledger rows + the operator does ALL chain I/O by hand → the rail is *a ledger + an operator runbook*, no TON code at all. *(near-miss — confirms the floor is genuinely complete; the TON code is automation.)*

**3. Inversion (Framer; depth-checked)**
- *generic* — "the platform watches the chain + signs sends" → "the OPERATOR does the chain I/O; the platform records it" (component) → again → "**the rail's launch form has NO platform-side chain code — it's a ledger + an operator runbook; the TON integration is an automation layer added later**" (system; P2/P3 shrink to operator-actions at launch).
- *focused (P1)* — "the platform holds the custodial key" → "**the key's blast-radius is the hot float, not the total — the design problem is float-bounding, not key-hardening**" (system; hot-cold-split + float-limit is the launch security, not MPC).
- *contrarian (A2)* — "the rail is a passive substrate the money concepts call" → "the rail PUSHES events up (deposits, confirms)" → depth-check: both true → **the rail is a bidirectional adapter — *called* for sends/resolves, an *event-source* for deposits/confirms** (refines the interface shape).

**4. Constraint Manipulation (Framer; both directions)**
- *ADD* — "the platform must never hold more than N in the hot-wallet" → forces the hot-cold-split + float-limit + sweep; bounds the blast-radius by construction.
- *ADD* — "every send carries an idempotency key mapped to a seqno" → exactly-once-send by construction.
- *REMOVE* — "remove the platform-side signing key at launch" → the operator's wallet app holds the float (= Combination-generic); the leanest custody.
- *REMOVE* — "remove the multi-rail abstraction at launch" → TON-concrete; add the interface only when USDT graduates (the YAGNI caveat).

**5. Absence Recognition (Generator; both levels)**
- *patch* — **gas-reserve management** — the hot-wallet needs TON for gas on every send; who tops it up, and what happens when it's empty (sends stall)?
- *patch* — **reorg / failed-send recovery** — a failed send or a post-confirmation reorg; `Payment.status=failed` → **retry with the SAME seqno** (idempotent — the chain rejects the duplicate).
- *redesign (from-scratch)* — the rail would be **a payment-rail adapter interface** — the web3 **Provider/Signer split** (ethers.js): a `Signer` (P1+P2: key + sign) + a `Provider` (P3+P4: read + emit events) + a `Resolver` (P5: address lookup). The money concepts depend on the interface, not on TON.
- *redesign (already-present)* — the `Payment` ledger **already** has `coin_ticker` + `tx_ref` → the rail's binding points exist; the rail is the missing **executor** beneath an anticipated ledger (writes `tx_ref` on a send/deposit, reads `coin_ticker` to pick the rail).

**6. Domain Transfer (Generator; native + different)**
- *native (web3)* — **the Provider/Signer split** (ethers.js / web3.js / a TON SDK): a read-only Provider (chain queries + event subscriptions) + a Signer (key custody + signing). Maps exactly to P3+P4 (Provider) + P1+P2 (Signer) + P5 (Resolver). **The canonical rail shape.**
- *native (fintech / Stripe-Connect)* — **the custodial-balance + payout + idempotency-key model**: Stripe holds a balance, pays out on instruction, idempotency-keys on every mutating call → the custodial hot-wallet + the send + seqno/idempotency.
- *different (telephony / carrier gateway)* — a thin gateway the app sends through + receives delivery-receipts from; the app owns the logic, the gateway owns the wire → validates the **thin-substrate / parse-not-match** boundary (the rail owns the wire, not the meaning).

**7. Extrapolation (Generator)**
- *generic* — volume × the custodial float = a growing key-compromise blast-radius → the MPC/multisig graduation; the hot-cold-split buys time.
- *focused* — the operator-signs floor becomes a bottleneck → platform-auto-sign (the key moves in-platform) → which RAISES the blast-radius → which triggers MPC/contract-escrow. **The graduations chain.**
- *contrarian* — **as liability grows, the custodial model itself becomes the risk** → contract-escrow (non-custodial, on-chain hold) is the terminal graduation; the platform stops holding funds. **The rail's evolution is *away from* custody.**

---

## Inherited Frame Audit

| Assumption | Type | Challenged? | By |
|---|---|---|---|
| A1 the rail is custodial | Design | **YES** | non-custodial-from-day-one (Lens-contrarian) FAILED for launch [heavy] but names contract-escrow as terminal; operator-wallet-as-custody (Combination/Constraint-REMOVE) = the leanest launch |
| A2 thin substrate (no money decisions) | Belief | **YES → refined** | the event-source inversion → a **bidirectional adapter** (called + event-source) |
| A3 the manual floor ships the rail | Belief | **YES → strengthened** | "the floor is incomplete" FAILED — the ledger + operator-runbook IS complete (zero TON code) |
| A4 seqno = on-chain exactly-once | Belief | **YES → strengthened** | combined with the DB-exactly-once → a two-layer exactly-once send |
| A5 TON-first / one-wallet / single-rail | Design | **YES → survived** | "remove the multi-rail abstraction" (YAGNI) → TON-concrete at launch, the interface at the USDT graduation |

All five challenged → audit **strengthens** (the Provider/Signer/Resolver shape + the no-platform-chain-code-at-launch are the big simplifications; custodial-with-start-small survived; the evolution-away-from-custody is the roadmap). No override.

---

## Phase 3 — Test (survivors + dispositions)

| # | Candidate | Nov | Survives | Fertile | Action | Mech-indep | Disposition |
|---|---|---|---|---|---|---|---|
| **E1** | **The rail is a Provider/Signer/Resolver adapter** (the web3 shape: Signer[key+sign] · Provider[read+emit] · Resolver[address] behind a thin TON-shaped interface) | HIGH | survives — ethers.js + TON SDK convergence | HIGH | HIGH | domain + absence + combination (3) | **ACTIONABLE** — the headline shape |
| **E2** | **The manual floor IS a complete rail — a ledger + an operator runbook with ZERO platform-side TON code** (the operator does all chain I/O; the platform records) | HIGH | survives — genuinely shippable; the TON integration is automation | HIGH | HIGH | inversion + combination | **ACTIONABLE** — the launch slice |
| **E3** | **The custodial-key problem is float-bounding, not key-hardening** (blast-radius = the hot float, bounded by start-small + hot-cold-split + float-limit; MPC graduates) | HIGH | survives | HIGH | HIGH | lens + inversion + constraint | **ACTIONABLE** — the launch security posture |
| **E4** | **Two-layer exactly-once send** (DB-guard prevents issuing a dup; seqno prevents the chain accepting one; idempotency-key→seqno) | MED-HIGH | survives | HIGH | HIGH | combination + constraint | **ACTIONABLE** — the send-integrity story |
| **E8** | **The graduation chain AWAY from custody** (operator-signs → auto-sign → MPC/multisig → contract-escrow; each triggered by volume/liability) | MED-HIGH | survives | HIGH | HIGH | extrapolation | **ACTIONABLE** — the roadmap |
| **E6** | **The rail is a bidirectional adapter** (called for send/resolve; an event-source for deposit/confirm) | MED | survives | MED | HIGH | inversion | **ACTIONABLE** — refines E1's interface |
| **E7** | **USDT-on-TON reuses the same Signer/Provider on the same wallet** (jetton-aware; a light graduation); contract-escrow is a different (non-custodial) Provider | MED | survives | MED | HIGH | domain | **ACTIONABLE** — the graduation mechanism |
| **E9** | **Gas-reserve + failed-send-retry (idempotent on seqno)** (the operational edges) | MED | survives | MED | HIGH | absence | **ACTIONABLE** — fold into P2/P3 |
| **E5** | **The operator's own wallet app IS the launch hot-wallet** (no platform-side key at the very start; the platform only tracks the ledger) | MED-HIGH | survives — the leanest custody; *but trusts the operator* | HIGH | needs the operator-control caveat | combination + constraint | **REFINE** — the zero-key-management launch, gated on operator-diversion controls (limits/start-small) |

**RE-TEST trigger:** E2 (manual floor = ledger + runbook, zero TON code) + E5 (operator's wallet IS the hot-wallet) recast the decomposition's "P1/P2/P3 are the heaviest." Re-tested: **at the very launch (the floor), P1/P2/P3 are operator-actions + ledger-rows, NOT platform TON code** → the heaviness is the *automation* (the graduations), not the launch. The launch rail is trivially light (a ledger + a runbook); the TON SDK integration is the *first* graduation. ✓ A big simplification — the rail ships with no TON code at all.

---

## Assembly Check — the emergent architecture

Combining the ACTIONABLE survivors:

> **The TON rail is a Provider/Signer/Resolver adapter beneath the money ledger — and its launch form is a ledger + an operator runbook with ZERO platform-side TON code.** The canonical shape (E1, from web3's ethers.js): a **Signer** (key + signs sends — P1+P2), a **Provider** (reads the chain, emits deposit + confirm events — P3+P4), a **Resolver** (@username → address — P5), behind a thin TON-shaped interface the money concepts call *and* that pushes events up (a bidirectional adapter, E6). But **at launch none of that is platform code**: the operator's own TON wallet app is the hot-wallet (E5), the operator signs every send + reads every deposit + pastes every address by hand, and the platform records `tx_ref` + `coin_ticker` on the ledger (E2). The three quarantined APIs (TON Connect, the @wallet, automated signing) and the TON SDK itself are **the first automation graduation**, not launch prerequisites. The custodial-key risk is a **float-bounding** problem (E3) — start-small + a hot-cold split + a float-limit bound the blast-radius — and the whole evolution is a **graduation chain *away from* custody** (E8): operator-signs → auto-sign → MPC/multisig → contract-escrow. Exactly-once-send is **two-layer** (E4: DB-guard + seqno); USDT-on-TON reuses the same Signer/Provider on the same wallet (E7).

**Emergent value:** the deep realization is that **the rail's launch form requires no platform-side blockchain code at all** — it is a ledger (which exists) plus an operator runbook. The "TON rail," which sounds like the scariest, lowest-level piece, is at launch the *lightest* (E2/E5): the platform records what the operator does by hand. The TON SDK, the watcher, the automated signer, the @wallet resolver — all of it is **automation layered on a working manual rail**, and all of it is the *graduation*, triggered by volume/liability. This collapses the rail's launch risk to near-zero (no key-management, no chain-watching, no unvalidated external API), and serves ship-readiness (the money loop closes end-to-end on the manual rail), security (start-small bounds the operator-held float; the evolution moves *away from* custody), and de-risk-the-dependency (the three quarantines + the TON SDK are all post-launch). The canonical Provider/Signer/Resolver shape (E1) is the target the automation graduates into. One genuine caveat: the operator-as-custodian at launch (E5) **trusts the operator** — operator-diversion is the launch risk that the controls (per-send limits / approval) + start-small bound.

---

## Telemetry

- Generators: **4/4** (Combination, Absence, Domain-Transfer, Extrapolation) · Framers: **3/3** (Lens, Constraint, Inversion)
- **Convergence: YES** — Domain (ethers.js Provider/Signer) + Combination (operator-wallet + ledger) + Absence (the adapter-interface redesign) + Inversion (no-platform-chain-code-at-launch) converge on **"the rail is a Provider/Signer/Resolver adapter whose launch form is a ledger + an operator runbook"** (E1+E2). High confidence.
- Survivors tested: **9/9** (8 ACTIONABLE, 1 REFINE [E5 operator-as-custodian gated on diversion-controls]) · RE-TEST fired (the launch rail is a ledger+runbook, not TON code; the heaviness is the automation/graduation).
- Inherited Frame Audit: fired-and-satisfied (all 5 challenged; A2 refined, A3/A4 strengthened, A5 survived; non-custodial FAILED-for-launch-but-named-as-terminal; no override).
- Failure modes observed: **none** — not premature-eval; not single-mechanism (7); not early-frame-lock (kept going past the adapter-shape to the zero-TON-code-launch + the graduation-chain); not innovation-without-grounding (ethers.js + Stripe + the repo's `coin_ticker`/`tx_ref` + greenfield); not exhaustion; not survival-bias (the non-custodial + operator-custodian inversions surfaced honestly, with E5's operator-trust caveat named).
- **Overall: PROCEED** — the **"Provider/Signer/Resolver adapter, launch = a ledger + an operator runbook with zero platform-side TON code, custody is float-bounding, evolution away from custody"** architecture is the headline for Critique, with the operator-diversion-at-launch as its one named caveat and the @wallet/TON-Connect/TON-SDK as post-launch automation.
