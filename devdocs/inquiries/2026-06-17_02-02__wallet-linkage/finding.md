---
status: active
model: claude-opus-4-8[1m]
effort: max
---
# Finding: Wallet Linkage

## Question

This is a deep-dive of **concept C1 (wallet linkage)** from the minimal-launch finding (`devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/finding.md`). Crowdjump is a Telegram-based marketplace where task posters ("Launchers") pay verified humans ("Jumpers") in crypto for digital tasks. "Wallet linkage" was sketched as: *capture where a Jumper (and a Launcher, for refunds) receives crypto — launch by linking an in-Telegram TON wallet, simpler by pasting an address at payout time, graduating when paste-friction or wrong-address sends recur.*

The question: **fully work out the wallet-linkage concept** — its data model, the link/validate/edit flows on both clients (the Telegram bot and the web client), the mechanism choice, and the edge cases — within the money decisions already settled this session:

- **public real-money launch, amounts start small** (the user chose to launch to real strangers with real money rather than a closed beta);
- **settlement is a backend** `off | points | real_crypto`, and inside `real_crypto` a **multi-rail registry** (TON first, USDT-on-TON second, coexisting), with **one rail per task** to start;
- **custodial** (the platform holds a hot wallet and sends payouts), with a **two-phase hold** (a claw-back window) on payouts.

The goal: a deep design spec serving four motivations — ship-readiness (it's the first concept on the money path), money-safety (crypto sends are irreversible), conversion (it's the user-facing on-ramp), and de-risk-hidden-complexity (the one-line sketch hides real nuance).

## Finding Summary

- **The sketch mis-scopes the concept. Correctly, wallet linkage is "the withdrawal destination of an internal balance" — not a two-way wallet connect captured before payout.** It is outbound-only (where the platform *sends* money), and it happens at cash-out time, not before.

- **The already-decided two-phase hold *forces* an internal-balance model.** A payout is held for N days before a Jumper can take it. You cannot "hold" crypto you have already sent on-chain (it's irreversible). So a held payout is necessarily an **internal balance** (a ledger credit), and the Jumper **withdraws** it later. A Jumper therefore earns with **no wallet at all**; linkage only happens at cash-out.

- **The default payout is a one-tap cash-out to the Jumper's Telegram @username — no address, no paste.** Because the app is a Telegram bot, the Jumper already has a Telegram identity, and Telegram's built-in wallet (@wallet) can send to a username. This **eliminates the single biggest loss cause** — a valid-but-wrong pasted address — for the default user, who never types an address.

- **The balance accumulates and sweeps out; it is not pushed per-payout.** Sweeping every individual payout would waste network ("gas") fees on frequent small amounts. Instead the balance accrues, and the Jumper either taps "cash out to my Telegram" or it auto-sweeps on a threshold/dormancy rule (sweep the money *out*, never seize it). This also keeps the platform from holding balances long (consistent with start-small / minimize-custody).

- **Pasting an external TON address is the self-custody escape — and the resilience hedge.** Crypto-native Jumpers who want their own wallet can paste a validated address. This path must be built (even if hidden behind the @username default) because it is the fallback if Telegram's @wallet ever becomes unavailable — one external dependency must not be able to strand all payouts.

- **The whole default rests on one external fact that must be validated first:** can @wallet programmatically pay a @username, including a recipient who hasn't activated their wallet yet — and does it confirm delivery? Until that's confirmed, the pasted-address path is the only un-quarantined payout route.

- **The Launcher refund side mostly dissolves.** A refund goes back to the address that funded the task (the platform saw the sender at funding time), with an operator override for edge cases — no separate Launcher wallet-linkage flow.

- **One TON address covers both TON and USDT-on-TON.** USDT-on-TON is a "jetton" sent to the same TON address, so there is no need for per-coin addresses.

- **The concept shrinks dramatically.** The decomposition's five pieces (a withdrawal operation, a destination resolver, a two-client UI, a refund flow, a data model) collapse for the default Jumper into **a balance view + a one-tap cash-out + a hidden paste-fallback** — leaner *and* safer than the original sketch.

## Finding

Wallet linkage is the first thing on Crowdjump's money path: until you can get paid, nothing else in the marketplace matters to a Jumper. The sketch made it look like a small UI task ("link a TON wallet, or paste an address"). The deep-dive found it is both *smaller* and *differently shaped* than that — and that the shape is dictated by a decision already made elsewhere.

### 1. The reframe: a withdrawal destination, not a wallet connect

Two facts about the settled design collapse the concept:

- **Custodial means outbound-only.** The platform receives the Launcher's funding into its *own* wallet (that's a different concept — task funding) and *sends* money out to users. So wallet linkage is only ever "where do we send money *to* a user" — a payout destination. It is never a two-way wallet connection the way a crypto app that *spends* your funds would need.

