# Decomposition — The TON Rail (Custodial Hot-Wallet)

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_07-11__ton-rail-custodial-wallet/_branch.md` (decomposing the SV6 model from `sensemaking.md`: the rail = a **thin chain-I/O substrate** — sign-and-send[+seqno] · watch-and-confirm[+finality+idempotency] · parse-comment · resolve-@username — over **one custodial hot-wallet** [start-small-bounded · hot-cold-split · operator-signs], exposed as a **thin interface**, shipping on the **manual floor**; USDT a light jetton-graduation; **parse-not-match**; **greenfield**).

---

## Step 1–3 — Coupling Map (with top-down + bottom-up validation)

**Atoms (bottom-up, irreducible):** the custodial hot-wallet (a TON wallet contract + the signing key) · the hot-cold split / float-limit · a sign-and-send op (+ seqno + gas) · a watch-incoming op (+ finality) · a confirm-outbound op (+ tx status) · tx-hash idempotency · a comment parser (native + jetton) · a deposit-event emitter · a @username→address resolver · the multi-rail registry (+ `coin_ticker` binding) · the operator-signs/paste/comment manual floor.

**The three seams that bound the concept (interfaces out):**
- **UP — the money concepts (the rail interface):** the rail emits deposit-events → *funding*; `confirm` → all; `send` → *settlement* (refund) + *withdrawal*; `resolve` → *withdrawal*. The money **logic** (which-task, funded-gate, release-gate) is OUT (parse-not-match).
- **OUT — the external APIs (quarantined):** TON Connect (the funding-request + linked-address — funding's surface) and the Telegram **Wallet** (@username resolution). Both have a **manual fallback**; neither is a prerequisite.
- **DOWN — the TON network:** the actual chain, reached via a TON API/SDK (toncenter / TON API / lite-server).

```
   money concepts ◄──rail interface (receive/confirm/send/resolve)──┐
   (funding/settlement/withdrawal — the LOGIC, OUT)                  │
                                                                     │
   [P6 rail interface + multi-rail registry] ──shapes──► [P2 send]──sign+seqno──► TON network (DOWN)
        │ coin_ticker · single-rail-per-task                [P3 watch/confirm]──finality──► TON network
        ▼                                                    │ incoming feed
   [P1 custodial wallet + key custody] ◄──the wallet to sign/watch──┘
        │ hot-cold-split · float-limit · operator-signs            ▼
        │ (manual floor: operator-signs)               [P4 parse-comment]──deposit event──► funding
                                                       [P5 @username resolver]──address──► withdrawal
                                                        (Telegram Wallet, OUT │ paste floor)
