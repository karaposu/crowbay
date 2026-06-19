# Branch: Wallet Linkage

## Source Input

The user's raw request, preserved verbatim (also in `articulate_simple.md`'s `## User Input`):

```text
Money half

Wallet linkage — capture where a Jumper (and a Launcher, for refunds) receives crypto. Launch: link an in-Telegram TON wallet. Simpler: the Jumper pastes an address at payout time (nothing stored). Graduates: when paste-friction or wrong-address sends recur.

lets dive deep into this one
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-17_02-02__wallet-linkage/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** Item A — "Deep-dive the wallet-linkage concept"
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none

## Question

**Item A (literal-statement):** "Wallet linkage — capture where a Jumper (and a Launcher, for refunds) receives crypto. Launch: link an in-Telegram TON wallet. Simpler: the Jumper pastes an address at payout time (nothing stored). Graduates: when paste-friction or wrong-address sends recur. Let's dive deep into this one."

**What KIND of ask this is (MQ1, verdict-axis — preserved as ambiguities):**
- `deliverable kind`: fully **specify** the concept (a design spec) **vs** **decide** its open sub-questions (which mechanism) **vs** **decompose** it into buildable pieces **vs** **stress-test** it (failure modes/risks) — or the deep-dive endpoint that does several at once.
- `"concept" scope`: a **UX/product flow** (how a user links a wallet) **vs** a **backend data model** (what's stored, where) **vs** a **TON/crypto integration** (TON Connect, address formats) **vs** all three.

**What action-endpoint is plausible (MQ3, intent-axis WHAT — preserved as ambiguities):**
- a wallet-linkage **design spec covering the nuances** (model + flows + the link-vs-paste decision + validation + edge cases) **vs** a **mechanism decision** (TON Connect/@username vs paste vs both) **vs** a **build decomposition** **vs** a **risk-map**;
- `for-whom`: the **Jumper's payout address** **vs** the **Launcher's refund address** **vs** **both** (they may differ in when/whether an address is needed).

## Goal

**Deliverable shape (Deconstruct):** a **deep design specification of wallet linkage** — the **data model** (what address(es) are stored, per-coin/rail, source of truth), the **link/edit/validate flows on both clients** (Telegram bot + web), the **mechanism decision** (TON Connect / pay-to-@username vs paste-at-payout vs both), **rail-awareness** (single-rail per task), and the **edge cases** (wrong/invalid address, lost Telegram account, no-wallet-at-payout-time, Launcher refund address, address reuse/privacy). Bounds: the wallet-linkage concept only — *where crypto goes to/from a user* — within the settled public-real-money / `off|points|real_crypto` / custodial / TON-first frame.

**What motivations a good answer might serve (MultiDepth WHY-axis — preserved as ambiguities):**
- `ship-readiness` — it is the FIRST concept on the money critical path (no payout possible without it); deepening it unblocks the build.
- `money-safety` — crypto sends are **irreversible**; a wrong/invalid address or a lost account silently loses a Jumper's earnings → loss-prevention.
- `conversion / UX` — it is the user-facing on-ramp; clunky wallet-linking loses Jumpers exactly when they're owed money.
- `de-risk-hidden-complexity` — the one-line sketch looks trivial but hides real nuances (account loss, which coin, refund addresses, validation, address reuse).

**Context a good answer needs (MQ2, context-need — preserved as ambiguities):**
- `verdict`: the settled minimal-launch decisions (public real-money / `off|points|real_crypto` multi-rail / single-rail-per-task / custodial / TON-first / two-phase hold) + the project's state (a `User` model with no wallet field; bot + web clients; phone-verify built).
- `kinds`: whether the deliverable is a written spec, a resolved decision-set, or a model + endpoints + two-client UX.
- `stance`: launch-readiness — designing the **launch form** (link a TON wallet), the **simpler form** (paste-at-payout), or **both + the migration**.

**Negative spec — what would explicitly fail (MQ4, boundary-axis):**
- the **funding / settlement / rail mechanics** (concepts C2/C3/C4) — wallet linkage is only *where crypto goes*, not how funds are held or sent;
- the **on-chain send/confirm** internals (the rail adapter's job, C4/C10);
- **KYC / identity** (concept C8) — adjacent but separate;
- **re-deciding** the settlement-backend shape or the launch stance (settled this session).

## Considered Articulations

The downstream pipeline operates over this set, not over one chosen reading.

- **Item A — "Deep-dive the wallet-linkage concept":**
  1. **Design-spec-with-nuances (literal):** fully specify wallet linkage — data model, link/validate/edit flows on bot + web, the mechanism choice (TON Connect/@username vs paste-at-payout), and the edge cases — within the custodial/TON-first/real-crypto frame.
  2. **Mechanism-decision-first:** decide the launch mechanism (stored TON-Connect/@username link vs paste-at-payout vs both-with-migration), justified on friction, money-safety, feasibility; the spec follows.
  3. **Money-safety-first:** treat it as a loss-prevention problem — validation, confirmation, address-handling so an irreversible wrong-address send or a lost Telegram account can't silently lose earnings.
  4. **Build-decomposition:** decompose into build pieces — the User wallet model/migration, link/validate endpoints, bot flow, web flow, payout-time resolution — with interfaces + dependency order.
  5. **Minimal-throwaway:** specify only the leanest form (paste-at-payout, nothing stored) end-to-end, and name exactly when/why it graduates to a stored linked wallet.

## Scope Check

**Question covers goal.** The question (deep-dive wallet linkage — how Jumpers/Launchers tell the platform where to receive crypto, with nuances) maps onto the deliverable bounds (a wallet-linkage design spec within the settled money frame).

**Specific-vs-pattern check:** the input names a specific concept (C1) with a specific sketch (TON-link / paste / graduation). Read as the **concept itself, fully** — not just the three sketched lines. The deep-dive should specify the whole wallet-linkage concept (model + flows + mechanism + edges), treating the sketch as the starting point, not the scope ceiling.

**Two open axes preserved (not resolved here):**
- **deliverable-shape** — spec-with-nuances vs mechanism-decision vs decomposition vs safety-map vs minimal-throwaway;
- **the link-mechanism sub-decision** — TON Connect / pay-to-@username vs paste-at-payout vs both-with-migration.
