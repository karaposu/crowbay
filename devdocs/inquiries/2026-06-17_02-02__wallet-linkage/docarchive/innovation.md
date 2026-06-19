# Innovation — Wallet Linkage

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_02-02__wallet-linkage/_branch.md` (seed = the 5 decomposition pieces; the user asked for "smaller simpler scopes").

## Seed + Methodology-Mode

**Seed:** the wallet-linkage pieces (P1 withdrawal-op · P2 destination-resolver · P3 refund · P4 two-client UI · P5 model), reframed by sensemaking as **"the withdrawal destination of an internal balance."** Where are the simplest-safe forms, cross-piece collapses, and load-bearing inversions?
**Inherited mode:** Standard-default. **Alternative named:** Contrarian-rethink — challenge whether a withdrawal operation, or linkage at all, even needs to exist. **What follows under the alternative:** harder pressure on "the user withdraws" / "we must capture a destination" → surfaces auto-sweep + the-Telegram-identity-IS-the-destination. **Decision:** run Standard-default, route the contrarian work through the **Inherited Frame Audit** on the five central assumptions.

**Central assumptions (for the audit):** A1 a withdrawal operation exists · A2 linkage is needed at all · A3 @username-first · A4 an internal balance · A5 the user provides the destination.

---

## Phase 2 — Generate (7 mechanisms × generic / focused / contrarian)

**1. Lens Shifting (Framer)**
- *generic* — under a **"the platform IS the wallet"** lens, the internal balance isn't a stopgap, it's the product; withdrawal is the rare escape hatch (reframes P1/P5 from temporary to primary).
- *focused (P2)* — under a **"Telegram is the identity layer"** lens, @username isn't a payout *option*, it's THE account; external address is the edge case, not a co-equal.
- *contrarian* — under a **"no withdrawal at all"** lens: the balance **auto-sweeps to @username when the hold clears**. No withdrawal UI, no resolver, no paste — money just arrives in the user's Telegram wallet. (challenges A1.)

**2. Combination (Generator)**
- *generic* — **two-phase hold + @username sweep**: "held balance auto-pays to @username when the hold clears" → folds P1 + the hold + P2-default into one scheduled job; the Jumper does nothing.
- *focused* — destination-resolver (P2) + rail-registry (C4) look like "registries of how money moves" → **near-miss: keep them separate.** Destination (*where*: @username/paste) and rail (*which coin*: TON/USDT) are different axes — the user already corrected this exact conflation for settlement. *Preserved as a guard, not a merge.*
- *contrarian* — **wallet linkage + phone-verify**: the phone-verify flow ("verify a contact method") IS the payout-method flow ("verify a payout method"); reuse the built pattern.

**3. Inversion (Framer; depth-checked)**
- *generic* — "the user provides the destination" → "the platform already has it" (component) → again → "**we never capture it — the Telegram account IS the destination**" (system level: for a Telegram-native app the payout destination is the identity, not a separate datum). Kills the linkage concept for the default case. (challenges A2/A5.)
- *focused (P1 safety)* — "debit the balance on send-success" → "**don't debit — the balance is a derived view of (credits − sends)**" (system: a send is a ledger row; double-send is prevented by idempotency on the send-row, not a debit-then-fail guard). Cleaner + race-free.
- *contrarian* — "linkage is a Jumper concern" → "a platform concern": the user never touches crypto; sees a fiat-like balance; "cash out" triggers an off-ramp. (the balance-as-product bet.)

**4. Constraint Manipulation (Framer; both directions)**
- *ADD* — "@username-only at launch (no paste)" → removes P2's paste adapter + validation + P5's address storage → the leanest safe launch (sensemaking's flag).
- *ADD* — "a withdrawal to a never-seen external address waits longer / needs operator ok" (new-address-hold) → a fraud control for the paste path.
- *REMOVE* — "remove the withdrawal step" → auto-sweep to @username (= Lens/Inversion contrarian).
- *REMOVE* — "remove the internal balance" → **fails**: the two-phase hold needs held state; the hold IS the minimal internal balance → **internal-balance is irreducible given the hold** (the REMOVE confirms it, doesn't kill it).

**5. Absence Recognition (Generator; both levels)**
- *patch* — **abandoned/unwithdrawn balance** (a Jumper earns, never returns) — the 5 pieces have a size cap but no **dormancy policy** (auto-sweep after X / escheat).
- *patch* — **@wallet un-activated-recipient behavior** — if you send to @username but the user hasn't activated @wallet, does it hold pending or bounce? Unknown and load-bearing for auto-sweep.
- *redesign (from-scratch)* — a single **"earnings" object per user, always payable to their Telegram identity** subsumes P1/P2/P4; wallet linkage as a concept exists only because we assumed external self-custody mattered at launch — it may not.
- *redesign (already-present)* — the app **already addresses every user by their Telegram identity** (the bot IS their Telegram); "pay the Telegram user" is the existing addressing applied to money — not new.

**6. Domain Transfer (Generator; native + different)**
- *native (crypto exchange)* — Binance/Coinbase: internal balance + user-initiated withdraw + **new-address 24h hold** + address whitelist + confirm. Validates P1/P2; imports the new-address-hold (E4).
- *native (Telegram)* — bots already disburse to users via @wallet; "a bot pays a Telegram user" is established; the destination is the user_id.
- *different (PayPal/Venmo)* — **pay-to-identifier-now, cash-out-later, unclaimed-expires**: you send to an email/phone, the recipient links a bank later, unclaimed payouts expire. **Exactly the @username + internal-balance + dormancy shape** — a solved pattern. Strong cross-domain validation.

**7. Extrapolation (Generator)**
- *generic* — as Crowdjump grows, more crypto-native Jumpers want self-custody → the paste/TON-Connect path's importance grows; @username-only has a known expiry.
- *focused* — Telegram pushing @wallet toward ~1B users → @username-payout gets MORE reliable over time; the @wallet dependency de-risks as TON/Telegram integration deepens.
- *contrarian* — if a regulator or Telegram restricts @wallet payouts (deplatform risk) → the @username path could vanish overnight → **the paste-external fallback is a resilience hedge, not optional**; never be @username-ONLY without paste designed/ready.

---

## Inherited Frame Audit

| Assumption | Type | Challenged? | By |
|---|---|---|---|
| A1 a withdrawal operation exists | Design | **YES** | auto-sweep (Lens/Inversion/Constraint contrarian) |
| A2 linkage is needed at all | Belief | **YES** | "the Telegram account IS the destination" (Inversion-generic) |
| A3 @username-first | Design | **YES** | Extrapolation-contrarian (deplatform risk → paste is a hedge) + crypto-native pull |
| A4 an internal balance | Belief | **YES → survived** | Constraint-REMOVE tried to remove it; the hold makes it irreducible (stronger, not killed) |
| A5 the user provides the destination | Design | **YES** | "the platform already has it (the Telegram id)" (Inversion) |

All five challenged → audit **strengthens** the answer (the @username-as-identity / auto-sweep direction is the simplification; the paste-fallback is the resilience hedge; internal-balance survived removal). No override; one pass.

---

## Phase 3 — Test (survivors + dispositions)

| # | Candidate | Nov | Survives | Fertile | Action | Mech-indep | Disposition |
|---|---|---|---|---|---|---|---|
| **E1** | **Auto-sweep to @username when the hold clears** (no withdrawal op/UI/paste for the default case) — *refined:* default-sweep **with an opt-out** to keep-a-balance + withdraw-external | HIGH | survives — Jumper does nothing; money lands in their Telegram; *conditional on @wallet un-activated-recipient behavior* | HIGH | HIGH (a scheduled job) | Lens+Inversion+Constraint+Combination (4) | **ACTIONABLE (conditional)** — the headline |
| **E2** | **Balance = derived view of the ledger** (a send is a row; idempotent on a withdrawal/send id; no mutable debit) | MED-HIGH | survives — race-free; the ledger-truth pattern | HIGH | HIGH | inversion + the Payment-ledger pattern | **ACTIONABLE** — fold into P1/P5 |
| **E3** | **Pay-to-identifier-now / cash-out-later / unclaimed-expires** (PayPal pattern) → supplies the dormancy/abandoned-balance policy | MED-HIGH | survives — solved pattern | HIGH | HIGH | domain-transfer | **ACTIONABLE** — the dormancy/escheat policy E1 needs |
| **E4** | **New-address-hold** (a paste to a never-seen external address waits longer / operator ok) | MED | survives — standard fraud control | MED | HIGH | domain-transfer | **ACTIONABLE** — fold into the paste path (P1/P2) |
| **E5** | **Reuse the phone-verify pattern** for the payout-method | MED | survives — reuse a built flow | MED | HIGH | combination | **ACTIONABLE** — P2/P5 |
| **E6** | **@username-only at launch** (drop paste/validation/storage) | MED-HIGH | PARTIAL — Extrapolation-contrarian: a @wallet outage/deplatform strands everyone if paste isn't ready | HIGH | needs the hedge | constraint-ADD | **REFINE** — launch @username-default but **build the paste-fallback** (even if hidden) so one dependency can't strand all payouts |
| **E7** | **Internal-balance-as-product** (platform is the wallet; fiat-like balance) | HIGH | PARTIAL — a bigger custody-liability bet; conflicts with start-small/minimize-custody | HIGH | defer | Lens/Inversion contrarian | **RESEARCH FRONTIER** — product-strategy, not a launch mechanic; **auto-sweep (E1) is its launch-safe slice** (don't hold balances long — sweep them out) |
| **E8** | **Destination/rail axis-separation guard** (don't merge P2 with the rail registry) | — | — | — | — | combination near-miss | **GUARD (KILL the merge)** — keep *where* (@username/paste) and *which coin* (TON/USDT) separate; the user corrected this exact conflation for settlement |

**RE-TEST trigger:** E1 (auto-sweep) recasts the decomposition's "P1 + P2 + P4 are the heaviest pieces." Re-tested: **at launch they largely DISSOLVE** for the default Jumper — no withdrawal operation, no destination resolver, no withdrawal UI; just a sweep job + a derived-balance view. The decomposition's balance-lean (P1/P2 heaviest) holds only for the *self-custody escape path*, which is the minority. ✓ This is the inquiry's biggest re-frame.

---

## Assembly Check — the emergent architecture

Combining the ACTIONABLE survivors:

> **Wallet linkage at launch is almost nothing.** A verified-paid Jumper accrues an **internal balance** = a *derived view* of the `Payment` ledger (E2). When the **two-phase hold clears, the balance auto-sweeps to the Jumper's Telegram @username via @wallet (E1)** — they do nothing; money arrives in their Telegram. The decomposition's withdrawal-op + destination-resolver + withdrawal-UI (P1/P2/P4) **collapse to a scheduled sweep job + a balance view** for the default case. **Self-custody is the escape hatch:** an opt-out to keep-a-balance + withdraw to a pasted external address (E6 paste-fallback — built but secondary, with the new-address-hold E4). **Dormant/unclaimed balances** follow pay-to-identifier-expires (E3). The payout-method **reuses the phone-verify pattern** (E5). Launcher refunds auto-go to the funding sender (P3, unchanged). *Where* (@username/paste) and *which coin* (TON/USDT) stay separate axes (E8 guard).

**Emergent value:** the concept shrinks from "build a wallet-linkage + withdrawal system" to **"build a sweep job + a derived-balance view + a hidden paste-fallback."** That is dramatically leaner AND safer — auto-sweep **eliminates the user-paste-error loss class entirely** for the default Jumper (no address is ever typed) — serving de-risk-hidden-complexity + money-safety + ship-fast at once. The whole thing rests on **one external fact to validate first:** does @wallet auto-receive for a recipient who hasn't activated their wallet? (The same @wallet quarantine from the launch finding, now sharpened to the un-activated-recipient sub-question.)

---

## Telemetry

- Generators: **4/4** (Combination, Absence, Domain-Transfer, Extrapolation) · Framers: **3/3** (Lens, Constraint, Inversion)
- **Convergence: YES** — Lens + Inversion + Constraint + Combination (4 mechanisms) converge on **auto-sweep-to-@username** (E1); Domain-transfer (PayPal) independently validates the pay-to-identifier shape. High confidence.
- Survivors tested: **8/8** (5 ACTIONABLE, 1 REFINE, 1 FRONTIER, 1 GUARD/KILL) · RE-TEST fired (P1/P2/P4 dissolve at launch).
- Inherited Frame Audit: fired-and-satisfied (all 5 assumptions challenged; A4 survived removal — stronger; no override).
- Failure modes observed: **none** — not premature-eval (generated before testing); not single-mechanism (7); not early-frame-lock (kept going past auto-sweep to the dormancy + axis-guard); not innovation-without-grounding (grounded in @wallet/PayPal/exchange patterns + the repo); not exhaustion; not survival-bias (the uncomfortable balance-as-product E7 and the @username-only risk E6 were surfaced, not buried).
- **Overall: PROCEED** — the emergent **"auto-sweep-to-@username, withdrawal-mostly-dissolves"** architecture is the headline for Critique, with the @wallet-un-activated-recipient fact as its single load-bearing dependency.
