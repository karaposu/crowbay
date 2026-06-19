# Sensemaking — The TON Rail (Custodial Hot-Wallet)

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_07-11__ton-rail-custodial-wallet/_branch.md` (with `surfacing.md`'s 37 elements + 6 pivots; the `_branch` declared a **Synthesis Trigger** — inherited commitments are re-tested below). Codebase grounded: **no TON / wallet / jetton / rail / seqno / send code exists in `src/`** (verified greenfield); `Payment` has `coin_ticker`(default "USDT") + `tx_ref`(nullable) anticipating the rail; no TON/wallet config.

---

## SV1 — Baseline Understanding

The TON rail is the platform's TON integration: a custodial hot-wallet, primitives to send and confirm transactions, reading the deposit comment to match a payment, and paying a Jumper by their Telegram @username. Launch is TON-native (operator sends manually as the simpler form); USDT and contract escrow come later. The deep-dive = specify the wallet, the primitives, the reconciliation, and the username-pay.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- **C1** — the rail is **GREENFIELD** (verified: no TON/wallet/rail/send code exists in `src/`) — built entirely from scratch; it is the **deepest unbuilt layer**.
- **C2** — the rail is the **substrate beneath the money ledger**; it owns **chain-bytes** (sign, send, watch, parse, resolve), **not money decisions** (which-task, funded-gate, release-gate — those CALL the rail).
- **C3** — **custodial**: the platform holds **one signing key** behind all escrow + all balances; a key compromise is **total loss** — the rail's defining risk.
- **C4** — **single-rail-per-task + one-TON-address-covers-jettons** (inherited): USDT-on-TON is a **jetton on the same custodial wallet/address**, not a separate rail.
- **C5** — the three money concepts each **quarantined an external dependency** the rail must resolve or re-defer: TON-Connect-funding (funding), the outbound-send seam (settlement), the @username resolution (wallet-linkage).
- **C6** — **start-small** (inherited): the hot-wallet float is bounded by small amounts → the custodial blast-radius is **bounded**.
- **C7** — the `Payment` ledger has `coin_ticker` + `tx_ref` (anticipating the rail), but nothing writes them yet.

**Key Insights**
- **KI1** — **The rail is a THIN substrate.** It is a set of chain-I/O primitives (sign-and-send, watch-and-confirm, parse-comment, resolve-@username) beneath the money ledger; it owns NO money decisions. The money concepts call it; it returns chain-bytes. ("parse-not-match": the rail reads the comment and emits a deposit event; *funding* decides which task owns it.)
- **KI2** — **All three inherited quarantines are the SAME SHAPE: "an unvalidated external TON/Telegram API with a manual fallback."** So the rail resolves each as a **primitive-with-a-fallback**, and **ships entirely on the manual floor** (operator-signs the send · paste-a-TON-address · comment-matching) with **none of the three APIs validated first**. The external APIs (TON Connect, Telegram Wallet, automated signing) are **conversion/automation layers on top of a working manual rail** — not prerequisites.
- **KI3** — **The custodial key is the security concentration, and start-small BOUNDS its blast-radius.** The hot-wallet only ever holds in-flight escrow + un-withdrawn balances, which at start-small is small. The launch posture: one hot-wallet + a **hot-cold split** (cap the hot float, sweep excess to cold) + operator-signs; **MPC/multisig is the volume/liability graduation** (the same trigger as contract-escrow).
- **KI4** — **The send seam is unified and seqno-protected.** One sign-and-send primitive serves both the settlement refund-send and the withdrawal-send (the inherited unification). The TON wallet's **seqno** (its on-chain nonce) gives **on-chain exactly-once** — the complement to settlement's DB-level exactly-once: the DB guard prevents *issuing* a duplicate; the seqno prevents the chain *accepting* one.
- **KI5** — **USDT-on-TON is a LIGHT graduation; contract-escrow is a HEAVY/FAR one.** USDT is a *jetton on the same wallet/address* (jetton-aware send/watch — small delta, reuses everything). Contract-escrow is a *different, non-custodial trust model* (on-chain escrow holds the funds, not the platform) — the path **off** custodial liability when volume bites, out of the launch abstraction.
- **KI6** — **The rail is the deepest unbuilt layer.** All three money concepts were designed *against* it, but it doesn't exist; building it (even the manual floor) is what unblocks the whole money loop end-to-end.

**Structural Points**
- **SP1** — the **rail interface**: `receive-feed` (watch + parse → deposit events) · `confirm` (finality of inbound + outbound) · `send` (sign-and-send) · `resolve-address` (@username → TON address). TON is the first (launch-only) implementation.
- **SP2** — sub-systems: the **custodial wallet/key** (custody) · the **send primitive** (+ seqno + gas) · the **watch/confirm primitive** (+ finality + idempotency) · the **comment-reconciliation parser** · the **username-resolver** · the **multi-rail registry**.
- **SP3** — the **manual floor**: operator-signs (send) · paste-a-TON-address (resolve) · comment-matching (receive) — the un-quarantined path the rail ships on; the three external APIs layer on top.

**Foundational Principles**
- **FP1** — house style: config knobs (the rail registry under `real_crypto`), operator backstop, mock-first.
- **FP2** — security-first: bound the custodial blast-radius (hot-cold-split, float-limit, start-small).
- **FP3** — thin-substrate: the rail owns chain-bytes, not money decisions.
- **FP4** — manual-floor-first: ship on the manual path; the external APIs are optimizations, not prerequisites.

**Meaning-Nodes**
- **MN1** the rail = a thin chain-I/O substrate · **MN2** the quarantines = one shape (unvalidated-API-with-a-manual-fallback) · **MN3** the custodial key = the start-small-bounded security concentration · **MN4** the unified seqno-protected send seam.

*Meta-Inspection after SV2 — H4 (concept names): "thin substrate," "parse-not-match," "manual floor," "primitive-with-a-fallback," "light vs heavy graduation," "seqno = on-chain exactly-once" are grounded structural distinctions (greenfield in code; TON seqno is a real wallet-contract feature). H5 (motivating examples): the sketch's "hot-wallet + send/confirm + comment + @username" is the launch surface; the deep-dive generalizes to the rail-interface + the manual-floor-ships realization.*

### SV2 — Anchor-Informed Understanding
The TON rail is a **thin chain-I/O substrate** beneath the money ledger — sign-and-send, watch-and-confirm, parse-comment, resolve-@username — that owns NO money decisions (parse-not-match). Its center is **one custodial hot-wallet** (the security concentration, blast-radius bounded by start-small + a hot-cold split). The three external dependencies the money concepts quarantined are **one shape** (unvalidated-API-with-a-manual-fallback), so the rail **ships on the manual floor** (operator-signs, paste, comment-matching) and layers the APIs (TON Connect, Telegram Wallet) on top. The send seam is unified + seqno-protected. USDT-on-TON is a light jetton-graduation on the same wallet; contract-escrow is a far, non-custodial one.

---

## Phase 2 — Perspective Checking

- **Technical** — the hot-wallet is a TON wallet smart-contract (v4/v5); sign-and-send via a TON SDK (tonweb/ton/tonutils); watch incoming via a TON API (toncenter / TON API / lite-server); parse the native comment (and the jetton forward-payload for USDT); seqno for ordering/replay-protection; @username via the Telegram **Wallet** API. *New anchor: the rail is a KNOWN build (TON SDKs + a watcher); the only genuine unknowns are the two external APIs (TON-Connect, @wallet) — and the manual floor de-risks both.*
- **Human/User** — the Jumper/Launcher never see the rail; they see "tap to fund with TON" and "paid to your @username." *New anchor: the rail's only user-facing surfaces are the two quarantined APIs (TON-Connect-fund + @username-pay) — both inherited; both have a manual fallback.*
- **Strategic** — build the rail once and the whole money loop unblocks; ship the manual floor first, automate with APIs later. *New anchor: phase-staged — launch: manual floor (operator-signs / paste / comment); graduate: TON-Connect + @wallet automation → USDT jetton → MPC/multisig + contract-escrow.*
- **Risk/Failure** — the custodial **key compromise = total loss** (the defining risk); **operator-diversion** (operator-signs → an operator could steal); **gas-exhaustion** (the hot-wallet runs out of gas → sends stall). *New anchor: bound the blast-radius (hot-cold-split + float-limit + start-small) + operator-controls (per-send limits / approval / eventual multisig); keep a gas reserve.*
- **Resource/Feasibility** — TON SDKs + a wallet-contract + a watcher are a known build; greenfield (nothing to retrofit). *New anchor: buildable from scratch; the **manual floor is the smallest shippable rail** (operator sends from a wallet app; the platform watches incoming + parses comments).*
- **Ethical/Systemic** — custodial = the platform holds user funds = real liability + regulatory exposure; **start-small + the contract-escrow graduation is the de-risking path** (contract-escrow moves the hold off-platform). *New anchor: the contract-escrow graduation is the route OFF custodial liability when volume/liability bites — a trust-model change, not just a feature.*
- **Definitional/Internal-Consistency** — the rail (chain-bytes) vs the money concepts (decisions): the **parse-not-match boundary** keeps them clean; `Payment.coin_ticker`/`tx_ref` are the rail's binding points (the rail *writes* `tx_ref` on a send/deposit, *reads* `coin_ticker` to pick the rail). *(Consistent; the ledger already anticipates the rail.)*
- **Definitional/Frame-exit Completeness** — gating fires (inherited multi-value terms; **"wallet"** used at ≥2 values). **Existence enumeration of "wallet":** (a) the platform's **custodial hot-wallet** (this concept's center); (b) the **Jumper's external/linked wallet** (the withdrawal *destination* — wallet-linkage); (c) the **Telegram @wallet** (the @username-pay mechanism — which may resolve TO (b)). **Role assessment:** the rail owns (a) and the resolution-via-(c); the destination (b) is wallet-linkage's concept. **Verdict:** distinct; the rail provides "resolve @username → an address," but the address it resolves to is the Jumper's (wallet-linkage's destination), not the rail's. *(Frame-exit catch: "wallet" is overloaded; the rail owns only the custodial hot-wallet + the resolver.)*
- **Phase/Calibration-State** (required — the rail is explicitly phase-staged) — launch: manual floor + one hot-wallet + operator-signs; graduate: API automation → USDT jetton → MPC/multisig + contract-escrow. *New anchor: phase-staged, manual-floor-first; the graduations are triggered by stable-value demand (USDT) and liability/volume (multisig/contract-escrow).*

*Meta-Inspection after SV3 — H1 (candidate set): the rail's forms are **staged** (manual floor → API automation → USDT jetton → contract-escrow), not co-equal. H2 (frame): in = the chain-I/O primitives + the custodial wallet + the resolver + the registry; out = the money-accounting + the reconciliation/release logic + the withdrawal *destination*. H3: "the TON rail" is accurately named (a rail = the chain-I/O lane). H7: phase-staged handled.*

### SV3 — Multi-Perspective Understanding
The rail resolves into **(custodial wallet/key + send-primitive + watch/confirm-primitive + comment-parser + username-resolver + multi-rail-registry)**, exposed as a **thin interface** (receive · confirm · send · resolve) that the money concepts call. The load-bearing realizations: (1) the **manual floor ships the rail** with none of the three external APIs validated (they're conversion/automation layers); (2) the **custodial key** is the security concentration, blast-radius bounded by start-small + hot-cold-split; (3) the **send seam is unified + seqno-protected** (on-chain exactly-once); (4) the **parse-not-match boundary** keeps the rail owning chain-bytes, not money decisions. USDT-on-TON is a light jetton-graduation; contract-escrow is a far non-custodial one.

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 (the load-bearing axis) — is the deliverable the concrete TON rail, or a rail INTERFACE?
**Strongest counter-interpretation:** just build the concrete TON rail — a rail interface is premature abstraction (YAGNI) for a single-rail-at-launch product.
**Why a thin interface still wins (structural):** the user *named* two graduations (USDT-on-TON, contract-escrow), and the money concepts already call the rail through implied seams (funding's receive, settlement/withdrawal's send). A thin interface (receive · confirm · send · resolve) costs little and is the natural shape of those calls. BUT the counter has real merit: a *heavy* multi-rail abstraction IS premature. Resolution honors both: a **thin, TON-shaped interface**, not a heavy rail-plugin framework.
**Confidence:** HIGH (with a YAGNI caveat). **Resolution:** **a thin rail interface (receive/confirm/send/resolve), TON the first + launch-only implementation; USDT-on-TON a jetton-variant on the SAME wallet (a light graduation, not a new rail); contract-escrow a far/heavy non-custodial graduation, out of the launch abstraction.** **No longer allowed:** a heavy multi-rail plugin framework at launch; treating USDT as a separate rail.

### Ambiguity 2 — the key-custody model: what is safe enough for public real-money?
**Strongest counter-interpretation:** a single hot-key is too dangerous for real money — require MPC/multisig from day one.
**Why hot-wallet + hot-cold-split + start-small wins (structural):** MPC/multisig adds real build + operational complexity, slowing launch. The decisive structural fact: **start-small BOUNDS the blast-radius** — the hot-wallet only holds in-flight escrow + un-withdrawn balances, which at start-small amounts is a small, bounded sum. A hot-cold split (cap the hot float, sweep excess to cold) caps the at-risk amount further. So a single hot-wallet is *proportionate* to start-small; MPC/multisig graduates when the float (volume/liability) grows.
**Confidence:** HIGH. **Resolution:** **one custodial hot-wallet + a hot-cold split + a float-limit + operator-signs at launch; MPC/multisig at the volume/liability graduation.** **What's fixed:** the launch security posture is proportionality (bound the float), not maximal custody hardening.

### Ambiguity 3 (re-test the three quarantines) — do the inherited external dependencies resolve here, or re-defer?
**Strongest counter-interpretation:** the rail must validate TON-Connect + @wallet before it can ship (they're load-bearing for funding-conversion + username-pay).
**Why the manual floor wins (structural):** all three quarantines reduce to the same shape — "an external TON/Telegram API we haven't validated, with a manual fallback." And each manual fallback is a complete, working path: **operator-signs** (send), **paste-a-TON-address** (resolve), **comment-matching** (receive). So the rail SHIPS on the manual floor with none of the three validated; the APIs are layered automation/conversion. The counter conflates "the optimal path" with "the prerequisite path."
**Confidence:** HIGH. **Resolution:** **each quarantine becomes a primitive-with-a-fallback; the rail ships TON-native on the manual floor; TON Connect + Telegram Wallet + automated-signing are layered optimizations validated post-floor.** **What now depends on this:** the rail is NOT blocked on any external-API validation; the floor is the critical path.

### Ambiguity 4 (load-bearing concept test) — is "the rail" the same as "the money concepts"?
**No.** The rail owns **chain-bytes** (sign, send, watch, parse-comment, resolve-address); the money concepts own **decisions** (which-task-owns-a-deposit; the funded-gate; the release-gate). The **parse-not-match boundary**: the rail reads a deposit's comment and emits an event; *funding* decides ownership; the rail signs a send; *settlement/withdrawal* decided to release it. **Confidence:** HIGH. **Resolution:** the rail is a thin substrate; it carries no money logic.

### Ambiguity 5 — the pay-to-username mechanism: TON Connect vs Telegram Wallet vs a resolution service?
**Strongest counter-interpretation:** use TON Connect for everything (one protocol).
**Structural:** TON Connect connects an *external* wallet (good for the *funding* request + capturing a linked address); but "pay a Jumper by @username" wants an *in-Telegram* resolution — the **Telegram Wallet (@wallet)** is the native fit (the product is a Telegram bot; @wallet pays by username inside Telegram). They serve different ends.
**Confidence:** MED (both APIs are quarantined → validate). **Resolution:** **@username-pay via the Telegram Wallet (validate); TON Connect for the funding-request + linked-address; paste-a-TON-address is the floor for both.** *(Inherited @username commitment holds, as a primitive-with-a-fallback.)*

### Ambiguity 6 (re-test inherited) — does one-address-covers-jettons hold for the USDT graduation?
**Yes.** USDT-on-TON is a **jetton** (TON's token standard) held at the same TON wallet address; the multi-rail registry reuses the one custodial wallet/key/address — the USDT graduation adds jetton-aware send/watch, not a new wallet. **Confidence:** HIGH. **Resolution:** **USDT-on-TON reuses the one custodial TON wallet (inherited); a light graduation.**

### SV4 — Clarified Understanding
The TON rail = a thin interface (receive/confirm/send/resolve) over (custodial-hot-wallet + send-primitive[+seqno] + watch/confirm[+finality+idempotency] + comment-parser + username-resolver + multi-rail-registry), TON the launch-only implementation. **One custodial hot-wallet + hot-cold-split + float-limit + operator-signs** (start-small bounds the blast-radius; MPC/multisig graduates). The **three quarantines are one shape**; the rail **ships on the manual floor** (operator-signs / paste / comment), APIs layered on top. The **send seam is unified + seqno-protected**. @username via Telegram Wallet (+ paste floor). USDT-on-TON a light jetton-graduation on the same wallet; contract-escrow a far non-custodial one. **parse-not-match**: the rail owns chain-bytes, not money decisions.

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed:** a thin TON-shaped rail interface (receive/confirm/send/resolve), TON launch-only impl · one custodial hot-wallet + hot-cold-split + float-limit + operator-signs (start-small bounds blast-radius) · the unified seqno-protected send seam (refund + withdrawal) · watch + finality + tx-hash-idempotency · parse native-comment (+ jetton forward-payload) → emit deposit event · @username via Telegram-Wallet (+ paste floor) · the three quarantines = primitives-with-fallbacks; **the manual floor is the critical path, NOT the external APIs** · one-address-covers-jettons (USDT = a light jetton graduation) · contract-escrow = a far/heavy non-custodial graduation · **parse-not-match** (the rail owns chain-bytes, not money decisions) · greenfield (built from scratch).

**Eliminated:** the rail owning money decisions (which-task / funded / release) · a heavy multi-rail plugin framework at launch · blocking the rail on TON-Connect/@wallet validation · USDT-as-a-separate-rail · maximal key-hardening (MPC/multisig) at launch (disproportionate to start-small).

**Open:** the exact **TON API/SDK choice** (toncenter / TON API / lite-server) · the **@wallet @username API** validation (quarantine) · the **TON-Connect API** validation (quarantine, inherited) · the **MPC/multisig graduation trigger** (the volume/liability threshold) · whether **contract-escrow is a later graduation OR a separate future inquiry** (it's a trust-model change).

### SV5 — Constrained Understanding
The solution space is **a thin TON-shaped rail interface over a single custodial hot-wallet (start-small-bounded, hot-cold-split, operator-signs) + a unified seqno-protected send + watch/confirm + comment-parse + @username-resolve**, shipping on the **manual floor** with the three external APIs as layered optimizations, USDT a light jetton-graduation. Open: the TON API/SDK choice, the @wallet + TON-Connect validations, the MPC/multisig + contract-escrow graduation triggers.

---

## Phase 5 — Conceptual Stabilization

**Accommodation check:** converged — the thin-substrate framing, the one-shape-quarantines realization (the manual floor ships), and the start-small-bounds-the-custodial-risk insight all fell into place; the inherited commitments re-tested cleanly (custodial bounded; single-rail confirmed; one-address confirmed; the three quarantines resolved-as-primitives-with-fallbacks). No thrash.

### SV6 — Stabilized Model

**The TON rail is a THIN chain-I/O substrate beneath the money ledger — a set of primitives (sign-and-send, watch-and-confirm, parse-comment, resolve-@username) that the money concepts (funding, settlement, withdrawal) call, but which owns NO money decisions itself.** It provides chain-bytes; *funding* decides which task a deposit belongs to, *settlement/withdrawal* decide what to release — the rail just reads the comment, emits the event, and signs the send (the **parse-not-match** boundary). At its center is **one custodial hot-wallet** (a TON wallet smart-contract) holding all in-flight escrow + un-withdrawn balances behind one signing key — the platform's single biggest security concentration, whose blast-radius is **bounded by the settled start-small frame** plus a **hot-cold split + float-limit + operator-signs** posture (MPC/multisig is the volume/liability graduation, alongside contract-escrow).

The **send seam is unified and seqno-protected**: one sign-and-send primitive serves both the settlement refund-send and the withdrawal-send, and the TON wallet's seqno (its on-chain nonce) gives **on-chain exactly-once** — the complement to settlement's DB-level exactly-once (the DB guard prevents *issuing* a duplicate send; the seqno prevents the chain *accepting* one).

The deepest realization: **all three external dependencies the money concepts quarantined — TON-Connect-funding, the outbound-send seam, the @username resolution — are the same shape: an unvalidated external TON/Telegram API with a complete manual fallback.** So the rail resolves each as a **primitive-with-a-fallback** and **ships entirely on the manual floor** (the operator signs the send · the Launcher/Jumper pastes a TON address · the platform matches by deposit comment), with **none of the three APIs required to validate first.** TON Connect, the Telegram Wallet, and automated signing are **conversion/automation layers on top of a working manual rail** — optimizations, not prerequisites. This collapses the rail's launch risk: the smallest shippable rail is fully manual and depends on no unvalidated external API.

**USDT-on-TON is a light graduation** — a jetton (TON's token standard) at the *same* custodial wallet/address, adding jetton-aware send/watch (the inherited one-address-covers-jettons commitment), not a new rail. **Contract-escrow is a far, heavy graduation** — a different, *non-custodial* trust model where an on-chain contract holds the funds instead of the platform, the route **off** custodial liability when volume/liability bites. And the rail is **greenfield** (verified: no TON/wallet/rail code exists) — the deepest unbuilt layer, against which all three money concepts were already designed; building even its manual floor unblocks the whole money loop end-to-end.

**How SV6 differs from SV1:** SV1 read the rail as "the TON integration — a hot-wallet, send/confirm, comment-matching, pay-by-username." SV6 reframes it as a **thin chain-bytes substrate** with NO money decisions (parse-not-match); reveals the **three quarantines as one shape** that lets the rail **ship on the manual floor** with no external API validated; **bounds the custodial-key risk** by start-small + hot-cold-split (proportionate, not maximal); **unifies the send seam with seqno** (on-chain exactly-once complementing settlement's DB exactly-once); and **distinguishes the light USDT-jetton graduation from the heavy, off-custodial contract-escrow one**.

**Inherited Commitments re-test (for CONCLUDE):**
- **custodial hot-wallet** (launch finding): RE-TESTED — **confirmed + bounded** — one hot-wallet; blast-radius bounded by start-small + hot-cold-split + float-limit; contract-escrow is the eventual path *off* custodial.
- **single-rail-per-task** (launch finding): RE-TESTED — **confirmed** — the rail registry pins one rail per task; USDT-on-TON is a jetton-variant on the same wallet, not a competing rail.
- **one-TON-address-covers-jettons** (wallet-linkage): RE-TESTED — **confirmed** — the USDT graduation reuses the one custodial TON wallet/address (jetton-aware I/O).
- **the TON-Connect-funding quarantine** (task-funding): RE-TESTED — **resolved as a primitive-with-a-fallback** — the rail provides TON Connect (validate the SDK); comment-matching is the un-quarantined floor.
- **the outbound-send-seam quarantine** (settlement): RE-TESTED — **resolved** — the rail's unified sign-and-send IS the seam (a known TON operation; operator-signs is the floor); seqno gives on-chain exactly-once.
- **the @username-resolution quarantine** (wallet-linkage): RE-TESTED — **resolved as a primitive-with-a-fallback** — the Telegram Wallet (validate); paste-a-TON-address is the floor.

**Open (flagged):** the TON API/SDK choice; the @wallet + TON-Connect API validations (the two genuinely-external pieces that remain — but the manual floor de-risks them off the critical path); the MPC/multisig graduation trigger; whether contract-escrow is a later graduation or a separate inquiry (a trust-model change).

---

## Telemetry

- **SV delta (SV1→SV6):** large — "the TON integration (hot-wallet, send/confirm, comment, @username)" → "a **thin chain-bytes substrate** that ships on the **manual floor** (the three quarantines are one shape), with a **start-small-bounded custodial key** and a **unified seqno-protected send**, USDT a light jetton-graduation."
- **Perspective saturation:** Risk (key-compromise + start-small-bounds-it), Technical (greenfield + KNOWN build + the two API unknowns), and Strategic (manual-floor-ships) produced the load-bearing anchors; Frame-exit caught the overloaded "wallet." Approaching saturation.
- **Ambiguity resolution ratio:** 6 collapsed (5 HIGH, 1 MED); 4 OPEN (TON API/SDK, the @wallet+TON-Connect validations, the MPC/multisig trigger, contract-escrow-graduation-vs-inquiry). Plus 6 inherited commitments re-tested (3 confirmed/bounded, 3 quarantines resolved-as-primitives-with-fallbacks).
- **Anchor diversity:** all five types across nine perspectives.
- **Failure modes watched:** Status-quo (n/a) · Premature-stabilization (the rail-abstraction axis tested against YAGNI and resolved to *thin*, not forced to heavy; the key-model tested against "MPC from day one" and beaten on start-small proportionality) · Anchor-dominance (the thin-substrate framing is load-bearing, but the one-shape-quarantines, the start-small-bounded-key, and the unified-seqno-send are independent pillars) · Perspective-blindness (Frame-exit caught the overloaded "wallet"; Risk grounded the custodial concentration) · Clean-resolution (Ambiguity 1 kept the YAGNI caveat; Ambiguity 5 kept MED) · Self-reference (n/a).
- **Verdict: PROCEED** to Decomposition (the custodial wallet/key, the send primitive, the watch/confirm primitive, the comment-parser, the username-resolver, the multi-rail registry, the manual floor — as buildable pieces).
