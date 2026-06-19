# Decomposition — Wallet Linkage

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_02-02__wallet-linkage/_branch.md` (decomposing the SV6 model from `sensemaking.md`: wallet linkage = **the withdrawal destination of an internal balance** — outbound-only, withdrawal-time, @username-default + paste-fallback, refund-to-sender, hold-forced internal balance, liability-capped).

---

## Step 1–3 — Coupling Map (with top-down + bottom-up validation)

**Atoms (bottom-up, irreducible):** a withdrawable-balance amount · a withdrawal record · a destination send-target (a @username, or a validated TON address) · a confirm action · a send-instruction `(target, amount, rail)` · a funding-sender address (for refunds).

**The two seams that bound the concept (what's NOT inside it):**
- **Credit seam (with settlement, C3):** settlement decides "verified → pay" and **credits** the internal balance (a `Payment` ledger row + a hold timestamp). Wallet linkage **debits** it via withdrawal. The balance ledger is *shared state*; C3 writes credits, this concept writes debits. → the credit side is an **interface in**, not a piece here.
- **Send seam (with the rail, C4/C10):** the rail **executes** the on-chain / @wallet transfer. Wallet linkage **resolves the destination and emits a send-instruction**; the rail sends. → the actual send is an **interface out**, not a piece here. (Respects the `_branch` NOT-list: send-mechanics belong to the rail.)

```
   C3 settlement ──credits balance + hold──► [Payment ledger]
                                                   │ (read withdrawable)
   [P4 two-client UI] ──► [P1 withdrawal op] ──resolve──► [P2 destination resolver]
                                │                              ├ @username adapter → @wallet (EXTERNAL dep)
                                │                              └ external-paste adapter (+ validation)
                                │ send-instruction (target, amount, rail)
                                ▼
                          [rail C4/C10] ──executes──► on-chain / @wallet
   [C2 funding sender] ──► [P3 refund destination] ──reuses P1's send path──┘
   [P5 data model] underlies P1/P3 (withdrawal records; Payment-ledger balance reuse)
