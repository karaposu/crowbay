# Innovation — Task Funding + Escrow-Hold

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_02-26__task-funding-escrow-hold/_branch.md` (seed = the 7 decomposition pieces; the user asked for "smaller simpler scopes").

## Seed + Methodology-Mode

**Seed:** the funding pieces (P1 watcher · P2 reconciler+gate · P3 escrow-ledger · P4 flow · P5 operator-queue · P6 points · P7 lifecycle), reframed by sensemaking as a **reconciliation problem** solved by **platform-constructs-the-payment**. Where are the simplest-safe forms, collapses, inversions?
**Inherited mode:** Standard-default. **Alternative named:** Contrarian-rethink — challenge whether the platform must watch the chain / hold escrow / reconcile at all. **What follows:** harder pressure on the watcher + the matching → surfaces the invoice-confirmation reframe + points-first. **Decision:** Standard-default, route the contrarian work through the **Inherited Frame Audit**.

**Central assumptions (audit):** A1 Launcher deposits crypto · A2 a reconciliation problem · A3 a chain-watcher is needed · A4 escrow held on the ledger · A5 funding precedes go-live.

---

## Phase 2 — Generate (7 mechanisms × generic / focused / contrarian)

**1. Lens Shifting (Framer)**
- *generic* — under a **"the platform constructs every payment"** lens, funding isn't "watch and match" but "confirm an *expected* arrival" — matching is a correlation, not a search.
- *focused (P2)* — under an **"expected-deposit"** lens: a TON-Connect request fixes (sender, amount, comment, task), so the reconciler's "which task?" collapses to "did expected-deposit-X finalize?"
- *contrarian* — under a **"points-first, crypto-later"** lens: launch funding entirely on the `points` backend (internal debit; no watcher/reconciler/on-chain escrow) — the crypto machine sits behind the settlement-backend flag. (challenges A1.)

**2. Combination (Generator)**
- *generic* — **expected-deposit record + watcher = an "invoice"** object ({task, amount, rail, comment, deadline}); matching becomes a join on the invoice, not a free search.
- *focused* — **escrow_hold + earned-balance + settlement = ONE ledger, three entry kinds**; settlement is an escrow→balance ledger *transfer*; the whole money system is one ledger.
- *contrarian* — **funding + the budget validation** (backbone already computes budget = num_jumpers × you_earn at creation) → the "expected amount" is already known; funding collects a known amount. *(near-miss reuse — confirms expected-amount is pre-known.)*

**3. Inversion (Framer; depth-checked)**
- *generic* — "the platform watches the chain" → "the Launcher's wallet TELLS it (TON Connect returns the signed tx)" (component) → again → "**the platform requests the payment and verifies that specific tx finalized — a targeted lookup, not a chain-wide watch**" (system; P1 shrinks).
- *focused (P2)* — "a task is funded when a deposit matches" → "**funding is invoice-confirmation, not deposit-matching; an unmatched deposit is a *stray*, not a matching failure**" (system; the operator queue shrinks to strays + under/over).
- *contrarian (A4)* — "the platform holds escrow" → "**no escrow — just-in-time fund at settlement**" → **fails**: a Jumper could do the work and the Launcher not pay (violates "can't promise pay you don't hold") → **escrow-upfront confirmed, stronger.**

**4. Constraint Manipulation (Framer; both directions)**
- *ADD* — "a task can only be funded by the exact TON-Connect invoice the platform issued" → matching trivial; the queue nearly vanishes — but excludes Launchers who can't use TON Connect → the comment-fallback tension.
- *ADD* — "a **funding deadline** — the task expires if not funded in N" → bounds funding_pending + cleans up abandoned tasks.
- *REMOVE* — "remove the watcher" → TON-Connect returns the signed tx; verify finality by a targeted tx-hash lookup (= Inversion-generic).
- *REMOVE* — "remove on-chain funding at launch" → points-only (= Lens-contrarian).

**5. Absence Recognition (Generator; both levels)**
- *patch* — **the deposit-after-expiry race** — a deposit finalizing after the task cancelled/expired is a stray → refund (the decomposition has expiry + refund but not the explicit race rule).
- *patch* — **refund-gas ownership** — over-budget refund / under-budget hold cost gas; who pays for the Launcher's mistake?
- *redesign (from-scratch)* — funding would be **an invoice the platform issues and the Launcher pays** (Stripe-style: create intent → pay → webhook confirms → fulfilled), not "watch a wallet and guess." The invoice = the expected-deposit; the watcher = the webhook; matching = the invoice-id.
- *redesign (already-present)* — the project **already** computes the budget at creation and **already** has the `Payment` `escrow_hold` type → "expected amount" + "escrow representation" exist; funding adds the invoice + the confirmation.

**6. Domain Transfer (Generator; native + different)**
- *native (crypto)* — TON Connect's `sendTransaction` (platform builds the tx) + the deposit-comment standard + jetton forward-payload comments; HD/sub-wallets for per-task addresses (the graduation).
- *native (fintech / Stripe)* — **the payment-intent + webhook + idempotency-key pattern**: an intent with amount + reference; a webhook confirms; idempotency keys prevent double-processing. Imports wholesale → **funding = a crypto payment processor.**
- *different (escrow / earnest-money)* — funds held by a neutral third party, released on conditions, refunded on cancellation, with a dispute path. Validates escrow-hold + refund + err-toward-not-released.

**7. Extrapolation (Generator)**
- *generic* — volume × the comment-fallback's unmatched rate = a growing queue → the per-task-address graduation arrives, or push everyone to TON-Connect-invoice; the invoice-first design keeps the queue small.
- *focused* — TON wallet adoption rising → more Launchers use TON-Connect-invoice → the manual-comment share shrinks; invoice-first ages well.
- *contrarian* — **exchange-originated funding** (common: people buy crypto on an exchange) **strips comments AND the sender = the exchange's wallet** → it can't TON-Connect and breaks refund-to-sender → **the comment-fallback + per-task-address + refund-override are FOR the (large) exchange segment**, not vestigial.

---

## Inherited Frame Audit

| Assumption | Type | Challenged? | By |
|---|---|---|---|
| A1 Launcher deposits crypto | Design | **YES** | points-first (Lens/Constraint contrarian) |
| A2 a reconciliation problem | Belief | **YES** | invoice-confirmation reframe (Inversion-focused) — matching mostly dissolves for invoice-paid |
| A3 a chain-watcher is needed | Design | **YES** | targeted finality-lookup (Inversion-generic / Constraint-REMOVE) |
| A4 escrow held on the ledger | Belief | **YES → survived** | JIT-no-escrow inversion FAILED ("can't promise pay you don't hold") — stronger |
| A5 funding precedes go-live | Belief | **YES → survived** | fund-on-first-jump moves the race; integrity (C1) confirms funding-precedes-go-live |

All five challenged → audit **strengthens** (the invoice reframe is the big simplification; points-first is the launch slice; escrow-upfront + funding-precedes-go-live survived inversion). No override.

---

## Phase 3 — Test (survivors + dispositions)

| # | Candidate | Nov | Survives | Fertile | Action | Mech-indep | Disposition |
|---|---|---|---|---|---|---|---|
| **E1** | **Funding = a crypto payment processor** (the platform issues an **invoice** = expected-deposit {task, amount, rail, comment, deadline}; watcher = webhook; tx-hash = idempotency key) | HIGH | survives — the battle-tested Stripe pattern | HIGH | HIGH (an invoices/expected-deposit table) | domain + combination + absence (3) | **ACTIONABLE** — the headline framing |
| **E2** | **TON-Connect-invoice primary → matching becomes confirmation, not search** | HIGH | survives — the platform knows the exact expected tx; *exchange funding still needs matching* | HIGH | HIGH | inversion + lens | **ACTIONABLE** |
| **E5** | **Points-first funding launch** (defer the crypto watcher/reconciler behind the settlement-backend flag) | MED-HIGH | survives — consistent with the launch finding's "launch on points" | HIGH | HIGH (the trivial points path) | lens + constraint | **ACTIONABLE** (converges with the launch finding) |
| **E4** | **Unmatched = a stray deposit (refund), not a matching failure** (shrinks the operator queue) | MED-HIGH | survives | HIGH | HIGH | inversion | **ACTIONABLE** — fold into P2/P5 |
| **E6** | **One unified money ledger** (escrow-in + earned-balance + the settlement transfer = three entry kinds) | MED | survives | HIGH | HIGH | combination | **ACTIONABLE** — the data model |
| **E7** | **Exchange-originated funding is the hard segment** (can't TON-Connect; comment-stripped; sender=exchange) — the comment-fallback + per-task-address + refund-override exist FOR it | MED-HIGH | survives | HIGH | HIGH | extrapolation | **ACTIONABLE** — isolates where the fallback is load-bearing |
| **E8** | **Funding deadline + deposit-after-expiry = stray-refund rule** | MED | survives | MED | HIGH | absence + constraint | **ACTIONABLE** — fold into P7/P2 |
| **E3** | **Watcher shrinks to a per-invoice finality poll** (no chain-wide monitor) | MED | PARTIAL — true for TON-Connect-paid; comment/exchange funding still needs a chain-watch on the platform wallet | MED | needs both modes | inversion | **REFINE** — the watcher is two-mode (targeted poll for invoice-paid; chain-watch for the fallback) |
| **E9** | **Per-task deposit addresses** (the address identifies the task — no comment) | MED | survives — the no-comment alternative | MED | defer | domain (HD wallets) | **DEFERRED** — revival when the exchange/comment-stripped queue grows |

**RE-TEST trigger:** E1 (invoice) + E2 (confirmation-not-search) recast the decomposition's "P2 reconciler is a *matching search*." Re-tested: for invoice-paid funding, **matching is invoice-confirmation, not a search** — P2 shrinks; the genuine search only remains for the **exchange/manual segment** (E7). And E5 (points-first) recasts "P1/P2 are the heaviest pieces": **at a points launch they don't exist.** ✓ The reconciler's difficulty is real only for the crypto+exchange path.

---

## Assembly Check — the emergent architecture

Combining the ACTIONABLE survivors:

> **Task funding is a crypto payment processor.** The platform issues an **invoice** (an expected-deposit: `{task, amount, rail, comment, deadline}`). The Launcher pays it — **primarily via a TON-Connect payment request** (the platform builds the exact tx → it can't be mis-commented, and matching becomes *confirmation of a known invoice*, not a search, E2), with **comment/deep-link as the manual fallback for the exchange-originated segment** (the Launchers who can't TON-Connect — where comment-stripping + the refund-override are load-bearing, E7). The **watcher confirms finality** — a targeted per-invoice poll for TON-Connect-paid, a chain-watch on the platform wallet for the fallback (E3) — idempotent on tx-hash. A deposit either **confirms an invoice → `escrow_hold` on the one unified ledger → funded** (E6), or is a **stray → refund** (E4, incl. deposits after the funding deadline, E8). The funded-gate stays strict (finalized + sufficient + matched + once; err-not-funded). And the whole crypto machine sits behind the settlement-backend flag — **a `points`-first launch defers it entirely** (E5).

**Emergent value:** reframing funding as a **payment processor with an invoice object** dissolves the scary "crypto reconciliation" into a known, battle-tested pattern — the **invoice unifies** matching, the gate, idempotency, expiry, and stray/refund into one object; **TON-Connect turns matching into confirmation** for the majority; the **residual hard part (exchange-originated funding) is cleanly isolated** (E7) rather than smeared across the design; and **points-first** (E5) ships the whole funding lifecycle with zero crypto. This serves de-risk-reconciliation, money-integrity (strict gate + idempotency), conversion (TON-Connect one-tap), and ship-readiness (points-first). One external dependency (same shape as before): validate the **TON-Connect `sendTransaction` payment-request + proof** API; the comment-fallback is the un-quarantined backstop.

---

## Telemetry

- Generators: **4/4** (Combination, Absence, Domain-Transfer, Extrapolation) · Framers: **3/3** (Lens, Constraint, Inversion)
- **Convergence: YES** — Domain (Stripe) + Combination (invoice) + Absence (redesign) converge on **funding-as-a-payment-processor / the invoice object** (E1); Inversion + Lens independently reach invoice-confirmation (E2). High confidence.
- Survivors tested: **9/9** (6 ACTIONABLE, 1 REFINE, 1 DEFERRED, [E2 counted ACTIONABLE]) · RE-TEST fired (P2 shrinks to confirmation; P1/P2 absent at a points launch).
- Inherited Frame Audit: fired-and-satisfied (all 5 challenged; A4 + A5 survived inversion — stronger; no override).
- Failure modes observed: **none** — not premature-eval; not single-mechanism (7); not early-frame-lock (kept going past the invoice to the exchange-segment + points-first); not innovation-without-grounding (Stripe + TON Connect + the repo's budget/`escrow_hold`); not exhaustion; not survival-bias (the JIT-no-escrow inversion was surfaced and failed honestly; the exchange-hard-segment was surfaced, not buried).
- **Overall: PROCEED** — the **"funding-as-a-payment-processor (invoice object), TON-Connect-confirmation primary, exchange-segment isolated, points-first"** architecture is the headline for Critique, with the TON-Connect-funding-API as its single load-bearing dependency.
