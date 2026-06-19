# Surfacing — Wallet Linkage

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_02-02__wallet-linkage/_branch.md`

Purpose (from `_branch.md` Goal): surface the design elements of **wallet linkage** — where a Jumper (and a Launcher, for refunds) tells Crowdjump to receive crypto — across mechanism / data-model / validation / flows / timing / edge-cases, within the settled **public-real-money · `off|points|real_crypto` multi-rail · single-rail-per-task · custodial · TON-first · two-phase-hold** frame; serving ship-readiness / money-safety / conversion / de-risk-hidden-complexity.

## Mode + Entry

- **Mode:** `possibility` (candidate design elements generated for the concept's space; grounded in real codebase + crypto-platform artifacts).
- **Entry:** `signal-first`. **Territory:** `abstract-bounded` — the wallet-linkage concept (where crypto goes to/from a user) + its TON-specific substrate + the project anchors it attaches to. Boundary-discovery **skipped**.
- **Relevance key:** `core` = load-bearing for the design spec · `sub` = a sub-piece of a core element · `side` = relevant but adjacent/deferrable · `umbrella` = a cross-cutting pivot/uncertain-grain.

---

## Traversal Trace

| # | Region | Item id | Relevance | Conf | Step note |
|---|---|---|---|---|---|
| 1 | R1 mechanism | `M-TONCONNECT` (TON Connect — standard wallet-connect; user approves in their TON wallet app) | core | HIGH | the "launch" form; gives an address + an ownership proof in one step |
| 2 | R1 mechanism | `M-USERNAME` (pay to Telegram @username via @wallet — no address at all) | core | HIGH | lowest friction (no wallet install) BUT couples receipt to the Telegram account (E-ACCOUNT-LOSS) |
| 3 | R1 mechanism | `M-PASTE` (paste a raw address at payout, nothing stored) | core | HIGH | the sketch's "simpler"; max-throwaway; no ownership proof |
| 4 | R1 mechanism | `M-PASTE-STORED` (paste once, store it) | sub | HIGH | the middle option between paste-each-time and TON Connect |
| 5 | R1 mechanism | `M-INTERNAL-CUSTODIAL` (platform holds an internal balance; address needed only at withdrawal) | umbrella | HIGH | **reframes the concept** — linkage becomes a withdrawal concern, not a payout concern (frontier) |
| 6 | R2 model | `D-ONE-TON-ADDRESS` (a single TON address per user) | core | HIGH | **key simplifier: USDT-on-TON is a jetton sent to the SAME TON address** → "per-coin address" collapses to one |
| 7 | R2 model | `D-WALLET-FIELD-ON-USER` (a `wallet_address` column on User) | core | MED | the minimal model; vs a separate table |
| 8 | R2 model | `D-WALLET-TABLE` (a Wallets table — history, multiple, provenance) | sub | MED | the graduated model; over-built for launch |
| 9 | R2 model | `D-VERIFIED-FLAG` (was ownership proven?) + `D-SOURCE` (tonconnect/paste/username) | sub | HIGH | provenance + trust signal on the stored address |
| 10 | R2 model | `D-NO-STORE` (store nothing; resolve at payout) | sub | HIGH | the paste-at-payout data posture |
| 11 | R3 validation | `V-FORMAT` (TON address format — raw `0:` vs user-friendly `EQ/UQ`) | core | HIGH | reject malformed; normalize on store |
| 12 | R3 validation | `V-CHECKSUM` (user-friendly TON addresses carry a CRC) | core | HIGH | catches typos in pasted addresses (a real loss-preventer) |
| 13 | R3 validation | `V-OWNERSHIP` (prove the user controls the address — sign a message / TON Connect proof / micro-deposit) | core | HIGH | **the money-safety crux** — without it, a wrong-but-valid address = silent irreversible loss |
| 14 | R3 validation | `V-BOUNCEABLE` (send to a wallet as non-bounceable `UQ`; bounceable `EQ` to an uninitialized wallet bounces) | core | MED | a TON-specific correctness trap at send time |
| 15 | R3 validation | `V-NETWORK` (mainnet, not testnet) | sub | HIGH | reject testnet addresses |
| 16 | R3 validation | `V-CONFIRM-UX` (show the address + a confirm step before first payout) | core | HIGH | last human check before irreversible send |
| 17 | R4 flows | `F-BOT-LINK` (Telegram bot link flow — TON Connect / @wallet are Telegram-native) | core | HIGH | the primary client; TON Connect-in-Telegram is natural |
| 18 | R4 flows | `F-WEB-LINK` (web client link — TON Connect via QR / Tonkeeper) | core | MED | the second client; must stay consistent with the bot |
| 19 | R4 flows | `F-EDIT` (change/replace the linked address) | sub | HIGH | editability; re-proves ownership on change |
| 20 | R4 flows | `F-PAYOUT-RESOLVE` (at payout: stored → use; missing → prompt) | core | HIGH | the resolution seam between linkage and settlement (C3) |
| 21 | R5 timing | `T-AT-PAYOUT-LAZY` (link only when first owed money) | core | HIGH | the sketch's lean default; **conversion cliff risk** (Jumper finishes, then can't receive) |
| 22 | R5 timing | `T-AT-JUMP` / `T-AT-SIGNUP` (link earlier — at first task / onboarding) | sub | MED | trades earlier friction for no payout-time surprise |
| 23 | R5 timing | `T-LAUNCHER-REFUND-LAZY` (Launcher refund address only if a refund happens) | core | HIGH | refunds are rare → the Launcher rarely needs an address; asymmetry vs Jumper |
| 24 | R6 edge | `E-WRONG-ADDRESS` (valid-but-wrong → irreversible loss) | core | HIGH | mitigated by V-OWNERSHIP + V-CONFIRM-UX + the two-phase hold |
| 25 | R6 edge | `E-ACCOUNT-LOSS` (lost Telegram account in the @username model) | core | HIGH | the cost of M-USERNAME; handle inheritance / freeze |
| 26 | R6 edge | `E-NO-WALLET` (Jumper has no TON wallet at all) | core | HIGH | onboarding friction; @wallet (in-Telegram) is the escape hatch |
| 27 | R6 edge | `E-EXCHANGE-ADDRESS` (pasted a CEX deposit address needing a memo/comment → lost without it) | side | HIGH | classic irreversible-loss; warn against / detect |
| 28 | R6 edge | `E-ADDRESS-REUSE-PRIVACY` (one address for all payouts = on-chain earnings linkability) | side | MED | privacy leak; a Jumper's total earnings become public |
| 29 | R6 edge | `E-STALE-ADDRESS` (stored address no longer controlled — reinstall / lost seed) | sub | MED | re-confirm on long-idle accounts |
| 30 | R7 identity | `I-ONE-WALLET-PER-USER` (two accounts sharing a wallet = collusion/sybil signal) | side | MED | borders C8 (identity); a fraud signal, not this concept's job to enforce |
| 31 | R8 alt-model | `CI-WITHDRAWAL-FLOW` (if internal-balance: a separate withdraw-to-address flow) | sub | HIGH | the manifestation of M-INTERNAL-CUSTODIAL; couples to settlement |
| 32 | R9 TON | `TON-WALLET-BOT` (@wallet — Telegram's built-in custodial TON wallet; send-to-username) | core | HIGH | the substrate under M-USERNAME; in-Telegram, zero install |
| 33 | R9 TON | `TON-DNS` (.ton human-readable domains as addresses) | side | LOW | nicer UX; not launch-critical |
| 34 | R10 anchor | `A-USER-MODEL` (backbone `User`, no wallet field today) | core | HIGH | where the model lands; a migration |
| 35 | R10 anchor | `A-PHONE-VERIFY` (phone verification — a built "verify a contact method" precedent) | sub | HIGH | reusable pattern for the link/verify flow |
| 36 | R10 anchor | `A-RAIL-REGISTRY` (the rail adapter the address feeds at send time) | core | HIGH | the consumer of the linked address (C4/C10); single-rail-per-task |

---

## State Summary

- **Territory echo:** the wallet-linkage concept — where crypto goes to/from a user — its mechanisms, data model, validation, two-client flows, timing, edge cases, the custodial-internal alternative, and the TON substrate; within the settled money frame.
- **Purpose echo:** a deep wallet-linkage design spec serving ship-readiness / money-safety / conversion / de-risk-hidden-complexity.

**Coverage map (per region — coverage · aggregate relevance):**
- R1 mechanism — confirmed · core (+ 1 umbrella pivot: internal-custodial)
- R2 model — confirmed · core (the one-TON-address simplifier is the catch)
- R3 validation — confirmed · core-dominant (money-safety lives here)
- R4 flows — confirmed · core (two-client)
- R5 timing — confirmed · core (lazy-at-payout default + Launcher asymmetry)
- R6 edge — confirmed · core/side (wrong-address, account-loss, no-wallet are the big three)
- R7 identity — scanned · side (borders C8)
- R8 alt-model — confirmed · umbrella (reframes the concept)
- R9 TON substrate — confirmed · core (@wallet) + side (DNS)
- R10 anchors — confirmed · core (User model, rail registry)

**Confirmed-absent / out-of-scope (relevant-but-bounded-out):** the funding/settlement/rail *mechanics* (C2/C3/C4 — wallet linkage only *provides* the address); KYC/identity enforcement (C8); on-chain send/confirm internals (the rail adapter's job).

**Concept-names list (id · gloss):** see Traversal Trace — 36 items: 5 mechanisms (TON Connect / @username / paste / paste-stored / internal-custodial), 5 model options, 6 validations, 4 flows, 3 timing, 7 edges, 1 identity, 1 alt-model flow, 2 TON substrate, 3 anchors.

**Recency distribution:** all 36 items are possibility-mode design elements / external-platform facts → `{source: none, value: null}`. `{all-regions: {no-mtime-count: 36, total-items: 36}}`.

**Frontier flags (the design pivots for sensemaking):**
- **Internal-custodial-balance vs pay-direct-to-external** (`M-INTERNAL-CUSTODIAL`) — reframes WHEN linkage is needed (withdrawal vs every payout) and couples to the settlement model; the biggest scope fork.
- **@username vs address** (`M-USERNAME` vs the rest) — the no-wallet-friction ↔ account-loss-risk tradeoff; the core mechanism decision.
- **Ownership-proof vs none** (`V-OWNERSHIP`) — the money-safety crux; gates how much the two-phase hold must backstop.
- **One TON address covers TON + USDT-on-TON** (`D-ONE-TON-ADDRESS`) — a key simplifier; confirm the jetton model so "per-coin address" doesn't get over-built.
- **Lazy-at-payout timing** (`T-AT-PAYOUT-LAZY`) — lean, but risks a conversion cliff (Jumper owed money but no wallet); when to prompt is a real UX decision.

**Workspace-populated status:** `{populated: true, populated-at: 2026-06-17_02-0x, extent: 36 design elements across 10 regions, all tagged}`.

---

## Telemetry

- Mode: `possibility` · entry: `signal-first` · sub-phase fired: no (abstract-bounded)
- Cycles: 10 (one per region) · items enumerated: 36 · tagged — core 19, sub 9, side 6, umbrella 2
- Convergence: territory swept at design-element granularity; no item filtered at uncertain-relevance (the side/identity items retained, not dropped); rejections: none at HIGH-confidence
- Workspace-overload trigger: not fired
- Failure modes checked: Missed-relevance · Surfaced-irrelevance · Over-coverage · Territory-mis-binding · Workspace-overload · Artifact-under-specification · Workspace-artifact-desync · Recency-Equates-Idleness · Recency-Bias-Filter — none fired
- `items_with_mtime`: 0 · `items_without_mtime`: 36
- **Self-assessment verdict: PROCEED**

## Frontier (open for downstream)

- The five pivots above — especially **internal-custodial vs pay-direct** (scope fork) and **@username vs address** (mechanism) — are the sensemaking/critique load-bearing decisions.
- **Money-safety chain:** V-OWNERSHIP → V-CONFIRM-UX → two-phase-hold — how much each must do depends on the mechanism chosen.
- **Compression:** the 36 elements collapse into ~a handful of decisions (mechanism · stored-vs-not · ownership-proof-yes-no · timing · model) — decomposition's job.
