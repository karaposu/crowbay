# Articulate-Simple — Wallet Linkage

## User Input

```text
Money half

Wallet linkage — capture where a Jumper (and a Launcher, for refunds) receives crypto. Launch: link an in-Telegram TON wallet. Simpler: the Jumper pastes an address at payout time (nothing stored). Graduates: when paste-friction or wrong-address sends recur.

lets dive deep into this one
```

(Saved to `devdocs/inquiries/2026-06-17_02-02__wallet-linkage/articulate_simple.md`.)

---

## Substrate (warm context)

This is **concept C1 (wallet linkage)** from the just-concluded minimal-launch finding (`devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/finding.md`) for **Crowdjump** — a Telegram-based marketplace where Launchers pay Jumpers in crypto for digital tasks. Decisions already settled this session that frame this deep-dive:
- **Launch stance:** public, real money, real strangers — *amounts start small* (no caps on audience, low per-task value, cold-store the bulk).
- **Settlement backend:** `off | points | real_crypto` (mode selector mirroring the clarifier's `off|mock|real`); inside `real_crypto`, a **multi-rail registry** (TON first, USDT-on-TON as a second adapter, coexisting); **single-rail per task to start** (a task carries one `rail`).
- **Custody:** custodial hot-wallet, operator-released (not contract escrow). **Two-phase hold** (claw-back window) on payouts.
- **Project state:** a `User` model exists (backbone) with no wallet field; two clients (the Telegram bot, the web client `fe/`); phone-verification built.

Wallet linkage = the concept that captures **where crypto goes to/from a user** — the Jumper's payout address and the Launcher's refund address. It is the first concept on the money critical path (you cannot pay anyone without it).

---

## Step 1 — Itemize

**count = 1.**

- **Item A** — *"Deep-dive the wallet-linkage concept — fully work out how Jumpers (and Launchers, for refunds) tell the platform where to receive crypto, including its nuances."*

Keep-together. "Money half" is a context header; the "Launch / Simpler / Graduates" lines are the concept's *current sketch* (its lean form + alternative + graduation trigger), i.e. the starting material to deepen — not separate work items. "Lets dive deep into this one" names a single deepening operation on a single concept. Count = 1.

---

## Step 2 — Articulate Item A

### Item A — "Deep-dive the wallet-linkage concept"

**MQ1 (verdict-axis) — "What is the user asking for?"**
identified-ambiguities-list:
- `deliverable kind`: fully **specify** the concept (a design spec) **vs** **decide** its open sub-questions (which mechanism) **vs** **decompose** it into buildable pieces **vs** **stress-test** it (surface the failure modes/risks) — or the deep-dive endpoint that does several at once.
- `"concept" scope`: a **UX/product flow** (how a user links a wallet) **vs** a **backend data model** (what's stored, where) **vs** a **TON/crypto integration** (TON Connect, address formats) **vs** all three.

**MQ2 (context-need axis) — "What context does the answer need?"**
identified-ambiguities-list:
- `verdict`: the settled minimal-launch decisions (public real-money / `off|points|real_crypto` multi-rail / single-rail-per-task / custodial / TON-first / two-phase hold) + the project's current state (a `User` model with no wallet field; bot + web clients; phone-verify built).
- `kinds`: what counts as the "wallet linkage" deliverable — a written spec, a resolved decision-set, or a model + endpoints + two-client UX.
- `stance`: launch-readiness posture — is this designing the **launch form** (link a TON wallet), the **simpler form** (paste-at-payout, nothing stored), or **both + the migration between them**?

**MQ3 (intent-axis, WHAT) — "What is the user trying to accomplish?"**
identified-ambiguities-list:
- `action-endpoint`: a wallet-linkage **design spec covering the nuances** (model + flows + the link-vs-paste decision + validation + edge cases) **vs** a **mechanism decision** (TON Connect/@username vs paste vs both) **vs** a **build decomposition** **vs** a **risk-map**.
- `for-whom`: the **Jumper's payout address** **vs** the **Launcher's refund address** **vs** **both** (they may differ in when/whether an address is needed).

**MQ4 (boundary-axis) — "What is the user explicitly excluding?"**
identified-ambiguities-list (NOT-list):
- NOT the **funding / settlement / rail mechanics** (concepts C2/C3/C4) — wallet linkage is only *where crypto goes to/from a user*, not how the deposit is held or the payout is sent.
- NOT the **on-chain send/confirm** internals (those belong to the rail adapter, C4/C10).
- NOT **KYC / identity** (concept C8) — adjacent but a separate concept.
- NOT **re-deciding** the settlement-backend shape or the launch stance (settled this session).

**MQA — alignment:**
**reconcile + surface.**
- *Reconcile (joint axis = the deep-dive's deliverable-shape):* MQ1's "specify / decide / decompose / stress-test" and MQ3's "design-spec / decision / decomposition / risk-map" span ONE axis — what shape the deep-dive output takes. The `/traverse` "dive deep + figure out nuances" pattern folds them: the endpoint is a **specified-and-decided wallet-linkage design that covers its nuances and risks** (spec that also resolves the open decisions and surfaces edge cases).
- *Surface (irreducible residual):* whether to **commit the mechanism now** (TON Connect/@username vs paste-at-payout) or **present both with a migration** — a real sub-decision, analogous to how the launch-stance was held open. Named, not forced.

**Deconstruct:**
tuple = **(deliverable: a deep design specification of wallet linkage — the data model [what address(es) are stored, per-coin/rail, source of truth], the link/edit/validate flows on both clients, the mechanism decision [TON Connect / pay-to-@username vs paste-at-payout vs both], rail-awareness [single-rail per task], and the edge cases [wrong/invalid address, lost Telegram account, no-wallet-at-payout-time, Launcher refund address, address reuse/privacy]; kinds: a design doc / decision-set covering nuances + risks; bounds: the wallet-linkage concept only — where crypto goes to/from a user — within the settled public-real-money / `off|points|real_crypto` / custodial / TON-first frame).**
Late-split check: one concept, one deep-dive; the facets (model, flow, edges) are parts of the spec, not separate items. count stays 1.

**MultiDepth:**
- *literal-statement:* "Wallet linkage — capture where a Jumper (and a Launcher, for refunds) receives crypto. Launch: link an in-Telegram TON wallet. Simpler: the Jumper pastes an address at payout time (nothing stored). Graduates: when paste-friction or wrong-address sends recur. Let's dive deep into this one."
- *purpose-motivation-ambiguities (WHY-axis):* identified-ambiguities-list:
  - `ship-readiness` — it is the FIRST concept on the money critical path (no payout is possible without it); deepening it unblocks the build.
  - `money-safety` — crypto sends are **irreversible**; a wrong/invalid address or a lost account silently loses a Jumper's earnings → getting linkage right is loss-prevention.
  - `conversion / UX` — it is the user-facing on-ramp; clunky wallet-linking loses Jumpers at the worst moment (when they're owed money).
  - `de-risk-hidden-complexity` — the one-line sketch looks trivial but hides real nuances (account loss, which coin's address, refund addresses, validation, address reuse) → surface them before building.

**Considered articulations (Rephrase):**
bounded by deliverable-shape (wallet-linkage design), the aggregated ambiguities, the NOT-list (no settlement/rail/KYC/stance re-litigation), and warm Crowdjump substrate:

1. **Design-spec-with-nuances (the literal `/traverse` reading):** fully specify wallet linkage — data model (stored address(es), per-rail, source of truth), the link/validate/edit flows on bot + web, the mechanism choice (TON Connect / @username vs paste-at-payout), and the edge cases (wrong address, account loss, no-wallet-at-payout, Launcher refund address), within the settled custodial/TON-first/real-crypto frame.
2. **Mechanism-decision-first:** decide the launch mechanism — stored TON-Connect/@username link vs paste-at-payout vs both-with-migration — justified on friction, money-safety, and feasibility; the spec follows from the decision.
3. **Money-safety-first:** treat wallet linkage as a loss-prevention problem — design validation, confirmation, and address-handling so an irreversible wrong-address send or a lost Telegram account can't silently lose a Jumper's earnings.
4. **Build-decomposition:** decompose wallet linkage into build pieces — the User wallet model/migration, the link/validate endpoints, the bot flow, the web flow, the payout-time resolution — with interfaces and dependency order.
5. **Minimal-throwaway:** specify only the leanest launchable form (paste-an-address-at-payout, nothing stored) end-to-end, and name exactly when/why it graduates to a stored linked wallet.

---

## Step 3 — Statement-level bundle + self-check

**count:** 1 · **per-item identifiers:** Item A — "Deep-dive the wallet-linkage concept"

**LAYER 1 self-check (single LIGHT pass):**
- Mode 1 (premature split): not fired — count 1.
- Mode 2 (late multi-item): not fired — the facets are parts of one concept's spec.
- Mode 3 (MQ extension): not fired — four canonical axes.
- Mode 4 (missing operation): not fired — all fields present.
- Mode 5 / 6 (MQ2 verdict/kinds/stance): not fired — all three present.
- Mode 7 (2-shape violation): not fired — every answer is an identified-ambiguities-list; the framing does NOT pick TON-Connect-vs-paste or spec-vs-decision.
- Mode 8 (AMBIGUITY-NATURE conflation): not fired — MQ3 holds WHAT-endpoints (spec/decision/decompose/risk-map), MultiDepth holds WHY-motives (ship/safety/conversion/de-risk).
- Mode 9 (variant drift): not fired — all five variants keep the wallet-linkage-design shape, span the ambiguities, respect the NOT-list, stay in substrate.

**Fires: 0.** Friction: low — warm context makes the concept concrete; the live openness is the deliverable-shape (spec-with-nuances is the most likely reading, but decision/decomposition/safety/throwaway variants are preserved) and the mechanism sub-decision (TON-Connect vs paste vs both).

---

## Self-Assessment Verdict

**HIGH-PROCEED**

(Itemize count = 1; zero LAYER 1 fires; two open axes preserved — the deep-dive's deliverable-shape and the link-mechanism sub-decision — carried forward, not collapsed.)