```

- **Strong coupling kept inside a piece:** the wallet + the key + the custody-of-signing + the float-limit (all "who holds the funds + can sign") → P1. sign + seqno + gas (the atomic outbound op) → P2. watch + finality + confirm-outbound + tx-hash-idempotency (all "learn a tx landed, once") → P3.
- **Boundaries cut at low coupling:** the **parser (P4)** is pure transformation (a tx → a deposit event), separable from the watcher (P3) that feeds it via the incoming-tx feed. The **resolver (P5)** is a standalone lookup (@username → address), separable via the external @wallet API (or paste). The **interface/registry (P6)** is the thin shape the money concepts call, separable from the concrete primitives.
- **The manual floor is NOT a separate piece** — it is the **launch configuration** (operator-signs via P1's custody · paste via P5's fallback · comment via P4) vs the graduated configuration (auto-sign · @wallet-resolve · TON-Connect). It cross-cuts P2/P4/P5 as their "Launch" form.
- **Bottom-up check:** the atoms group into these pieces; the shared interface (P6) is correctly a seam (not split). Top-down ↔ bottom-up **agree → HIGH confidence**, except **P5's @username resolver** + **P2/P3's TON API choice** rest on external unknowns (the @wallet API + the TON API) — flagged MED; **the manual floor de-risks both off the critical path.**

---

## Step 4 — Question Tree (the buildable pieces)

**P1 — The custodial wallet + key custody (the security core).** *What holds all the funds + the signing key, and how is the blast-radius bounded?*
- Verify: [ ] one custodial **TON wallet contract** (v4/v5) holds in-flight escrow + un-withdrawn balances · [ ] **one signing key**, with a **hot-cold split** (cap the hot float; sweep excess to cold) + a **float-limit** · [ ] **custody of the signing action**: operator-signs at launch (an operator triggers each send), platform-auto-signs at graduation · [ ] **operator-controls** (per-send limits / approval) to bound operator-diversion · [ ] a **gas reserve** in the hot-wallet.
- *Launch:* one hot-wallet, operator-signs, manual hot-cold sweeps. *Leaner alt:* operator's own TON wallet app holds the float (the platform only tracks the ledger). *Graduates:* **MPC/multisig** when volume/liability bites (alongside contract-escrow).

**P2 — The send primitive.** *How does the platform sign + broadcast an outbound TON transfer, exactly once on-chain?*
- Verify: [ ] builds + signs + broadcasts a TON transfer (amount, to-address, comment) · [ ] **seqno-based** (the wallet contract's nonce) → **on-chain exactly-once / replay-protection** (the complement to settlement's DB-level exactly-once) · [ ] **ONE primitive serves the refund-send (settlement) + the withdrawal-send (wallet-linkage)** — the unified outbound seam · [ ] deducts/accounts **gas** · [ ] writes the `tx_ref` (the tx hash) to the `Payment` row · [ ] jetton-aware (USDT-on-TON) at the graduation.
- *Launch:* **operator-signs** (the manual floor) — the operator broadcasts from a wallet app; the platform records `tx_ref`. *Leaner alt:* the same. *Graduates:* platform-auto-signs (the key in P1); batched sends (a highload wallet).

**P3 — The watch/confirm primitive.** *How does the platform learn, finally and once, that a transaction (inbound or outbound) landed?*
- Verify: [ ] **watches the hot-wallet's incoming txs** (poll/subscribe a TON API) → an incoming-tx feed · [ ] confirms **finality** (a masterchain block, not mempool-seen) for inbound + outbound · [ ] **confirms outbound** sends (`Payment.status` pending→completed→failed) · [ ] **idempotent on tx-hash** (each tx processed once) · [ ] picks the **TON API/SDK** (toncenter / TON API / lite-server).
- *Launch:* poll a TON API for finalized txs. *Leaner alt:* the operator confirms a tx by hand (pastes the hash). *Graduates:* a lite-server subscription; jetton-transfer detection for USDT.

**P4 — The deposit-comment reconciliation (parse).** *How does the rail turn an incoming transaction into a deposit event funding can match — without deciding ownership itself?*
- Verify: [ ] parses the **native-TON text comment** (and the **jetton forward-payload** comment for USDT) · [ ] emits a **deposit event** `{sender, amount, comment, tx-hash, rail}` · [ ] **parse-not-match**: the rail PARSES + emits; *funding* decides which task owns it (no money logic in the rail) · [ ] filters dust/spam.
- *Launch:* parse the native comment → emit. *Leaner alt:* the operator reads the comment + enters the deposit by hand (the comment-matching floor). *Graduates:* jetton forward-payload parsing.

**P5 — The @username resolver.** *How does the rail turn a Telegram @username into a payable TON address?*
- Verify: [ ] resolves a **@username → a TON address** via the **Telegram Wallet (@wallet)** · [ ] **paste-a-TON-address fallback** when @username can't resolve (the un-quarantined floor) · [ ] returns the address to *withdrawal* (the rail resolves; withdrawal owns the destination) · [ ] **validate the @wallet API** (the inherited quarantine).
- *Launch:* **paste-a-TON-address** (the manual floor) + the operator pays it. *Leaner alt:* the same. *Graduates:* @username-via-@wallet auto-resolution (post-validation).

**P6 — The rail interface + multi-rail registry.** *What interface do the money concepts call, and how does USDT-on-TON plug in?*
- Verify: [ ] a **thin interface** — `receive-feed` · `confirm` · `send` · `resolve-address` — that funding/settlement/withdrawal call · [ ] a **multi-rail registry**; **single-rail-per-task** pins one rail per task · [ ] binds the `Payment.coin_ticker` to the rail/coin · [ ] **USDT-on-TON = a jetton on the SAME custodial wallet/address** (a light graduation: jetton-aware P2/P3, not a new wallet) · [ ] keeps the interface **TON-shaped** (no heavy plugin framework at launch — YAGNI).
- *Launch:* one rail (TON), the interface as a thin internal seam. *Leaner alt:* no formal interface — direct TON calls (defer the abstraction). *Graduates:* USDT-on-TON jetton; (far) contract-escrow as a non-custodial rail.

---

## Step 5 — Interface Map

| Source → Target | What flows | Direction |
|---|---|---|
| P1 wallet/key → P2 send | the signing capability (the key / the operator's signing action) | one-way (capability) |
| P1 wallet/key → P3 watch | the wallet address to watch | one-way (read) |
| P6 registry → P2 / P3 | which rail/coin (TON vs USDT-jetton); `coin_ticker` | one-way (config) |
| P3 watch → P4 parse | the incoming-tx feed (a finalized tx) | one-way |
| P4 parse → funding (UP) | a deposit event `{sender, amount, comment, tx-hash, rail}` | one-way (out, the seam) |
| P3 confirm → settlement/withdrawal (UP) | the outbound-send status (pending→completed→failed) | one-way (out) |
| P2 send ← settlement/withdrawal (UP) | a send instruction (amount, to-address, rail) | one-way (in, the seam) |
| P5 resolve → withdrawal (UP) | a TON address for an @username (or paste) | one-way (out) |
| P5 resolve → Telegram Wallet (OUT) | the @username lookup (quarantined; paste-fallback) | one-way (external) |
| P2 send / P3 watch → TON network (DOWN) | the signed tx / the tx queries (via a TON API/SDK) | two-way (chain I/O) |

**Hidden-coupling (assumptions) check:** (a) **the rail owns NO money decisions** — P4 parses but funding matches; P2 signs but settlement/withdrawal decided to release (parse-not-match); the rail must not embed which-task/funded/release logic. (b) **the seqno (P2) + the DB exactly-once (settlement) are complementary** — the DB prevents issuing a duplicate send; the seqno prevents the chain accepting one; both are needed for a true exactly-once send. (c) **the manual floor spans P1+P4+P5** — operator-signs (P1's custody) + comment-match (P4's floor) + paste (P5's floor) — the shippable config that needs NO external API. (d) **one-address-covers-jettons** — P6's USDT graduation reuses P1's one wallet (no new key). (e) **`coin_ticker`/`tx_ref`** — P6 reads `coin_ticker`, P2/P3 write `tx_ref` (the ledger binding).

---

## Step 6 — Dependency Order

- **Tier 0 (substrate):** **P1** (the custodial wallet + key — the funds + the signing capability everything needs) + **P6** (the thin rail interface + registry — the shape everything implements).
- **Tier 0.5 (external validation, parallel):** validate the **Telegram @wallet API** (P5) + the **TON API/SDK** (P2/P3) + (inherited) the **TON-Connect** funding API. **All OFF the critical path** — the manual floor (operator-signs / paste / comment) ships without any of them.
- **Tier 1 (the core primitives):** **P2** (send) ← P1 (the wallet/key) · **P3** (watch/confirm) ← P1 (the wallet to watch) + the TON API.
- **Tier 2 (parallel):** **P4** (parse) ← P3's incoming-tx feed · **P5** (resolve) ← the @wallet API (or paste).

No circular dependencies. Critical path: **P1 + P6 → P2 / P3 → P4** (P5 parallel). The **manual floor** (operator-signs + paste + comment) is the smallest shippable rail — off the external-API critical path.

---

## Step 7 — Self-Evaluation

**Minimum (3):**
- **Independence — PASS.** Each piece works via its interfaces; the shared interface (P6) is an explicit seam; the manual floor is the launch-config of P1/P4/P5, not a hidden coupling.
- **Completeness — PASS.** Covers the custodial wallet/key + the send + the watch/confirm + the parse + the resolve + the interface/registry. The **money-accounting + the reconciliation/release logic + the withdrawal destination** are correctly interfaces OUT (per the `_branch` NOT-list) — not gaps.
- **Reassembly — PASS.** The money concepts call the interface (P6): funding consumes P4's deposit events (from P3's watch); settlement/withdrawal call P2's send (signed via P1, confirmed via P3); withdrawal calls P5's resolve. The whole rail reconstructs as a thin substrate; USDT plugs in via P6 reusing P1's wallet.

**Determination-mechanism check:** the runtime determinations — "which rail? (TON vs USDT-jetton)" → P6 (registry + `coin_ticker`); "is this tx final?" → P3 (finality); "did this send land?" → P3 (confirm-outbound); "is this @username resolvable?" → P5 (resolve + paste-fallback) — each has an explicit piece. Not missing.

**Full (4 more):**
- **Tractability — PASS (notes):** P6 is light; P4/P5 are single-focus; **P1 (the custodial wallet + key custody — the security core), P2 (send + seqno), and P3 (watch + finality + confirm + idempotency) are the heaviest** — coherent pieces; P1/P2/P3 will likely recursively decompose at build time (the chain-I/O + key handling).
- **Interface clarity — PASS.** All cross-piece flows + the three seams (UP to money / OUT to external APIs / DOWN to the chain) + the five hidden-coupling spots are explicit.
- **Balance — PASS (lean):** P1/P2/P3 carry more than P4/P5/P6 — honest, since the custodial key + the on-chain send/watch is genuinely where the rail's difficulty + risk live.
- **Confidence — PASS.** Top-down SV6 sub-systems ↔ bottom-up atoms agree; the MEDs are P5's @wallet API + P2/P3's TON API external unknowns (the manual floor is the defined fallback).

**Verdict: PROCEED to Innovation.** The TON rail decomposes into 6 pieces around one idea — *a thin chain-I/O substrate over one custodial wallet that the money concepts call, shippable fully-manually.* Innovation should focus on (a) the heaviest pieces P1 (the custodial key — bound the blast-radius) + P2/P3 (the send/watch with seqno + finality), and (b) emergent simplifications (e.g. the manual floor as a complete rail with zero external API; the seqno + DB-exactly-once complementarity as a unified send-integrity story; whether the rail interface should stay TON-concrete at launch; whether the operator's own wallet app IS the launch hot-wallet — the leanest custody).
