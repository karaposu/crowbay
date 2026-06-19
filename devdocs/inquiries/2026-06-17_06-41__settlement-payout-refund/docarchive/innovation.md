# Innovation — Settlement (Payout + Fee, or Refund)

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_06-41__settlement-payout-refund/_branch.md` (seed = the 6 decomposition pieces; the sketch asked for the leanest-safe form + named "money-safety concentrates here").

## Seed + Methodology-Mode

**Seed:** the settlement pieces (P1 release-engine+gate · P2 ledger-ops · P3 refund-send · P4 authz+UX · P5 points · P6 task-lifecycle), reframed by sensemaking as **the per-slot ledger RELEASE of held escrow — NOT the on-chain send** (payout→balance-credit; refund→send; exactly-once structural; commission-at-payout). Where are the emergent collapses, inversions, simplifications?
**Inherited mode:** Standard-default. **Alternative named:** Contrarian-rethink — challenge whether settlement is even a distinct concept from the ledger, or whether "release" must touch the chain at all. **What follows:** harder pressure on the exactly-once gate + the boundary → surfaces the "settlement-as-a-pure-ledger-state-machine" reframe + points-first. **Decision:** Standard-default, route the contrarian work through the **Inherited Frame Audit**.

**Central assumptions (audit):** A1 settlement releases crypto on a verdict · A2 settlement = the ledger release, not the send · A3 exactly-once enforced structurally · A4 commission-at-payout · A5 the per-slot `Jump` is the unit.

---

## Phase 2 — Generate (7 mechanisms × generic / focused / contrarian)

**1. Lens Shifting (Framer)**
- *generic* — under a **"settlement is a state machine, not a payment"** lens, releasing a slot is an atomic ledger transition (held→released), not a money-send; the "payment" framing imports a send-risk that isn't actually there.
- *focused (P1)* — under an **"err-toward-not-released"** lens: settlement is the release-side mirror of the funding gate — the same integrity discipline (resolved + matched + exactly-once → released, else hold) transfers wholesale.
- *contrarian* — under a **"points-first / mock-money"** lens: the whole release lifecycle (verdict→release→ledger→status) ships on `points` with zero send; only the refund-send needs real money. (challenges A1.)

**2. Combination (Generator)**
- *generic* — **a resolved `Jump` + the `escrow_hold` + a ledger transfer = a "release rule"** triggered by the Jump's resolution; settlement is the *join* of the verdict stream and the escrow ledger.
- *focused* — **escrow_hold + PAYOUT + COMMISSION + the two-phase-hold balance = ONE money ledger**; settlement is the **inverse of funding's escrow_hold write** (funding writes escrow_hold; settlement folds it into PAYOUT/COMMISSION or a refund). The whole money system: funding-in → settlement-across → withdrawal-out, on one ledger.
- *contrarian* — **funding's gate and settlement's gate are the SAME integrity primitive** (finalized/matched/exactly-once/err-toward-not-X) applied at two ends → one reusable "ledger-release gate." *(near-miss reuse — confirms the gate is a shared primitive.)*

**3. Inversion (Framer; depth-checked)**
- *generic* — "settlement pays the Jumper" → "settlement CREDITS the Jumper's balance; the Jumper later WITHDRAWS" (component) → again → "**settlement never touches the chain for payouts; it is a pure ledger operation; the only on-chain act it owns is the refund-send**" (system; the risk surface collapses to the refund branch).
- *focused (P1)* — "settlement releases on a verdict" → "**settlement is idempotent-BY-CONSTRUCTION: the release is the terminal transition of the slot's state; a replay is a no-op, not a guarded action**" (system; no-double-release is structural, not vigilant).
- *contrarian (A2)* — "settlement includes the send" → "settlement is ledger-only; ALL sends are one outbound concern" → depth-check: could the **refund** also be a balance-credit (give the Launcher a balance) so settlement is *uniformly* pure-ledger? → **partially fails** (Launchers don't accumulate earnings; a balance is friction for a one-off refund) → **but it surfaces E7': the refund-send and the withdrawal-send are ONE outbound seam** (a real unification, without forcing a Launcher balance).

**4. Constraint Manipulation (Framer; both directions)**
- *ADD* — "a slot is settled only ONCE and only from a resolved-Jump state" → the state machine **IS** the idempotency; no separate double-release check needed.
- *ADD* — "settlement must be atomic with the verdict" (settle in the same txn that resolves the Jump) → no window for a double-fire race — but couples settlement to the verdict component (tension; fine for auto-release, not for operator-gated).
- *REMOVE* — "remove the on-chain send from settlement" → settlement = pure ledger (payout→balance; the send is withdrawal/refund-send) (= Inversion-generic).
- *REMOVE* — "remove the operator from the loop" → auto-release-on-verdict (the graduation); the gate is unchanged, only the trigger flips.

**5. Absence Recognition (Generator; both levels)**
- *patch* — **the dispute / re-verdict-after-settled rule** — a verdict that flips after a slot settled; settled is terminal → a reversal is a **compensating ledger entry**, not an un-pay (the decomposition has the edge but not the explicit rule).
- *patch* — **the partial-settle rollup + expiry remainder** — when is a Task `settled` (all slots resolved) vs `settling`; unfilled slots at expiry → refund the remainder.
- *redesign (from-scratch)* — settlement would be the **consumer side of an event-sourced escrow ledger**: funding produces `escrow_hold` events, settlement folds each into a terminal `released`/`refunded` state, the balance is a fold over the events; "no-double-release" is just "each event applied once."
- *redesign (already-present)* — the project **already** has `PAYOUT`/`COMMISSION`/`WITHDRAWAL` types + `Payment.status`(pending/completed/failed) + the `Jump` verdict states → "the release primitives exist"; settlement adds the **orchestration** (verdict→which-rows + the exactly-once guard), not new storage.

**6. Domain Transfer (Generator; native + different)**
- *native (ledger/accounting)* — **double-entry + idempotency keys**: each release is a balanced set (debit escrow, credit Jumper, credit commission) keyed on the Jump id; a replay is a no-op; the entries-sum-to-zero invariant catches a malformed release.
- *native (fintech / Stripe)* — **the balance-transaction vs payout distinction**: Stripe separates an internal *balance transaction* from an external *payout* (money leaving to a bank). Maps exactly — **settlement = the balance transaction (internal credit); withdrawal = the payout (money leaving)**. Imports the internal-move-vs-external-send split wholesale → confirms ledger-only.
- *different (escrow / courts — interpleader)* — a neutral stakeholder releases held funds to the prevailing party on a ruling, or returns them on dismissal; a discrete, logged, irreversible-once-done act with a dispute path. Validates verdict-triggered release + the compensating-entry dispute model.

**7. Extrapolation (Generator)**
- *generic* — volume × manual operator releases = an operator bottleneck → the auto-release-on-verdict graduation arrives; because operator and auto **share the same gate**, graduation is a trigger-flip, not a rebuild.
- *focused* — as trust/volume rises, auto-release becomes the norm and the operator becomes the **exception handler** (disputes, anomalies) — the same operator-as-backstop shape as funding's queue.
- *contrarian* — at scale, the **custodial signing key** (for sends) is the concentrated risk → because settlement's payout is a *ledger credit not a send*, the **high-frequency path never touches the key**; only the lower-frequency refund-send + withdrawals do → **the ledger-only payout design intrinsically minimizes key exposure** (a security win that compounds with scale).

---

## Inherited Frame Audit

| Assumption | Type | Challenged? | By |
|---|---|---|---|
| A1 settlement releases crypto on a verdict | Design | **YES** | points-first (Lens/Constraint contrarian) |
| A2 settlement = ledger release, not the send | Belief | **YES → survived/enriched** | the includes-send inversion FAILED on the two-phase-hold (needs an internal balance) → ledger-only stronger; surfaced E7' (unified outbound) |
| A3 exactly-once enforced structurally | Belief | **YES → strengthened** | idempotent-by-construction (the terminal transition IS the guard, not a vigilant check) — Inversion-focused |
| A4 commission-at-payout | Design | **YES → survived** | "commission-at-funding" FAILED (held=budget settled; double-handling); the distinct `COMMISSION` row beats an implicit subtraction (auditable; the type exists) |
| A5 the per-slot `Jump` is the unit | Design | **YES → survived** | "per-task settlement" FAILED on the `Jump` model (per-slot verdicts; partial-settle is normal) |

All five challenged → audit **strengthens** (the pure-ledger-state-machine reframe is the big simplification; points-first is the launch slice; ledger-only + commission-at-payout + per-slot survived inversion). No override.

---

## Phase 3 — Test (survivors + dispositions)

| # | Candidate | Nov | Survives | Fertile | Action | Mech-indep | Disposition |
|---|---|---|---|---|---|---|---|
| **E1** | **Settlement is a pure ledger state-machine, not a payment** (payout = a balance credit; the ONLY on-chain act it owns is the refund-send) | HIGH | survives — Stripe balance-tx-vs-payout + `PAYOUT`≠`WITHDRAWAL` + the two-phase-hold | HIGH | HIGH | lens + inversion + domain + combination (4) | **ACTIONABLE** — the headline framing |
| **E2** | **Exactly-once is idempotent-BY-CONSTRUCTION** (the terminal state transition IS the guard; a replay is a no-op, not a vigilant check) | HIGH | survives — the state machine is the integrity primitive | HIGH | HIGH | inversion + constraint | **ACTIONABLE** — the money-safety core's design |
| **E3** | **Ledger-only payout intrinsically minimizes custodial key exposure** (the high-frequency path never touches the signing key) | MED-HIGH | survives — security-by-design; compounds with scale | HIGH | HIGH | extrapolation | **ACTIONABLE** — the security rationale for the boundary |
| **E4** | **One unified money ledger + a shared release-gate primitive** (funding-in / settlement-across / withdrawal-out; funding's gate = settlement's gate) | MED-HIGH | survives | HIGH | HIGH | combination | **ACTIONABLE** — the data model + reused gate |
| **E5** | **Points-first settlement** (the whole release lifecycle on points, zero send; the refund-send is the only real-money piece) | MED-HIGH | survives — converges with the funding finding's points-as-build/test-backend | HIGH | HIGH | lens + constraint | **ACTIONABLE** (converges with the funding + launch findings) |
| **E6** | **Auto-release graduation is a trigger-flip, not a rebuild** (operator + auto share the gate; operator → the dispute exception-handler) | MED | survives | HIGH | HIGH | extrapolation + constraint | **ACTIONABLE** — fold into P4 |
| **E8** | **Disputes/re-verdicts = a compensating ledger entry, not an un-pay** (settled is terminal; a reversal is a new balanced entry) | MED | survives | MED | HIGH | absence + domain (interpleader) | **ACTIONABLE** — fold into the edge handling |
| **E7′** | **The refund-send and the withdrawal-send are ONE outbound seam** (without forcing a Launcher balance) | MED | survives (the no-balance form) — the Launcher-balance variant was the failed depth | MED | HIGH | inversion | **REFINE** — unify the outbound send; don't add a Launcher balance |
| **E9** | **Settle atomically with the verdict** (same txn that resolves the Jump) | MED | PARTIAL — removes the race window for **auto-release**; couples to the verdict component (bad for operator-gated, which needs a window) | MED | needs both modes | constraint | **REFINE** — two-mode (atomic verdict+release for auto; a windowed gate for operator) |

**RE-TEST trigger:** E1 (pure-ledger) + E3 (key-exposure) recast the decomposition's "P3 is just an outbound piece." Re-tested: the refund-send is **the ONLY irreversible, key-touching act settlement owns** → it deserves the most-guarded treatment (operator-signed at launch; the last thing to auto-release; the one external-dependency quarantine). ✓ And E5 (points-first) recasts "P1 is the heaviest": at a points launch the gate exists but with **zero send-risk** — the difficulty is the gate's *correctness*, not its custody. ✓

---

## Assembly Check — the emergent architecture

Combining the ACTIONABLE survivors:

> **Settlement is a pure ledger state-machine, not a payment.** A resolved `Jump` triggers the **release of its slot's `escrow_hold`** — a terminal, **idempotent-by-construction** transition (the transition *is* the no-double-release guard; a replay is a no-op, E2). A **verified** Jump folds the held slot into a **`PAYOUT` credit to the Jumper's internal balance + a `COMMISSION` row** (commission-at-payout, held=budget) — **with no on-chain send** (the send is the Jumper's separate withdrawal). A **rejected/expired** Jump emits a **refund-send to the funding sender** — **the ONE irreversible, key-touching act settlement owns** (E1/E3), reusing the same outbound send seam as withdrawal (E7′). It is all **one unified money ledger** (funding writes escrow_hold → settlement folds it → withdrawal sends out, E4) over a **shared release-gate primitive** (the same err-toward-not-X integrity shape as the funding gate). **Auto-release is a trigger-flip** on that gate (E6); **disputes are compensating entries**, not un-pays (E8); and the whole lifecycle **ships on `points` with zero send** (E5), the refund-send being the only real-money piece.

**Emergent value:** reframing settlement as a **pure ledger state-machine** makes the boundary resolution and the money-safety goal **the same decision** — that is the deep insight. It (a) collapses the money-safety problem to *"apply each release event once,"* which the terminal state transition enforces structurally (E2); (b) **isolates the single irreversible act** (the refund-send) so all custodial-key risk concentrates in one low-frequency, most-guarded place (E3); (c) makes the high-frequency payout path **never touch the chain** (a security + simplicity win that compounds with scale); (d) reuses the funding finding's gate primitive + the existing `Payment`/`Jump` schema, so settlement is a **thin orchestration** over storage that already exists; and (e) ships the whole lifecycle on **points** (E5). This serves money-safety (structural exactly-once + isolated irreversibility), ship-readiness (thin orchestration + points-first), trust-fairness (instant balance credit, the send deferred), and operational-simplicity (operator→auto is a trigger-flip). One external dependency: the refund-send's outbound seam (the rail's send side) — the same quarantine shape as the @wallet/TON-Connect ones, and the **only** place it bites.

---

## Telemetry

- Generators: **4/4** (Combination, Absence, Domain-Transfer, Extrapolation) · Framers: **3/3** (Lens, Constraint, Inversion)
- **Convergence: YES** — Domain (Stripe balance-tx-vs-payout) + Inversion (settlement-never-touches-chain-for-payouts) + Lens (state-machine-not-payment) + Combination (one-ledger) converge on **"settlement is a pure ledger state-machine; the send is separate"** (E1). Inversion + Constraint independently reach idempotent-by-construction (E2). High confidence.
- Survivors tested: **9/9** (7 ACTIONABLE, 2 REFINE [E7′ unify-outbound, E9 two-mode]) · RE-TEST fired (the refund-send is the sole irreversible act; points-launch zeroes the send-risk).
- Inherited Frame Audit: fired-and-satisfied (all 5 challenged; A2/A3/A4/A5 survived/strengthened — includes-send FAILED on the two-phase-hold; commission-at-funding FAILED; per-task FAILED; no override).
- Failure modes observed: **none** — not premature-eval; not single-mechanism (7); not early-frame-lock (kept going past the state-machine reframe to the key-exposure + dispute-compensating-entry + points-first); not innovation-without-grounding (Stripe + double-entry + the repo's `PAYOUT`≠`WITHDRAWAL`/`Jump`/`Payment.status`); not exhaustion; not survival-bias (the includes-send and refund-as-balance inversions were surfaced and failed honestly).
- **Overall: PROCEED** — the **"settlement-as-a-pure-ledger-state-machine (idempotent-by-construction), the refund-send the sole isolated irreversibility, points-first"** architecture is the headline for Critique, with the refund-send's outbound-seam as its single load-bearing dependency.