- **The two-phase hold forces an internal balance.** The settled design holds each payout for a few days (a claw-back window) before the Jumper can take it. But you cannot hold back crypto you have already sent — an on-chain transfer is irreversible. The only way to "hold" a payout is to *not send it yet* — to credit the Jumper an **internal balance** (a row on the platform's existing payment ledger) that they **withdraw** later. The hold isn't a separate feature sitting next to wallet linkage; it *is* the internal balance, in its pre-withdrawable state.

Put together: a Jumper does a task, gets verified, and accrues a balance — **with no wallet, no address, nothing linked.** Wallet linkage only enters the picture when they cash out. That single move drops the concept's criticality (you don't need it to *pay* people, only to let them *withdraw*) and changes its safety model entirely (more below).

### 2. The default: a one-tap cash-out to the Telegram identity

Because Crowdjump *is* a Telegram bot, every user already has a Telegram identity, and Telegram's built-in wallet (@wallet) can send TON to a username. So the default cash-out needs **no address at all**: the Jumper taps "send my balance to my Telegram," and the money arrives in their in-Telegram wallet.

This matters most for safety. The single biggest way people lose crypto is sending to a valid-but-wrong address — a typo, a paste of the wrong thing, an exchange address that needed a memo. **The default user never types an address**, so that entire class of loss is gone for them. It is also the lowest-friction possible on-ramp: no wallet to install, nothing to paste, at exactly the moment (being owed money) when friction is most costly.

One correction the critique forced: do **not** sweep each payout to @username the instant its hold clears. Each send costs a small network fee, and a Jumper doing many small tasks would rack up many tiny fees. Instead the balance **accumulates**, and it leaves either when the Jumper taps cash-out or when an automatic **threshold/dormancy sweep** fires (e.g., once the balance crosses an amount, or after the account goes idle). The sweep always sends the money *out* to the user — it never confiscates it. Accumulating-then-sweeping also keeps the platform from sitting on user balances for long, which fits the "start small, don't hold a lot of custody" stance.

### 3. The escape hatch and the hedge: pasting an external address

Some Jumpers are crypto-natives who want their earnings in their *own* self-custody wallet, not Telegram's. For them, the cash-out offers a **paste-an-external-TON-address** path, with real validation (correct format, checksum, mainnet not testnet, the right address type, and warnings for the classic mistakes like an exchange address that needs a memo) plus a **hold on a never-seen address** (a new withdrawal destination waits a little longer / gets an operator glance — a standard fraud control).

This path is not just for self-custody users — it is the **resilience hedge**. The entire @username default depends on Telegram's @wallet behaving. If @wallet were ever restricted or unavailable, an @username-only design would strand *every* payout. So the paste path must exist (even if hidden behind the default) so that one external dependency can never freeze all cash-outs.

### 4. The one fact to validate first

The default rests on a single external unknown: **can @wallet be told, programmatically, to pay a given @username — and what happens if that user has never opened their @wallet?** Does it hold the funds pending, or bounce them? And is there a delivery confirmation, so a cash-out is not "fire and forget"? This is the same Telegram-wallet dependency the minimal-launch finding had already flagged for validation, now sharpened to the precise sub-question. Until it's answered, the pasted-address path is the only payout route that doesn't depend on an unverified assumption — which is exactly why that path is built first as the backstop.

### 5. The smaller pieces, resolved

- **The data model is minimal.** The balance is the *existing* payment ledger (no new balance store) — specifically a *derived* view of it (`balance = credits − sends`), where a cash-out is an idempotent ledger row rather than a mutable "debit" that could fail halfway and lose money. The @username default needs **no new field at all** (the Telegram id is already on the user record). The only new table is a record of cash-outs. An optional stored external address exists only if "remember my address" is offered.

- **Both clients render the same server-driven flow** (show balance, one-tap cash-out, confirm, optional paste) — the same pattern the clarifier component already uses, so the bot and web client can't drift.

- **The Launcher refund** goes back to whatever address funded the task (captured at funding), with an operator override — no separate Launcher linkage to build.

- **TON Connect** (a richer "connect your wallet" protocol with built-in ownership proof) is a deferred upgrade, not a launch need — it graduates in if/when pasting causes friction or wrong-sends.

- **One design invariant to hold:** *where* the money goes (the destination: @username vs an external address) and *which coin* it is (the rail: TON vs USDT-on-TON) are **separate axes**. They must not be merged into one setting — the same mistake that was corrected for the settlement backend earlier this session.

## Next Actions

### MUST
- **What:** Validate the @wallet behavior — that it can programmatically pay a @username, how it handles a recipient who hasn't activated their wallet (hold vs bounce), and whether it confirms delivery.
  **Who:** the build session (an external Telegram/TON platform check).
  **Gate:** before building the @username cash-out path (the default).
  **Why:** the entire default payout rests on this; if it fails or is unconfirmable, the design leads with the pasted-address path instead.

