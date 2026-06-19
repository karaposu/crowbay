# Sensemaking — Wallet Linkage

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_02-02__wallet-linkage/_branch.md` (with `surfacing.md`'s 36 design elements + 5 frontier pivots).

---

## SV1 — Baseline Understanding

Wallet linkage lets a Crowdjump user tell the platform where to receive crypto. The sketch: link an in-Telegram TON wallet (launch) or paste an address at payout time (simpler). The deep-dive = fully specify how a Jumper (and a Launcher, for refunds) does this — the data model, flows, validation, and edge cases.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- **C1** — crypto sends are **irreversible**; a wrong address = permanent loss. *(the dominant constraint)*
- **C2** — TON-first; USDT-on-TON is a **jetton sent to the SAME TON address** → **one TON address per user covers both rails**.
- **C3** — the model is **custodial**: the platform receives the Launcher's funding into its OWN wallet and **sends** payouts/refunds OUT to users. So wallet linkage is the **outbound** destination — "where we send money TO" — not an inbound deposit address.
- **C4** — two clients (Telegram bot + web); the bot is Telegram-native (TON Connect + @wallet live there).
- **C5** — phone-verification exists — a built "verify a contact method" precedent.
- **C6** — the `User` model has no wallet field (a migration).
- **C7** — Launcher refunds are **rare** → a Launcher address is needed lazily/rarely (asymmetric with the Jumper).

**Key Insights**
- **KI1** — **Wallet linkage is OUTBOUND-only.** Custodial means the platform receives funding into its own wallet (that's the funding concept C2) and sends money OUT to users. So linkage = "where do we send TO a user" — a payout/refund destination, not a two-way wallet connect. This narrows the concept sharply.
- **KI2** — **The two-phase hold already forces an internal-balance model.** The settled design holds a payout N days before a Jumper can take it. You cannot "hold" crypto you've already sent on-chain (irreversible). So a held payout is necessarily an **internal balance** (a ledger credit), and the Jumper **withdraws** it later. ⇒ linkage is a **withdrawal-time, user-initiated** concern, not a platform-push-at-payout concern; a Jumper earns with **no wallet at all**.
- **KI3** — **@username (pay to the Telegram account via @wallet) needs no wallet and no address** — the Jumper already has Telegram. Lowest-friction on-ramp; cost = account-loss risk + dependence on @wallet.
- **KI4** — **@username eliminates the paste-error class entirely** — the single biggest irreversible-loss cause (a valid-but-wrong pasted address). A strong *safety* argument, not just convenience.
- **KI5** — **"Link a wallet" (TON Connect) is over-built for launch.** For outbound payouts you don't need a *connected* wallet, just a *destination*. The minimal safe form: at withdrawal the user provides a destination (@username or pasted address), confirms it, and the platform sends. TON Connect becomes a UX/proof upgrade, not a requirement.

**Structural Points**
- **SP1** — three layers: (a) WHERE money goes (the destination) · (b) WHEN it's captured (push-at-payout vs pull-at-withdrawal) · (c) HOW it's validated (format/checksum/ownership/confirm).
- **SP2** — the model splits on push-vs-pull: **push** (send each payout to a stored address — needs linkage before payout, high criticality) vs **pull/internal** (credit a balance, withdraw on demand — linkage only at cash-out, lower criticality, user-initiated).
- **SP3** — the Launcher refund is a degenerate outbound case — and if funding is an on-chain deposit, the platform **saw the sender address** → it can refund to the funding source automatically (no separate Launcher linkage).

**Foundational Principles**
- **FP1** — house style: plain services, config knobs, reuse patterns (phone-verify as the verify-a-contact precedent; off|mock|real staging).
- **FP2** — money-safety = irreversibility-aware: validate + confirm + (ideally) user-initiated + hold.
- **FP3** — Telegram-native = lean on the identity/wallet the user already has (@username / @wallet).

**Meaning-Nodes**
- **MN1** wallet linkage = the **payout/withdrawal destination** (outbound) · **MN2** the push-vs-internal-balance fork · **MN3** @username = zero-wallet receipt · **MN4** confirm + validation = the irreversibility guard.

*Meta-Inspection after SV2 — H4 (concept names): "outbound-only," "internal-balance," "push-vs-pull fork" are real structural distinctions forced by the custodial + two-phase-hold model — grounded, not coined. H5 (motivating examples): the sketch's three lines (TON-link / paste / graduate) are examples of HOW; the deep-dive must also reconsider WHEN (the fork) — broader than the sketch.*

### SV2 — Anchor-Informed Understanding
Wallet linkage is narrower and differently-shaped than the sketch implies: it is **outbound-only** (where we SEND, not a two-way connect), and the settled two-phase hold already leans the model toward an **internal balance the Jumper withdraws** — making linkage a **withdrawal-time, user-initiated** concern. That lowers its criticality and shifts the safety model to the well-understood "exchange withdrawal" pattern (provide destination → confirm → send). @username is the uniquely-frictionless launch mechanism; the Launcher refund address may not be a separate thing at all (refund to the funding sender).

---

## Phase 2 — Perspective Checking

- **Technical** — one TON address receives TON + USDT jettons; sends to wallets use non-bounceable `UQ` addresses; @wallet sends to @username. An internal balance is a **row on the existing `Payment` ledger** (backbone already has it) — minimal new model. *New anchor: internal balance reuses the Payment ledger.*
- **Human/User** — a Jumper wants to get paid with minimal fuss; "pay to your Telegram" is the most natural. Forcing a Tonkeeper install + an address paste *at the moment they're owed money* is friction at the worst time. But some Jumpers (crypto-natives) **want** an external self-custody address. *New anchor: two user types — casual (@username/internal) and crypto-native (external self-custody) → support both.*
- **Strategic** — an internal balance is also a retention/float mechanism (balances stay on-platform). But holding earned balances = more custodial liability. *New anchor: internal balance increases custodial liability — cuts against start-small/minimize-custody (a tension to resolve).*
- **Risk/Failure** — the dominant risk is irreversible wrong-send. **@username eliminates the paste-error class entirely** (the biggest loss cause) but adds account-loss + @wallet-dependency. Internal-balance + user-initiated-withdraw + confirm shifts responsibility to the user (good) though the platform still executes the send. *New anchor: username-first is a safety argument, not just UX.*
- **Resource/Feasibility** — feasibility ranking: **paste-validate < @username (if @wallet API exists) < internal-balance ledger < full TON-Connect**. The @username send is the one external unknown (it was quarantined in the launch finding). *New anchor: @wallet @username-send is the single feasibility dependency.*
- **Ethical/Systemic** — holding user balances raises "are we a bank?" questions; @username ties earnings to a Telegram identity (deplatforming risk); reused addresses leak earnings on-chain (privacy). *New anchor: custody-of-balances + address-reuse-privacy are the systemic flags.*
- **Definitional/Internal-Consistency** — does outbound-only conflict with Launcher refunds? No — a refund is outbound (and may auto-go to the funding sender). Does internal-balance conflict with the two-phase hold? **No — the hold IS internal-balance-before-withdrawable; they are the same mechanism.** Consistent.
- **Phase/Calibration-State** (required — the sketch's "graduates when…" is phase-dependent) — at launch (low volume) the leanest SAFE form suffices; heavier forms (TON Connect, stored verified wallets, ownership-proof) graduate on observed pain. *New anchor: each mechanism is phase-staged; launch leanest-safe, graduate on evidence (matches the project pattern).*

*Meta-Inspection after SV3 — H1 (candidate set): the mechanisms aren't all siblings — **internal-balance is a LAYER**, and @username / paste / TON-Connect are the **withdrawal destination WITHIN it**. H2 (frame): in = outbound destination + when + validation; out = funding (C2), KYC (C8), send-mechanics (rail). H3 (question framing): "wallet linkage" the NAME overstates it — internally it's "the withdrawal destination"; you may link nothing. H7 (phase): handled.*

### SV3 — Multi-Perspective Understanding
The concept resolves into **two layers**: **(A) an internal balance** the platform credits when a Jumper is verified-paid (reusing the `Payment` ledger; the two-phase hold IS the pre-withdrawable state) — so a Jumper earns with **no wallet**; **(B) withdrawal**, where the Jumper provides a destination — **@username (zero-address, no paste-error) as the lean default**, **paste-an-external-address** for self-custody users, TON Connect deferred. The Launcher refund mostly dissolves (refund to the funding sender). The dominant safety win: @username removes the paste-error loss class. The live tension: internal-balance is simpler UX but adds custodial liability (holding earned balances) — to be resolved.

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 — push (link before payout) vs pull (internal balance, link at cash-out)?
**Counter:** push is conceptually simpler (no balance ledger; just send each payout to a stored address).
**Why push fails (structural):** the settled model has a **two-phase hold** — funds held N days before the Jumper can take them. **You cannot hold crypto you've already sent on-chain** (irreversible). So a held payout *must* be an internal balance, and push-to-stored-address **contradicts the hold**. The internal-balance/pull model isn't a choice — it's forced by the already-accepted hold.
**Confidence:** HIGH. **Resolution:** **internal balance + user-initiated withdrawal**; the two-phase hold lives as the pre-withdrawable state. **No longer allowed:** storing a wallet and auto-sending each payout to it. **Depends:** linkage is a withdrawal-time concern; criticality drops; a Jumper earns with no wallet. **Model change:** the whole concept moves from "before payout" to "at withdrawal."

### Ambiguity 2 — withdrawal destination: @username vs paste-external vs TON Connect?
**Counter:** external address (paste / TON Connect) is more crypto-correct (self-custody, no @wallet dependency).
**Why @username-first wins for launch (structural):** it eliminates the **paste-error class** (the #1 irreversible-loss cause) AND needs **zero wallet install** (the Jumper has Telegram) → lowest friction + highest safety at launch. It depends on @wallet's programmatic send (the quarantined claim) and adds account-loss risk — so it's *conditional*, with paste-external as the always-available fallback.
**Confidence:** MED-HIGH (hinges on the @wallet API — carried conditional). **Resolution:** withdrawal offers **@username (default, if @wallet API confirmed) + paste-external-address (fallback)**; TON Connect deferred to graduation. **No longer allowed:** requiring an external wallet install as the only path.

### Ambiguity 3 — Launcher refund address: separate linkage, or derivable?
**Counter:** capture an explicit Launcher refund address (symmetry with the Jumper).
**Why derivable wins (structural):** if funding is an on-chain deposit, the platform **sees the sender** → refund to the sender automatically. (Edge: funded from an exchange/non-controlled address → allow an override.)
**Confidence:** MED (depends on funding being on-chain with a visible sender). **Resolution:** **Launcher refund defaults to the funding source**; an explicit refund address is an override, not a required linkage. **No longer allowed:** a separate mandatory Launcher-wallet-linkage flow.

### Ambiguity 4 — ownership-proof required, or is confirm enough?
**Counter:** require proof of address ownership (sign / TON Connect) to prevent wrong-address loss.
**Why confirm-is-enough-at-launch (structural):** with internal-balance + user-initiated-withdrawal, the user chooses their **own** withdrawal address and confirms it — the exact **exchange-withdrawal model**, which doesn't require ownership-proof (it's the user's money + responsibility, with a confirm and sometimes a small test-send). Proof matters for *stored-and-auto-pushed* addresses (Ambiguity 1, excluded); for @username there's no address to prove (control of the Telegram account is already established by being logged in).
**Confidence:** MED-HIGH. **Resolution:** **format/checksum/network validation + a confirm step at withdrawal**; ownership-proof deferred (graduation when wrong-sends recur).

### Ambiguity 5 (load-bearing concept test) — is "wallet linkage" the right name/concept?
The user's label is "wallet linkage," but the analysis shows you may link nothing (paste-at-withdraw) or use the Telegram identity (@username). The accurate concept is **"the withdrawal destination."** Keep "wallet linkage" as the user-facing feature name; internally it is the withdrawal-destination concept. **Confidence:** HIGH. (Noted, not over-coined.)

### Ambiguity 6 — does internal-balance's custodial-liability cost kill it? (resolves the SV3 tension)
**Counter:** holding earned balances = more custody liability + regulatory exposure; start-small said minimize custody.
**Why it survives (structural):** the two-phase hold **already** makes the platform hold earned funds for N days. Internal-balance is the *same* holding without a forced auto-withdraw — it doesn't add a NEW liability class, it extends an already-accepted one, and it's **cap-controllable** (auto-sweep or cap balance size/age). **Confidence:** MED. **Resolution:** internal-balance accepted, with a **balance/time cap** (config knob, matching start-small) as the liability control.

### SV4 — Clarified Understanding
Wallet linkage = **the withdrawal destination of an internal balance**. (A) verified-paid Jumpers accrue an **internal balance** (the two-phase hold = the pre-withdrawable state; reuses the `Payment` ledger); (B) the Jumper **withdraws** on demand to **@username (default, if @wallet API confirmed) or a pasted external address (fallback)**, with **validation + confirm** (ownership-proof + TON Connect deferred). One TON address covers TON + USDT-on-TON. Launcher refunds default to the funding source. Liability capped by a balance/time knob. Excluded: push-to-stored-address auto-payout, mandatory wallet install, separate Launcher linkage, launch-time ownership-proof, per-coin addresses.

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed:** outbound-only · internal-balance + user-initiated withdrawal (forced by the two-phase hold) · withdraw to @username-default + paste-external-fallback · validation + confirm (no launch ownership-proof) · one TON address (TON + USDT) · refund-to-funding-source default · balance/time cap for liability · reuse `Payment` ledger + the phone-verify flow pattern · both clients render the same.

**Eliminated:** TON-Connect-as-requirement (→ deferred upgrade) · push-auto-payout-to-stored-wallet · mandatory wallet install · separate Launcher wallet linkage · ownership-proof at launch · per-coin addresses.

**Open:** the **@wallet @username-send API** availability (the one external dependency — same quarantine as the launch finding) · whether to launch **@username-only** vs @username + external-paste (a further simplification) · the exact balance/time cap numbers.

### SV5 — Constrained Understanding
The solution space is now: **internal-balance + user-initiated withdrawal to @username (default) or pasted external address (fallback), validated + confirmed, one TON address, refund-to-sender, liability-capped.** The only blocking open item is the @wallet @username-send API; everything else is decided.

---

## Phase 5 — Conceptual Stabilization

**Accommodation check:** perspectives converged rather than thrashed — the two-phase-hold-forces-internal-balance unlock (Risk + Definitional perspectives) was the key, and the rest fell out of it; the custodial-liability tension resolved cleanly (internal-balance extends the already-accepted hold). The model settled; no re-extraction.

### SV6 — Stabilized Model

**Wallet linkage is mis-named and mis-scoped by its sketch. Correctly, it is "the withdrawal destination" of an internal balance — an outbound-only, user-initiated, withdrawal-time concern, NOT a two-way wallet connect captured before payout.** The settled **two-phase hold forces the model**: because a payout is held N days before a Jumper can take it, and you cannot hold crypto already sent on-chain, the platform necessarily credits an **internal balance** (reusing the existing `Payment` ledger) and the Jumper **withdraws** on demand. A Jumper therefore earns with **no wallet at all**; linkage happens only at cash-out.

The withdrawal destination, in priority:
1. **Pay to Telegram @username via @wallet — the default** — needs no wallet install and **eliminates the paste-error class** (the #1 irreversible-loss cause); conditional on confirming @wallet's programmatic send (the one open dependency).
2. **Paste an external TON address — the always-available fallback** for self-custody users, with format/checksum/network validation + a mandatory confirm.

**Ownership-proof and TON Connect are deferred** (graduations when wrong-sends recur) — user-initiated-withdraw-with-confirm is the well-understood exchange model and needs neither. **One TON address covers TON and USDT-on-TON** (jettons). **Launcher refunds default to the funding source** (no separate Launcher linkage). Custodial liability from holding balances is controlled by a **balance/time cap** (a config knob, matching start-small).

**How SV6 differs from SV1:** SV1 read "build a flow to link a TON wallet (or paste an address)." SV6 reframes it as **"the withdrawal destination of an internal balance"** — outbound-only, withdrawal-time, with **@username (not wallet-connect) as the lean default**, the **two-phase hold revealed as the thing that forces the internal-balance model**, ownership-proof deferred, and the **Launcher side mostly dissolved**.

**Open (flagged, not resolved):**
- **@wallet @username-send programmatic availability** — the one blocking external dependency (same quarantine as the launch finding's validate-external-claims route).
- **@username-only vs @username + external-paste at launch** — a further simplification (could launch username-only, add paste on demand).
- the **balance/time cap** numbers.

---

## Telemetry

- **SV delta (SV1→SV6):** large — "link a TON wallet / paste an address" → "the withdrawal destination of an internal balance (username-first, withdrawal-time, hold-forced)."
- **Perspective saturation:** the Risk + Definitional perspectives produced the load-bearing unlock (two-phase-hold ⇒ internal-balance ⇒ outbound-withdrawal-only); Technical/Human/Feasibility sharpened (Payment-ledger reuse, two user types, the @wallet dependency); approaching saturation.
- **Ambiguity resolution ratio:** 6 collapsed (1 HIGH — the hold forcing the model; 3 MED-HIGH; 2 MED); 3 flagged OPEN (@wallet API, username-only-vs-+paste, cap numbers).
- **Anchor diversity:** all five types across seven perspectives.
- **Failure modes watched:** Status-quo (n/a) · Premature-stabilization (the hold-forces-internal-balance claim was tested with a real structural counter — push — not assumed) · Anchor-dominance (the hold-forcing is load-bearing, but @username-safety, refund-to-sender, and the liability-cap are independent pillars; removing the hold-forcing doesn't collapse them) · Perspective-blindness (the uncomfortable Strategic perspective surfaced the custodial-liability tension, then it resolved) · Clean-resolution (Ambiguity 6 kept MED, not forced) · Self-reference (n/a).
- **Verdict: PROCEED** to Decomposition (the withdrawal-destination concept's buildable pieces: the internal-balance/ledger reuse, the withdrawal flow, the @username + paste destinations, validation/confirm, refund-to-sender, the caps).