```

- **Strong coupling kept inside a piece:** withdrawable-computation ↔ debit (the withdrawal owns both) → P1. Validation ↔ the external-address destination (validate is adapter-specific) → inside P2. Confirm ↔ the withdrawal flow → inside P1/P4.
- **Boundaries cut at low coupling:** the **destination resolver (P2)** is a clean registry behind one interface (`resolve(user, rail) → send-target`), with @username and paste as swappable adapters — the cleanest cut. The **refund (P3)** is the same send path with the destination auto-derived → a thin piece, not a parallel system.
- **Bottom-up check:** the atoms group into exactly these pieces; the shared balance ledger is correctly an interface (C3↔P1), not split across a boundary. Top-down ↔ bottom-up **agree → HIGH confidence**, except the @username adapter (P2) carries an **external unknown** (the @wallet API) flagged at MED.

---

## Step 4 — Question Tree (the buildable pieces)

**P1 — The withdrawal operation.** *How does a Jumper turn an internal balance into a real payout they control?*
- Verify: [ ] computes **withdrawable** = ledger balance − still-held (the two-phase hold) − over-cap (the balance/time cap) · [ ] resolves a destination (→ P2) · [ ] requires a **confirm** before emitting · [ ] emits a send-instruction `(target, amount, rail)` to the rail (C4) · [ ] **debits the ledger only on send success** (no debit-then-fail loss; idempotent) · [ ] is user-initiated (not a push).
- *Launch:* a `POST /wallet/withdraw` that checks withdrawable, calls P2, confirms, hands off to the rail, records the debit. *Leaner alt:* operator-assisted withdrawal (user requests, operator sends + marks). *Graduates:* automatic/instant withdrawal when trust/volume warrant.

**P2 — The destination resolver.** *Where does the money go — and how is that captured safely?*
- Verify: [ ] a registry of destination adapters behind one interface (`resolve(user, rail) → send-target`) · [ ] **@username adapter** (default): target = the user's Telegram account via @wallet — no address, no paste · [ ] **external-paste adapter** (fallback): the user pastes a TON address, validated for **format · checksum · mainnet · non-bounceable `UQ`** · [ ] rejects malformed / testnet / obviously-wrong (e.g. a jetton-wallet or exchange-memo address warning) · [ ] one TON address serves both TON and USDT-on-TON (jettons).
- *Launch:* @username default + paste fallback. *Leaner alt:* **@username-only** at launch (defer paste entirely — the further simplification sensemaking flagged). *Graduates:* TON Connect (prefill + ownership proof) when paste-friction/wrong-sends recur.

**P3 — Refund destination derivation.** *Where does a Launcher's refund go, without a separate wallet-linkage flow?*
- Verify: [ ] default = the **funding source** (the sender address the platform saw at on-chain funding, from the funding record C2) · [ ] an **override** path when the funding source isn't a safe return target (exchange/non-controlled) · [ ] reuses P1's send path (a send-instruction to the rail) — no separate Launcher linkage.
- *Launch:* auto-refund to funding sender + an operator override. *Leaner alt:* operator manually refunds to the sender. *Graduates:* a Launcher-chosen refund address if refunds become common.

**P4 — The two-client withdrawal UI.** *How do the bot and web client present the withdrawal + its confirm, identically?*
- Verify: [ ] both render a **server-driven** flow (show withdrawable balance, choose destination, confirm) — no client-side money logic · [ ] the confirm step shows the exact target + amount before send · [ ] off ⇒ the flow is absent (capability-flagged, like the clarifier).
- *Launch:* a thin withdrawal screen in the bot + web, rendered from the server. *Leaner alt:* bot-only at launch (web follows). *Graduates:* richer history/UX.

**P5 — Data model + migration.** *What is stored, and what isn't?*
- Verify: [ ] the **balance is the existing `Payment` ledger** (reuse; no new balance store) · [ ] a **withdrawal record** (user, amount, rail, destination kind, status, timestamps) · [ ] **@username needs NO new field** (the Telegram id is already on `User`) · [ ] an **optional stored external address** (with provenance/source) only if "remember my address" is offered · [ ] the cap is a **config knob** (`WITHDRAW_MAX_BALANCE` / age), not schema.
- *Launch:* one `withdrawals` table + reuse `Payment`. *Leaner alt:* no stored address at all (paste each time). *Graduates:* a wallets table (history, multiple) if needed.

---

## Step 5 — Interface Map

| Source → Target | What flows | Direction |
|---|---|---|
| C3 settlement → Payment ledger → P1 | credited balance + hold timestamp (the withdrawable substrate) | one-way (in); **shared-state seam — C3 credits, P1 debits the same ledger** |
| P1 withdrawal → P2 resolver | `resolve(user, rail)` request | one-way (call) |
| P2 resolver → P1 | a **send-target** (@username handle, or a validated TON address) | one-way (return) |
| P2 @username adapter → @wallet | the actual username-send capability | one-way; **EXTERNAL dependency (quarantined — validate first)** |
| P1 → rail (C4/C10) | a **send-instruction** `(target, amount, rail)`; the rail executes + reports success | bidirectional (instruction out, success/fail back); **assumption: P1 debits only on confirmed success** |
| C2 funding record → P3 | the funding-sender address | one-way (in) |
| P3 refund → P1/P2 send path | a send-instruction with the derived destination | one-way (reuse) |
| P4 UI → P1 | renders the server flow; calls withdraw/confirm endpoints | one-way (host) |
| P1/P3 → P5 | reads ledger balance; writes withdrawal records | read/write |

**Hidden-coupling (assumptions) check:** (a) the **C3↔P1 balance seam** — the assumption "withdrawable = ledger − held − over-cap, and a debit happens exactly once on send-success" must live in P1's idempotency (flagged in P1 verify); the credit side is C3's, not duplicated here. (b) the **P1→rail send seam** — the assumption "the rail confirms success before P1 debits" prevents debit-then-loss. (c) the **@wallet external dep** — P2's @username adapter assumes a programmatic username-send exists; if it doesn't, P2 degrades to paste-only. All three named.

---

## Step 6 — Dependency Order

- **Tier 0 (foundation):** **P5** (data model + migration — the withdrawal record + the Payment-ledger balance read).
- **Tier 0.5 (external validation, parallel):** confirm the **@wallet @username-send API** (gates P2's default adapter — same quarantine as the launch finding). If absent, P2 launches paste-only.
- **Tier 1 (the core):** **P1** (withdrawal op) ← P5 + the C3-credited ledger. **P2** (destination resolver) ← P1 calls it; @username adapter ← the Tier-0.5 validation.
- **Tier 2 (parallel to each other):** **P4** (two-client UI) ← P1 · **P3** (refund derivation) ← P1 + P2 + the C2 funding record.

No circular dependencies. Critical path: **P5 → P1 → P2 → (send-instruction to rail)** — model → withdraw → resolve destination → hand off. The @wallet validation is off the critical path (paste-only is a valid launch fallback).

---

## Step 7 — Self-Evaluation

**Minimum (3):**
- **Independence — PASS.** Each piece works via its interfaces; the one genuine shared state (the `Payment` balance) is an explicit C3↔P1 seam (credit vs debit), not hidden; the @wallet external dep is named with a degrade path.
- **Completeness — PASS.** Covers the withdrawal-destination concept: withdrawable-read, withdraw, destination (@username + paste), refund, two-client UI, model. The **credit side (C3 settlement) and the actual send (the rail)** are correctly interfaces out, per the `_branch` NOT-list — not gaps.
- **Reassembly — PASS.** C3 credits the balance → the Jumper opens the withdrawal UI (P4 → P1) → P1 computes withdrawable → P2 resolves @username (or paste) → confirm → send-instruction → the rail sends → P1 debits on success. Refund (P3) = the same path, destination auto-derived from funding. The concept reconstructs.

**Determination-mechanism check:** the two runtime determinations — "is this balance withdrawable, and how much?" (hold + cap) and "is @username-send available?" — each have an explicit mechanism (P1's withdrawable-computation; P2's @username adapter gated on the Tier-0.5 validation). Not missing.

**Full (4 more):**
- **Tractability — PASS (notes):** P3/P5 are small; P4 is medium (two clients, but server-driven); **P1 (withdrawal idempotency/debit-on-success) and P2 (the @username adapter + validation) are the heaviest** — both coherent single pieces, P2 carrying the external-dependency risk.
- **Interface clarity — PASS.** All cross-piece flows + the three assumption-seams (balance, send, @wallet) explicit.
- **Balance — PASS (mild lean):** P1 + P2 carry more than P3/P4/P5 — honest, since the withdrawal-with-irreversible-send and the destination-safety are genuinely the crux of "where money goes." Not a re-cut reason.
- **Confidence — PASS.** Top-down SV6 layers ↔ bottom-up atoms agree on the boundaries; the one MED is the @username adapter's external unknown (degrade path defined).

**Verdict: PROCEED to Innovation.** The wallet-linkage concept decomposes into 5 pieces around one clean idea — *resolve a safe destination for a user-initiated withdrawal of an internal balance.* Innovation should focus on (a) the heaviest/riskiest pieces P1 (debit-on-success idempotency; the wrong-send safety net given irreversibility) and P2 (the @username-vs-paste default; the validation that actually prevents loss), and (b) emergent simplifications (e.g. @username-only launch dropping P2's paste adapter + P5's address storage entirely; whether the "withdrawal" even needs to exist at launch if balances auto-sweep to @username after the hold).
