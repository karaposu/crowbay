# Critique — Task Funding + Escrow-Hold

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_02-26__task-funding-escrow-hold/_branch.md` (problem context = `sensemaking.md` SV6 + `decomposition.md` 7 pieces; candidates = `innovation.md` E1–E9 + the assembly "funding is a crypto payment processor").

---

## Phase 0 — Dimension Construction

**Extracted from sensemaking** (constraints C1–C7, FP1–3, KI1–6, MN1–4, the four `_branch` motivations: ship-readiness / money-integrity / conversion / de-risk-reconciliation).

**Project-specific risk dimension check (refinement note):** the candidate set touches project artifacts (the `Payment` ledger, the `Task` model, `escrow_hold`, the operator role) and money operations → at least one mechanism-oriented risk axis required. Adopted: **D4 External-Dependency Soundness** (the quarantine axis) + **D3's duplicate-derivable-state sub-criterion** (escrow-as-ledger-row vs `Task`-field).

**Frame-premise test (refinement note) — the candidate-space rests on inherited commitments (the launch finding + the wallet-linkage finding). Three load-bearing premises named + independently prosecuted:**

| Premise (inherited) | What-if-wrong | Independent evidence | Status |
|---|---|---|---|
| **FP-a** — escrow MUST be a ledger entry (two-phase-hold forces internal-balance) | if escrow could be held on-chain per-task, E6's unified-ledger + `escrow_hold` reuse would be over-engineering | the two-phase-hold is settled (user did not challenge); sensemaking re-tested it CONFIRMED-distinct; **codebase: `PaymentType.ESCROW_HOLD` already exists** | **HOLDS (validated)** |
| **FP-b** — TON-Connect `sendTransaction` can pre-set an immutable comment AND return a sender proof | E2 "matching-becomes-confirmation" collapses to comment-matching + separate sender-capture; the conversion + integrity win shrinks to the fallback | the TON-Connect SDK docs — **not in context, no access** | **QUARANTINED** |
| **FP-c** — "launch on points" is an acceptable launch slice | E5's "defer the whole crypto machine" describes a launch the user rejected ("real people tasks and money") → the reconciler is NOT deferrable; it's on the launch critical path | **user's own words** (the launch-stance reversal) vs the launch finding's "launch on points" | **TENSION — frame-preservation catch** |

FP-b and FP-c are the two premises the critique must carry forward as live (one quarantined, one a genuine correction). FP-a is validated against the schema.

### Dimensions (weighted by purpose-fitness)

| # | Dimension | Weight | Critical? | Success criterion (substance-level where load-bearing) | External anchor |
|---|---|---|---|---|---|
| **D1** | **Money-Integrity** | 0.25 | ✅ CRITICAL | never false-funds: a candidate must preserve finalized + ≥budget + matched + recorded-once + err-toward-NOT-funded. *Substance probe:* run the candidate against a concrete false-funded scenario (deposit seen-but-not-final; under-budget; double-tx). | C1/C2/FP2 + the false-funded-is-unrecoverable asymmetry |
| **D2** | **Reconciliation-Reliability** | 0.20 | ✅ CRITICAL | reliably answers "which task owns this deposit?"; the unmatched rate is bounded; an irreducible backstop exists. | KI1/KI3/MN1 |
| **D3** | **Inherited-Frame Coherence** | 0.15 | ✅ CRITICAL | fits the derived-ledger (money-state IS the ledger; no duplicate `Task`-field source-of-truth), refund-to-sender, single-rail-per-task, AND the **existing `Payment`/`escrow_hold`/`Task` schema**. *External anchor:* check the schema. | C3/C4/C5 + Synthesis Trigger |
| **D4** | **External-Dependency Soundness** | 0.15 | ✅ CRITICAL | the design degrades gracefully if the **TON-Connect funding API** is absent/different (the @wallet-quarantine precedent); no candidate is load-bearing-blocked on an unvalidated API. | the Open-items quarantine |
| **D5** | **Phase-Fit / Ship-Readiness** | 0.10 | HIGH | launches incrementally AND the launch slice matches the **public-real-money stance** (frame-premise FP-c). | SP3 + Strategic perspective + user stance |
| **D6** | **Conversion / Launcher-Friction** | 0.08 | HIGH | the first money action is one-tap-grade; the platform constructs the payment (minimal Launcher error). | Human perspective / FP3 |
| **D7** | **Feasibility / Tractability** | 0.04 | MED | buildable on the rail's receive side + `Payment` reuse + a small admin view. | Resource perspective |
| **D8** | **Elegance / Operation-Parsimony** | 0.03 | LOW | simplest sufficient; the invoice object unifies (matching/gate/idempotency/expiry/stray) rather than sprawling. | FP1 minimum-complexity |

**Dimension validation (failure-mode #1/#4/#8 guard):** D1–D2 cover the integrity + reconciliation perspectives (Risk/Technical); D3 covers Definitional + the inherited frame; D4 covers the external-dependency risk axis (the load-bearing mechanism-risk the default six omit); D5 covers Strategic/Phase + the **frame-premise FP-c** that the inherited "launch on points" silently carried; D6 covers Human; D7 Resource; D8 the minimum-complexity principle. The failure space (a false-funded task; an unmatched-deposit pileup; a schema mismatch; a quarantined API hard-blocking launch; a launch slice the user rejected) is spanned. No axis absent at the failure's actual plane.

---

## Phase 1 — Fitness Landscape

- **Viable region:** an **invoice/expected-deposit object** + a **strict err-not-funded gate** + **escrow as an `escrow_hold` ledger row** + an **operator-queue backstop** + **refund-to-sender-with-override**, all grounded in the existing schema and buildable with **zero external dependency** (comment-matching is the floor). This is where the grounded core lives.
- **Boundary region (viability depends on a contingency):** **TON-Connect-primary** (depends on FP-b validating + the funding-mix) and **points-first-as-launch** (depends on FP-c, which the user reversed). Strong cores, contingent framings → REFINE territory.
- **Dead region:** manual-comment-as-only-path (sensemaking eliminated); escrow-as-`Task`-field-source-of-truth (duplicate-derivable-state); optimistic funded-on-seen (false-funded); auto-refund-on-unmatched (loses exchange-funded money).
- **Unexplored region:** the **funding-mix ratio** (TON-Connect-capable Launchers vs exchange-originated) — no candidate measures it, yet it determines whether "primary/fallback" is correctly assigned. Topologically adjacent to the viable region → flagged, not fatal (the design is correct either way; only the emphasis shifts).

---

## Phase 2 + 3 — Adversarial Evaluation + Verdicts

### E1 — Funding = a crypto payment processor (invoice object) · **SURVIVE** (caveat)
- **Prosecution:** "payment processor" is an analogy, not a mechanism — Stripe has a card network that *guarantees* and *declines*; crypto has neither. The analogy imports the happy path; the hard part (irreversibility — you can't decline a malformed payment, only refund it) is exactly where it breaks. Does the invoice object reduce the reconciliation difficulty or just rename it?
- **Defense:** the invoice (expected-deposit `{task, amount, rail, comment, deadline}`) genuinely **unifies** matching (a join on the invoice), the gate (invoice amount), idempotency (tx-hash key), expiry (invoice deadline), and stray/refund (no-invoice = stray) into **one data structure** — real consolidation, and it tells you exactly which tables/states to build.
- **Collision:** the analogy is load-bearing where it unifies the data model and is *already* correctly bounded where it breaks (the design uses **refund-not-reject** + the err-not-funded gate, i.e. it does NOT assume a decline path). **SURVIVE.** *Caveat:* the "processor" framing must never lull the design into a decline/chargeback assumption — irreversibility (refund-not-reject) is the crypto-specific divergence and stays explicit. The invoice object is the real artifact; "payment processor" is the framing that organizes it. **D1 ✓ D2 ✓ D3 ✓ D8 ✓** — mechanism-independence **validated** (cites the verified `escrow_hold` schema + budget-at-creation).

### E2 — TON-Connect-invoice primary → matching becomes confirmation · **REFINE** (quarantined)
- **Prosecution (external-anchor + user-perspective):** rests ENTIRELY on the unvalidated FP-b. If a wallet lets the user *edit* the pre-set comment, or returns no proof, "matching becomes confirmation" is false. And the user's own sketch said *"the comment carries the task id"* (a manual path); the innovation pivoted to TON-Connect-**primary**, but the **exchange-originated segment (E7) cannot use TON-Connect at all** — if most Launchers fund from an exchange, "primary" covers the minority by volume.
- **Defense:** even with an editable comment, the platform *constructs the default* (address+amount+comment pre-filled) → the error rate collapses vs blank-comment manual paste; and it degrades gracefully to the comment-fallback the design already carries.
- **Collision:** E2's strength (move the error off the Launcher) holds *under partial API support* because the comment-fallback is the floor — but the prosecution lands on "**primary**": that label depends on (a) FP-b validating and (b) the funding-mix. **REFINE** → keep TON-Connect as the **preferred** path, architect comment-fallback + operator-queue as **first-class** (not the rare exception), and treat "primary" as *provisional until the API is validated and the funding-mix is known*. **D4 fails (quarantined); D6 ✓ when it holds.** Mechanism-independence **quarantined** (no external anchor citable).

### E5 — Points-first funding launch · **REFINE** (frame-preservation correction — the load-bearing catch)
- **Prosecution (frame-premise FP-c + user-anchor):** the user **explicitly rejected a no-real-money launch** — *"we will learn better with real production with real people tasks and money."* E5's headline — *"a points-first launch defers the whole crypto machine entirely"* / *"ships the whole funding lifecycle with zero crypto"* — describes a launch the user has said they don't want. If the launch IS real-money, the crypto reconciler (P1+P2) is **on the critical path, not deferred**. The innovation inherited the launch finding's "launch on points" and marked E5 "consistent with" it **without re-testing it against the user's later stance** — textbook inherited-frame preservation.
- **Defense:** points-first still has real value — it ships P3 (escrow ledger), P7 (lifecycle/funded-gate), P6 (points path) and exercises the whole loop (create→fund→open→settle) end-to-end with zero chain risk, behind the `off|points|real_crypto` flag — the mock-money analogue of the existing `CLARIFIER_BACKEND=off|mock|real` mock-first pattern.
- **Collision:** valid as a **build-order + testing strategy**, INVALID as a **launch-deferral** under a real-money stance. **REFINE** → reframe E5 from *"points-first launch defers the crypto machine"* to *"`points` is the mock-money build/test backend that ships the lifecycle + ledger early and de-risks everything **except** the reconciler — which the real-money launch still requires."* This is the Synthesis Trigger's exact demand (re-test the inherited "launch on points" commitment) discharged. **D5 fails as-framed; passes when reframed.**

### E6 — One unified money ledger · **SURVIVE** (caveat) · **VALIDATED against schema**
- **Prosecution:** three entry kinds (escrow_hold inbound / earned-balance outbound / settlement-transfer) on one ledger — elegance, or overloading one table with semantically different money-states? If a reconciliation bug blurs the earmark, a task's escrow could leak into a user's spendable balance.
- **Defense:** ONE source of truth — the wallet-linkage finding already committed to the derived-ledger (money state IS the ledger). Settlement as a ledger-internal transfer (escrow→balance) is the elegant consequence (no separate "pay out" send). The earmark is a column (task-id vs user-id), standard double-entry. **Codebase: `Payment` + `PaymentType.ESCROW_HOLD` already exist** — this is reuse, not new build.
- **Collision:** coherent with the inherited derived-ledger commitment + makes settlement a transfer + grounded in the real schema → **SURVIVE.** *Caveat:* the earmark boundary (task-escrow ≠ user-balance, movable only via the settlement transfer) must be an **enforced invariant** — decomposition P3's *"never lets a task's escrow be double-spent"* names it. **D3 ✓ (external-anchor validated) D8 ✓.**

### E7 — Exchange-originated funding is the hard segment · **SURVIVE** (as a design constraint)
- **Prosecution:** this is an *observation*, not a mechanism — it proposes nothing. And if the exchange segment is **large**, it inverts the architecture's emphasis (the "fallback" carries the most volume).
- **Defense:** naming the hard segment is load-bearing precisely because it prevents assuming TON-Connect covers everyone; it isolates where comment-fallback + per-task-address + refund-override are genuinely needed (not vestigial) and correctly makes the operator-queue + refund-override first-class.
- **Collision:** **SURVIVE** as a *sizing constraint on the fallback* (not a standalone mechanism). It sharpens E2's prosecution: read together, E2 is the **preferred** path and E7 warns the **fallback may carry more volume than "fallback" implies** → folds into the funding-mix-unknown flag. **D2 ✓.**

### E4 — Unmatched = a stray deposit (refund), not a matching failure · **SURVIVE** (folded; hard caveat)
- **Prosecution:** auto-treating an unmatched deposit as "stray→refund" risks **refunding a valid funding with a dropped comment** — and refunding it to an *exchange's* wallet loses the Launcher's money irrecoverably.
- **Defense:** the reframe correctly stops the system from treating unmatched as an agonized failure-state — it's either matchable (operator resolves) or a genuine stray.
- **Collision:** **SURVIVE folded into P5+P3** — "stray→refund" is the operator-queue's *resolution*, **never an automatic action**; an unmatched deposit goes to the queue first, and even a confirmed stray refunds under the refund-to-sender + exchange-override rule. **D1 ✓ only with the no-auto-refund caveat.**

### E8 — Funding deadline + deposit-after-expiry = stray-refund rule · **SURVIVE** (folded; caveat)
- **Prosecution:** a deposit that the Launcher *sent before* the deadline but that *finalizes after* it (finality latency) would be auto-cancelled + refunded — penalizing a good-faith Launcher and incurring gas + the exchange-override risk.
- **Defense:** a funding deadline is necessary (bounds `funding_pending`, cleans up abandoned tasks); a genuinely post-expiry deposit IS a stray.
- **Collision:** **SURVIVE folded into P7+P2** *with a finality-grace-buffer caveat* — the deadline must account for finality latency (in-flight-before-deadline should still fund, or the refund must be clean). **D1 ✓ D5 ✓.**

### E3 — Watcher shrinks to a per-invoice finality poll · **REFINE** (confirms innovation's own mark)
- **Prosecution:** the "shrink" applies only to TON-Connect-paid deposits (known expected tx); the **comment/exchange segment STILL needs a full chain-watch** on the platform wallet — and that chain-watch mode is the *heavier* build and the one the exchange segment depends on. "Shrinks to a poll" undersells P1.
- **Defense:** for the TON-Connect majority (if FP-b holds), a targeted finality poll on a known tx-hash is genuinely lighter than a chain-wide subscription.
- **Collision:** **REFINE** (as innovation already marked) — the watcher is **two-mode**; the chain-watch mode is **not optional** and is the heavier part. Don't let "shrinks to a poll" hide that P1's chain-watch is still required for launch. **D4 partial (the lighter mode is quarantined; the chain-watch mode is dependency-free).**

### E9 — Per-task deposit addresses · **DEFERRED** (caveat: revival may fire early)
- **Prosecution:** HD/sub-wallet derivation is real complexity — but the revival trigger ("comment-stripping recurs") **is** the exchange segment (E7), which may be present from day one → E9 might graduate sooner than "later."
- **Defense:** deferring keeps launch lean; the operator-queue covers comment-stripped deposits until volume justifies the derivation work.
- **Collision:** **DEFERRED holds**, but the revival trigger should be **watched from launch** (large exchange segment → graduate early). **D7 ✓ (defer is the tractable call).**

---

## Phase 3.5 — Assembly Check

The ACTIONABLE survivors compose into the **emergent architecture** (innovation's headline). Evaluated as its own candidate:

- **Prosecution:** three of the architecture's framing claims rest on unvalidated assumptions — TON-Connect-**primary** (FP-b, quarantined), **points-first-launch** (FP-c, user-rejected), and **exchange-is-the-edge** (the unmeasured funding-mix). If all three are wrong, is the architecture hollow?
- **Defense:** **strip all three and the CORE still stands** — funding = an **invoice object** (expected-deposit) + a **strict err-not-funded gate** + **escrow as an `escrow_hold` ledger row** + an **operator-queue backstop** + **refund-to-sender-with-override**. That core is **fully grounded in the verified schema** (`Payment`/`escrow_hold`/`Task`/`OPERATOR_USER_IDS`) and the inherited commitments, and is **buildable with zero external dependency** (comment-matching + operator queue is the floor). TON-Connect / points-first / funding-mix are **optimizations and config**, not the foundation.
- **Collision:** **SURVIVE — the convergent finding.** The architecture is sound *if the core is treated as load-bearing and the three framing claims as caveated/validated-when-confirmed*. The critique's net effect is not to kill anything but to **re-rank the three from "architecture" to "contingent optimization"** and promote the grounded core to the load-bearing center.

**Ranked survivors:**
1. **The grounded core** (invoice object + strict gate + `escrow_hold` ledger row + operator-queue + refund-with-override) — SURVIVE, **VALIDATED**, zero-external-dependency, schema-grounded.
2. **E1 / E6** — SURVIVE (validated), the framing + the data model.
3. **E7 / E4 / E8** — SURVIVE folded (design constraints + caveated edge-rules).
4. **E2 / E3** — REFINE (quarantined on FP-b; comment-fallback is the floor).
5. **E5** — REFINE (reframed: `points` = mock-money build/test backend, NOT a real-money-launch deferral).
6. **E9** — DEFERRED (watch the revival trigger).

---

## Phase 4 — Coverage + Convergence

**Coverage map:** D1 (integrity) — tested on E1/E4/E8 (false-funded, auto-refund, finality-race) · D2 (reconciliation) — E2/E7 · D3 (frame coherence) — E6, **external-anchor validated against the codebase** · D4 (external dep) — E2/E3 **quarantined** · D5 (phase-fit) — **E5, the frame-premise FP-c catch** · D6 (conversion) — E2 · D7 (feasibility) — E9 · D8 (elegance) — E1/E6. All eight dimensions discriminated (each produced a different verdict across candidates) — no rubber-stamp (2 REFINE + 1 DEFER), no nitpick (no KILL of a purpose-fulfilling candidate; the dead region was pre-eliminated by sensemaking, not re-litigated).

**Convergence:** a **clean SURVIVE with no critical-dimension caveat exists** — the grounded core (D1/D2/D3 all pass, external-anchor validated). The landscape is stable (the critique re-ranked but added no new region). The two material movements are **caveats/refinements, not new candidates**: the E5 reframe and the E2/E3 quarantine. → **TERMINATE with ranked survivors.**

**Signal: TERMINATE.** The architecture survives; the critique's value-add is two corrections CONCLUDE must carry: **(1)** E5 reframed (`points` is the mock-money build/test backend, not a real-money-launch deferral — the reconciler is on the launch critical path); **(2)** E2/E3 quarantined on the TON-Connect funding API (comment-fallback + operator-queue are first-class, not the exception). One flag for the finding's Open list: the **funding-mix ratio** (TON-Connect-capable vs exchange-originated) is unmeasured and decides the primary/fallback emphasis.

---

## Convergence Telemetry

- **Dimension coverage:** 8 dimensions, all discriminating (each produced ≥1 distinct verdict). Project-specific risk axis present (D4). Frame-premise dimension present (D5 + the FP-a/b/c prosecution). Substance + external-anchor criteria stated (D1/D3) and probed (E1/E6 against the verified schema; E4/E8 against concrete failure-cases).
- **Adversarial strength: STRONG.** Prosecution landed real hits — the E5 frame-preservation catch (a candidate the innovation marked ACTIONABLE-converged, REFINED here against the user's own words) and the E2 "primary"-is-contingent hit are advocate-would-pause objections, not nitpicks. Defense saved the grounded core honestly.
- **Landscape stability: STABLE** (re-ranked, no new region; the dead region was pre-eliminated upstream, not reopened).
- **Clean SURVIVE exists: YES** — the grounded core (zero-external-dependency, schema-validated).
- **Mechanism-independence:** the **core is VALIDATED** (cites the verified `Payment`/`escrow_hold`/`Task`/operator artifacts); the **TON-Connect-primary pillar (E2/E3) is QUARANTINED** (no external anchor citable — same shape as the outbound @wallet quarantine). The quarantine is **partial and isolated to the optimization**, not the convergence — the load-bearing core does not depend on it.
- **Failure modes observed:** none uncaught. Actively guarded: #1 Wrong-Dimensions (validated D-set against the 7 sensemaking perspectives) · #2 Rubber-Stamping (2 REFINE + the E5 catch) · #3 Nitpicking (no purpose-fulfilling candidate killed; severity-weighted) · #4/#8 Dimension/Axis-Absence (D4 + D5 added the mechanism-risk + frame-premise axes the default six omit) · #5 False-Convergence (a clean validated SURVIVE backs the terminate) · #9 External-Grounding-Absence (the schema external-anchor check fired; the TON-Connect gap is explicitly quarantined, not silently passed).

**Output: PROCEED** — TERMINATE with the grounded-core architecture as the ranked survivor; CONCLUDE carries the two corrections (E5 reframe, E2/E3 quarantine) + the funding-mix flag. Next: Routelister (the exhaust step).