- **What:** Build the internal balance as a derived view of the payment ledger (balance = credits − sends; a cash-out is an idempotent ledger row), with the two-phase hold expressed as a held-vs-withdrawable split.
  **Who:** the build session.
  **Gate:** at implementation start (the safe core every other piece reads).
  **Why:** prevents the debit-then-fail loss class and reuses built infrastructure; it is the substrate for cash-out and sweep.

### COULD
- **What:** Build the one-tap @username cash-out + the accumulate/threshold-or-dormancy auto-sweep (sweep-out, not seize), with delivery confirmation.
  **Who:** the build session.
  **Gate:** after the @wallet validation (MUST) confirms the behavior.
  **Why:** the headline default — eliminates the paste-error loss class and gives a zero-friction payout.
  **Depends-on:** MUST item "validate @wallet behavior". GATED — do not build the @username path until @wallet is confirmed.

- **What:** Build the paste-external-address path (validation + new-address-hold) as the self-custody escape and the @wallet-outage hedge — even if hidden behind the default.
  **Who:** the build session.
  **Gate:** alongside or before the @username path (it is the un-quarantined fallback).
  **Why:** ensures one external dependency cannot strand all payouts, and serves crypto-native users.
  **Depends-on:** none — it is deliberately the path that does NOT depend on the MUST, so it can ship first as the backstop.

### DEFERRED
- **What:** TON Connect (prefill + ownership proof) as a heavier link mechanism. **Gate:** when pasting causes observed friction or wrong-address sends recur. **Why:** a UX/safety upgrade to the paste path, not a launch need.
- **What:** Balance-as-product (the platform as the user's wallet; a fiat-like balance users hold and spend). **Gate:** a dedicated product-strategy decision. **Why:** the bigger bet; the threshold-auto-sweep is its launch-safe slice, while the full version adds custody liability that conflicts with start-small.

## Reasoning

**Why "withdrawal destination of an internal balance" beat "link a wallet before payout."** The decisive move was noticing that the already-accepted two-phase hold *forces* an internal balance — you cannot hold an irreversible on-chain send, so a held payout must be a ledger credit the user withdraws. This was tested against the obvious alternative (a "push" model that stores each Jumper's wallet and auto-sends every payout to it). The push model was killed on structural grounds: it directly contradicts the hold (there is nothing to hold if you've already sent), and it would store-and-auto-send to addresses, which is the dangerous case for irreversible loss. The internal-balance model isn't a preference — it's entailed.

**Why @username-first is a safety argument, not just a convenience.** The strongest objection to defaulting to Telegram's wallet was that crypto-natives want self-custody and that @wallet is an external dependency. Both are real, and both are answered by keeping the pasted-address path (as escape and hedge). What the objection does not overturn is that the @username default removes the paste-error loss class entirely for the default user — the biggest single cause of irreversible loss — while requiring zero wallet install. The safety win and the friction win point the same way.

**Why the auto-sweep was refined, not adopted as-is.** Innovation proposed auto-sweeping each payout to @username the moment its hold cleared, dissolving the withdrawal operation entirely. The critique's gas-economics objection held: per-payout sends waste fees on frequent small amounts. The fix was a refinement, not a kill — accumulate a balance and sweep on a threshold/dormancy (or a one-tap), which keeps the no-paste safety and the low friction while fixing the fee problem. So the withdrawal operation *shrinks* (to a one-tap, no-address cash-out) rather than vanishing.

**Why the Launcher side dissolved.** A refund is just an outbound send, and the platform already saw the Launcher's address when they funded the task — so a refund defaults to the funding source, and no separate Launcher wallet-linkage flow needs to exist. An operator override covers the case where the funding source isn't a safe return target.

**What was deferred and why.** TON Connect (a full wallet-connect with ownership proof) is genuinely nicer but unneeded at launch — user-initiated cash-out with a confirm is the well-understood exchange-withdrawal model, which doesn't require ownership proof. The "platform as wallet / fiat-like balance" idea is a larger product bet that adds custody liability; the threshold-auto-sweep captures its launch-safe slice (don't hold balances long).

## Open Questions

### Blocked
- The @username cash-out path is blocked on validating @wallet's behavior (the MUST) — specifically the un-activated-recipient case and delivery confirmation.

### Refinement Triggers
- The sweep threshold, the dormancy window, and who absorbs network fees (deduct from payout vs platform-absorbs) are config knobs to calibrate once real payout volume exists.
- If pasting causes observed friction or wrong-address sends, TON Connect graduates in.
- If a regulator or Telegram restricts @wallet payouts, the pasted-address hedge becomes the primary path rather than the fallback.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
Money half

Wallet linkage — capture where a Jumper (and a Launcher, for refunds) receives crypto. Launch: link an in-Telegram TON wallet. Simpler: the Jumper pastes an address at payout time (nothing stored). Graduates: when paste-friction or wrong-address sends recur.

lets dive deep into this one
```

</details>
