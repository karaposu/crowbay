# Critique — Settlement (Payout + Fee, or Refund)

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_06-41__settlement-payout-refund/_branch.md` (problem context = `sensemaking.md` SV6 + `decomposition.md` 6 pieces; candidates = `innovation.md` E1–E9 + the assembly "settlement is a pure ledger state-machine"). Schema facts cited were verified in code during sensemaking (`src/db/models/payment.py`, `jump.py`).

---

## Phase 0 — Dimension Construction

**Extracted from sensemaking** (C1–C7, FP1–3, KI1–6, MN1–4) + the four `_branch` motivations: money-safety / ship-readiness / trust-fairness / operational-simplicity. The user named **money-safety** as the dominant concern ("no double-release; idempotent on the held balance").

**Project-specific risk dimension check:** the candidate set touches project artifacts (the `Payment` ledger, the `Jump` model, the verdict component, `OPERATOR_USER_IDS`, the custodial signing key) + money operations → a mechanism-oriented risk axis is required. Adopted: **D4 Irreversibility-Containment** (the custody/key-exposure axis) + **D3's reuse-not-duplicate** sub-criterion.

**Frame-premise test — the candidate-space rests on inherited commitments (the task-funding finding + the wallet-linkage finding). Four load-bearing premises named + independently prosecuted:**

| Premise (inherited) | What-if-wrong | Independent evidence | Status |
|---|---|---|---|
| **FP-a** — settlement = a ledger transfer escrow→balance (task-funding's named seam) | if settlement must include the on-chain payout-send, the pure-ledger-state-machine reframe collapses | **codebase: `PAYOUT`≠`WITHDRAWAL` distinct `PaymentType` members; no balance column** + the two-phase-hold needs an internal balance to hold | **HOLDS (validated)** |
| **FP-b** — the two-phase-hold holds the Jumper's PAID balance N days (wallet-linkage) | if there's no hold, the payout could be a direct send and ledger-only is optional | the two-phase-hold is settled (the launch finding); it is the dispute/recovery window | **HOLDS (settled upstream)** |
| **FP-c** — commission-at-payout, held=budget (task-funding's blocked Q, resolved here) | if held≠budget, the `PAYOUT`+`COMMISSION`-sum-to-budget invariant breaks | task-funding settled held=budget; `COMMISSION` is a distinct existing type | **HOLDS; rate/who-bears-it OPEN (correctly bounded out)** |
| **FP-d** — the verdict (`Jump` status) is trustworthy/final | if verdicts flip or are wrong, settlement releases on a bad verdict → the worst money-loss; "settled is terminal" becomes dangerous | the verification component is upstream + out of scope; its reliability is **unproven here** | **QUARANTINED — the upstream dependency settlement can't control** |

FP-a/b/c are validated/settled; **FP-d (verdict trustworthiness) is the one live frame-premise** — it gates how safely auto-release (E6) can graduate, and it is the upstream surface settlement depends on but cannot verify.

### Dimensions (weighted by purpose-fitness)

| # | Dimension | Weight | Critical? | Success criterion (substance/external-anchor where load-bearing) | Anchor |
|---|---|---|---|---|---|
| **D1** | **Money-Safety / Exactly-Once** | 0.28 | ✅ CRITICAL | never double-releases; never false-releases (paying a rejected slot, refunding a completed one); idempotent-by-construction. *Substance probe:* run the candidate against concrete double-release + false-release scenarios. | C3/FP2/KI4 + the user's stated focus |
| **D2** | **Boundary-Correctness** | 0.18 | ✅ CRITICAL | settlement = the ledger release, NOT the on-chain payout-send; the irreversible step stays isolated + deferred. *External anchor:* the schema (`PAYOUT`≠`WITHDRAWAL`). | KI1/KI2 + the load-bearing axis |
| **D3** | **Inherited-Frame Coherence** | 0.15 | ✅ CRITICAL | fits the task-funding seam (settlement implements escrow→balance), the internal-balance/two-phase-hold, commission-at-payout (held=budget), refund-to-sender, AND the existing `Payment`/`Jump` schema. *External anchor:* check the schema. | C4/C5 + Synthesis Trigger |
| **D4** | **Irreversibility-Containment** | 0.15 | ✅ CRITICAL | the on-chain send (where loss + key-exposure concentrate) is isolated + most-guarded; no high-frequency path signs. | C7/the custodial frame/E3 |
| **D5** | **Trust-Fairness** | 0.10 | HIGH | the Jumper reliably paid on verified, the Launcher reliably refunded on rejected/expiry; "paid" is backed by real custody. | the Human perspective |
| **D6** | **Phase-Fit / Ship-Readiness** | 0.08 | HIGH | operator→auto staging; points-first; buildable on the existing models. | Strategic/Phase perspective |
| **D7** | **Feasibility / Tractability** | 0.04 | MED | reuses `Payment`/`Jump`/`OPERATOR_USER_IDS`; thin orchestration. | Resource perspective |
| **D8** | **Elegance / Operation-Parsimony** | 0.02 | LOW | the state-machine unifies; no new storage. | FP1 minimum-complexity |

**Dimension validation (failure-mode #1/#4/#8 guard):** D1–D2 cover integrity + boundary (Risk/Definitional); D3 the inherited frame (external-anchor); D4 the custody/irreversibility mechanism-risk the default six omit; D5 Human; D6 Strategic/Phase + the FP-d verdict-trust premise; D7 Resource; D8 minimum-complexity. The failure space (a double-release; a false-release on a bad verdict; a send-included-at-settlement breaking the hold; a key-exposure; a launch slice that can't ship real money) is spanned. No axis absent at the failure's actual plane.

---

## Phase 1 — Fitness Landscape

- **Viable region:** **release a held escrow slot exactly once, on a resolved verdict — payout → a `PAYOUT`+`COMMISSION` credit to the Jumper's internal balance (no send); refund → a send to the funding sender — erring toward not-released, on the existing ledger.** Schema-grounded, zero new storage, no external dependency for the core (the payout has no send).
- **Boundary region (viability depends on a contingency):** **auto-release** (depends on FP-d verdict-reliability) and **idempotent-by-construction** (depends on a concrete DB-level mechanism being pinned). Strong cores, contingent on a named mechanism / an upstream reliability → REFINE territory.
- **Dead region:** settlement-includes-the-on-chain-payout-send (breaks the two-phase-hold + derived-balance — sensemaking eliminated); per-task (not per-slot) settlement; a read-then-write "has it been paid?" check (races); commission-at-funding; refund-to-a-Launcher-balance.
- **Unexplored region:** the **verdict-reliability signal** (the false-verified rate) that should gate auto-release — no candidate measures it, yet it determines when auto-release is safe. Topologically adjacent to the boundary region (auto-release) → flagged, not fatal (operator-gated is the safe default until it's known).

---

## Phase 2 + 3 — Adversarial Evaluation + Verdicts

### E1 — Settlement is a pure ledger state-machine, not a payment · **SURVIVE** (caveat)
- **Prosecution (user-perspective):** the user said "the platform signs the send" — the reframe tells the user their mental model is wrong. And a "pure ledger" payout means the Jumper's pay is just a number in a DB until they withdraw — between settlement and withdrawal the platform merely *owes* the Jumper; if it's insolvent/hacked, the Jumper has a credit but no coins. Is settlement-as-a-credit actually paying, or just promising?
- **Defense:** the reframe is load-bearing because it separates the **reversible internal credit** from the **irreversible external send** — which is exactly what makes money-safety tractable (you can correct a ledger credit; you can't claw back a send). `PAYOUT`≠`WITHDRAWAL` + the two-phase-hold prove it's the existing structure, not a relabel. The user's "signs the send" is reconciled (the operator signs the *refund*-send + later the withdrawal; the payout-credit is internal).
- **Collision:** **SURVIVE.** *Caveat:* "paid" = "credited + owed"; the credit is sound **only because the escrow_hold is real custody** (the funding concept held real coins). The design must state that the internal balance is backed by held escrow, not a promise against nothing. **D1✓ D2✓ D3✓** — mechanism-independence **validated** (cites the verified `PAYOUT`≠`WITHDRAWAL` schema).

### E2 — Exactly-once is idempotent-by-construction · **REFINE** (the load-bearing gap)
- **Prosecution (specification-gap + failure-case):** "the terminal state transition IS the guard" — but a state transition still needs a *correct implementation*. Concrete failure: two concurrent transactions both read `status='held'`, both write `'released'` under READ COMMITTED isolation → **double-release**. "By construction" is only true under the right isolation/locking; the candidate **presupposes the mechanism without specifying it**. HOW is the terminal transition enforced — an optimistic version column? `SELECT FOR UPDATE` on the escrow_hold? a **unique constraint** on the release key?
- **Defense:** the principle is right (make the release a terminal transition, not a read-then-act check); it correctly rejects the racing "has it been paid?" check; the decomposition named the row-lock + the Jump-keyed idempotency.
- **Collision:** **REFINE** — "idempotent-by-construction" is the right principle with an operational gap: it MUST pin the concrete DB-level exactly-once mechanism. Recommend a **unique constraint on the release ledger key (e.g., `(jump_id, payment_type)`)** so the database itself rejects the second release insert, **plus** a row-lock (`SELECT FOR UPDATE`) on the slot's escrow_hold for the read-decide-write. Without naming this, "by construction" is aspirational. **This is the inquiry's one load-bearing refinement** (the user's stated dominant concern lives exactly here). **D1 gap until pinned.**

### E3 — Ledger-only payout minimizes custodial key exposure · **SURVIVE** (scoped)
- **Prosecution:** the signing key still signs every refund-send AND every withdrawal — and withdrawals (every Jumper eventually cashes out) are high-frequency at scale. "The high-frequency path never touches the key" only holds if settlements outnumber withdrawals; the exposure isn't eliminated, just moved to withdrawal.
- **Defense:** it's still a real reduction — settlements are per-slot (continuous), withdrawals are per-cash-out (batched, delayed by the two-phase-hold). And withdrawal is OUT of scope (wallet-linkage), so **settlement itself genuinely never signs for payouts**; its only signed act is the refund-send.
- **Collision:** **SURVIVE (scoped)** — true AS STATED: *settlement's* risk surface is just the refund-send. It does not eliminate key exposure globally (withdrawal still signs). SURVIVE as a correct scoping of settlement's risk surface, not a global security claim. **D4✓.**

### E4 — One unified ledger + shared release-gate primitive · **REFINE** (split the claim)
- **Prosecution:** "funding's gate = settlement's gate" — funding's gate checks finalized+matched+≥budget+rail (chain facts); settlement's gate checks resolved-verdict+unsettled+exactly-once (ledger facts). Those are **different checks**; claiming "one gate primitive" over-abstracts two genuinely different gates into a leaky shared abstraction.
- **Defense:** the unified ledger is genuinely one structure (the schema has all types on one `Payment` table); the SHARED part is the integrity *discipline* (err-toward-not-X + exactly-once + idempotency-keyed), not the predicates.
- **Collision:** **REFINE — split the claim.** "**One unified ledger**" → **SURVIVE** (schema-grounded: funding writes escrow_hold, settlement folds it, withdrawal sends out, all on `Payment`). "**Shared release-gate primitive**" → downgrade to "a **shared integrity discipline** (err-toward-not-X + idempotency), with **concept-specific predicates**" — do NOT build one literal shared gate function. **D3✓ for the ledger; the gate-primitive over-claim corrected.**

### E5 — Points-first settlement · **SURVIVE** (reframed, consistent with the funding finding)
- **Prosecution (frame-premise, user-anchor):** the user wants real money at launch; if settlement ships on points, no real Jumper gets real money.
- **Defense:** the funding inquiry already resolved this — `points` is the **mock-money build/test backend**, not a launch-deferral. And here it's even cleaner: the release lifecycle (verdict→release→ledger→status) is **identical** in points and crypto; **only the refund-send differs**. So points-first ships the entire release engine + ledger ops + gate + operator UX with zero send, and lighting up `real_crypto` adds **only the refund-send**.
- **Collision:** **SURVIVE** (reframed consistently) — `points`-settlement is the build/test backend that ships the whole release lifecycle minus the refund-send; the real-money launch still needs the refund-send (and the verified-payout must credit a real-coin-backed balance). The actionable insight: **real_crypto adds only the refund-send on top of the points release engine.** **D6✓.**

### E6 — Auto-release is a trigger-flip · **SURVIVE** (hard caveat — ties to FP-d)
- **Prosecution (failure-case):** auto-releasing on a verdict means a **wrong or gamed verdict auto-pays with no human in the loop** — removing the operator removes the last money-safety check. The "trigger-flip" framing undersells that auto-release changes the *risk profile* (a false-verified now auto-loses money).
- **Defense:** the gate (exactly-once, err-not-released) is unchanged; only WHO fires it changes; and it only graduates "when trust/volume warrants."
- **Collision:** **SURVIVE with a hard caveat** — mechanically the trigger-flip is right (the gate is shared), but the **graduation criterion is a risk decision, not a volume threshold**: auto-release is safe only when the **verdict is trustworthy enough to lose money on automatically** (the FP-d premise). Fold into P4 with: **the auto-release graduation must gate on verdict-reliability (the false-verified rate), not merely trust/volume.** **D6✓ / D1 caveat.**

### E8 — Disputes = compensating entries · **SURVIVE** (window caveat)
- **Prosecution:** a compensating entry can't recover coins already **withdrawn**. If a slot was verified → paid (credited) → the Jumper withdrew → then the verdict is reversed, the compensating entry just creates a negative balance the Jumper may never repay.
- **Defense:** that's exactly why the two-phase-hold exists — it's the dispute window *before* withdrawal; a compensating entry within the hold window is clean (the credit is still internal).
- **Collision:** **SURVIVE with the caveat** — compensating entries are clean **within the two-phase-hold window** (pre-withdrawal); after withdrawal a reversal is a debt. Therefore **the two-phase-hold window must be ≥ the dispute window** (a constraint that couples to the two-phase-hold concept — out of scope but flagged). **D1✓ within-window.**

### E7′ — Unify the outbound send (refund-send + withdrawal-send = one seam) · **SURVIVE**
- **Prosecution:** the refund-send (to a Launcher's funding wallet) and the withdrawal-send (to a Jumper's linked wallet) have different destinations, triggers, and auth — forcing "one seam" might conflate two things that should stay separate.
- **Defense:** the **send seam** (the rail's outbound primitive: sign a tx to (address, amount) on a rail) is the same; both call it with different args. Sharing it avoids two implementations of the risky signing path → ONE place to secure the key (reinforces E3).
- **Collision:** **SURVIVE** — unify the **send mechanism** (the rail's outbound signing primitive), not the policy; refund-send and withdrawal-send share the seam (one key-touching path to secure) but keep distinct triggers/destinations. **D4✓.**

### E9 — Settle atomically with the verdict · **REFINE → subsumed by E2**
- **Prosecution:** settling in the same transaction as the verdict **couples settlement to the verdict component** (breaks the clean seam) and means a settlement bug could roll back a verdict.
- **Defense:** for auto-release, atomic verdict+release removes the double-fire race window.
- **Collision:** **REFINE** — atomic-with-verdict is the **wrong mechanism for exactly-once**: keep the verdict→settlement seam **decoupled** (a resolved Jump is an event settlement consumes) and achieve exactly-once via the **DB-level guard (E2-refined: the unique constraint + row-lock)**, not via atomic coupling. E9 is **subsumed by E2's mechanism** — do not couple to the verdict txn. **D1 via E2.**

---

## Phase 3.5 — Assembly Check

The ACTIONABLE survivors compose into the **emergent architecture** (innovation's headline). Evaluated as its own candidate:

- **Prosecution:** the headline ("pure ledger state-machine") rests on four supports — (a) the schema staying `PAYOUT`≠`WITHDRAWAL`, (b) the two-phase-hold existing, (c) the verdict being trustworthy enough (FP-d), and (d) a DB-level exactly-once mechanism that the candidate **never specified** (E2). Two are external/out-of-scope; one (the DB mechanism) is an unfilled gap in the load-bearing piece.
- **Defense:** **strip those and the CORE still stands** — settlement = release a held escrow slot **exactly once**, payout→balance-credit (no send), refund→send, erring toward not-released, on the existing ledger. That core is **schema-grounded** (`PAYOUT`/`COMMISSION`/`WITHDRAWAL`/`Jump`/`Payment.status` all exist) and buildable with **zero new storage** and **zero external dependency** (the payout has no send). The two-phase-hold + verdict are correctly out-of-scope seams; the DB mechanism is the one thing to pin.
- **Collision:** **SURVIVE — the convergent finding.** The critique's net is four sharpenings, not a kill: **(1) pin the DB-level exactly-once mechanism** (E2 — the unique constraint on the release key + a row-lock; the load-bearing gap, exactly where the user's stated concern lives); **(2) auto-release graduation gates on verdict-reliability, not just volume** (E6/FP-d); **(3) the two-phase-hold window must be ≥ the dispute window** (E8); **(4) "one ledger" SURVIVEs but "one shared gate primitive" downgrades to a shared integrity discipline** (E4). The **"boundary = money-safety"** deep insight survives as the convergent finding (ledger-only payout is both idempotent-friendly and key-exposure-minimal).

**Ranked survivors:**
1. **The grounded core** (release-a-held-slot-exactly-once + payout→credit/refund→send + err-not-released, on the existing ledger) — SURVIVE, **VALIDATED**, zero-new-storage, zero-external-dependency-for-payout.
2. **E1 / E3 / E7′** — SURVIVE (the state-machine framing + the isolated-irreversibility + the unified send seam).
3. **E5 / E8** — SURVIVE (points-first build/test backend; compensating-entry within the hold window).
4. **E2** — REFINE (pin the DB-level exactly-once mechanism — the one load-bearing gap).
5. **E4 / E6 / E9** — REFINE (split the ledger/gate claim; gate auto-release on verdict-reliability; subsume atomic-coupling into E2's guard).

---

## Phase 4 — Coverage + Convergence

**Coverage map:** D1 (money-safety) — tested on E2 (double-release race), E6 (false-verified auto-pay), E8 (post-withdrawal reversal) · D2 (boundary) — E1, **external-anchor validated** (`PAYOUT`≠`WITHDRAWAL`) · D3 (frame coherence) — E4, schema-grounded · D4 (irreversibility) — E3/E7′ · D5 (trust-fairness) — E1 (credit-is-backed caveat) · D6 (phase-fit) — E5/E6 · D7 (feasibility) — the reuse · D8 (elegance) — E1. All eight dimensions discriminated (3 REFINE + 6 SURVIVE-with-caveats; no rubber-stamp, no nitpick — the dead region was pre-eliminated by sensemaking, not re-litigated).

**Convergence:** a **clean SURVIVE with no critical-dimension caveat exists** — the grounded core (D1 via the pin, D2/D3 external-anchor validated, D4 scoped). The landscape is stable (re-ranked, no new region; the unexplored verdict-reliability signal is flagged, not fatal). The one material movement is **E2 (pin the exactly-once mechanism)** — a refinement, not a new candidate. → **TERMINATE with ranked survivors.**

**Signal: TERMINATE.** The architecture survives; the critique's value-add is the four corrections CONCLUDE must carry: **(1)** pin the DB-level exactly-once mechanism (unique constraint on the release key + row-lock — the load-bearing refine); **(2)** auto-release graduation gates on verdict-reliability, not just volume; **(3)** the two-phase-hold window ≥ the dispute window; **(4)** "one ledger" survives, "one shared gate primitive" downgrades to a shared integrity discipline. Open flags for the finding: the **commission rate/who-bears-it** (set elsewhere); the **verdict-reliability signal** (gates auto-release); the **refund-send outbound seam** (the one external dependency, shared with withdrawal).

---

## Convergence Telemetry

- **Dimension coverage:** 8 dimensions, all discriminating. Project-specific risk axis present (D4 irreversibility-containment). Frame-premise dimension present (D6 carries FP-d + the FP-a/b/c/d prosecution). Substance + external-anchor criteria stated (D1/D2/D3) and probed (E2 against a concrete double-release race; E1 against the credit-is-a-liability case; E4 against the schema).
- **Adversarial strength: STRONG.** Prosecution landed real hits — the **E2 exactly-once-mechanism gap** (the candidate said "by construction" without specifying HOW; the user's dominant concern lives exactly there) and the **E6 verdict-reliability-not-volume** catch are advocate-would-pause objections, not nitpicks. Defense saved the grounded core honestly.
- **Landscape stability: STABLE** (re-ranked, no new region; the dead region was pre-eliminated upstream).
- **Clean SURVIVE exists: YES** — the grounded core (zero-new-storage, schema-validated, no external dependency for the payout path).
- **Mechanism-independence:** the **core is VALIDATED** (cites the verified `PAYOUT`≠`WITHDRAWAL`/`Jump`/`Payment.status` artifacts); **no quarantine needed for the core** — unlike the funding inquiry's TON-Connect, settlement's payout has **no external dependency** (the only external surface is the refund-send's outbound seam, which is isolated and shared with withdrawal).
- **Failure modes observed:** none uncaught. Actively guarded: #1 Wrong-Dimensions (validated D-set against the 9 sensemaking perspectives) · #2 Rubber-Stamping (3 REFINE + the E2/E6 hits) · #3 Nitpicking (no purpose-fulfilling candidate killed; severity-weighted) · #4/#8 Dimension/Axis-Absence (D4 + the FP-d frame-premise added the custody + verdict-trust axes the default six omit) · #5 False-Convergence (a clean validated SURVIVE backs the terminate) · #9 External-Grounding-Absence (the schema external-anchor fired; the one external dependency — the refund-send seam — is explicitly scoped, not silently passed).

**Output: PROCEED** — TERMINATE with the grounded-core architecture (settlement = a pure ledger state-machine releasing a held slot exactly once) as the ranked survivor; CONCLUDE carries the four corrections (pin the exactly-once mechanism; verdict-reliability-gated auto-release; two-phase-hold-window ≥ dispute-window; split the ledger/gate claim) + the open flags. Next: Routelister (the exhaust step).
