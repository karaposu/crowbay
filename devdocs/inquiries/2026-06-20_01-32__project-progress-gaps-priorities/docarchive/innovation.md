# Innovation — Leverage Points on the Gaps / Priorities

## User Input

```
_branch.md + sensemaking.md + decomposition.md + surfacing.md. Generate non-obvious moves / reframes on the gaps + priorities — better sequencing/de-risking of P1 verdict-path + P2 settlement-engine, leveraging the built attribute-verification work toward the M2 identity floor, the smallest end-to-end slice that proves the loop, turning on built-but-off subsystems cheaply, and the OPEN (launch-loop-now vs trust-first). Surface what a plain reading misses.
```

**Seed (Collision + Dissatisfaction):** "the money loop is the largest gap and is stalled — yet a lot was just built nearby (attribute-verification, an operator-write pattern, a settlement spine). What can the built-but-adjacent work do for the loop that a plain reading misses?"

**Methodology mode:** inherited = **Generator-weighted exploration** (the ask says "surface leverage points / reframes a plain reading would miss" → novelty-first). Alternative = Standard-default (balanced ship-ready). What follows under the alternative: a tidy re-statement of the roadmap order — predictable, low marginal value. **Decision:** run Generator-weighted with strong Framer presence (the ask wants reframes); the obvious roadmap re-plan is explicitly out of scope.

---

## Phase 2 — Generate (mechanism outputs)

### Lens Shifting → **C1: the recent "off-path" work built the operator-VERDICT pattern the money loop needs.**
Plain reading: Proof Uploading R3 (attribute extraction) is off the money-loop critical path. Shift the lens to *"the operator cockpit is one build with two queues"* (the roadmap's own S3 phrasing). Under that lens, R3's `verify_user`/`reject_proofs` — **operator-gated (`OPERATOR_USER_IDS`), reviews an artifact, approve/reject, writes the outcome + audit** — is *structurally identical* to S3's proof-verdict (operator reviews a recording → approve/reject → triggers settlement). The recent work built a **reusable operator-review-write template**. → S3 is cheaper than the roadmap costed it, *because of* the burst.

### Combination → **C2: decouple the verdict EVENT from the recording PIPE.**
Combine {settlement spine is done} + {`approve_jump` exists} + {R3 operator-gate}. The decomposition split P1 into gateway→capture→verdict as one cluster — but the **verdict event** (an operator approve/reject) and the **recording pipe** (gateway + proof-capture) are separable. Build **P2 settlement against a STUB verdict** (operator approves *on trust*, reusing the R3 operator pattern) **now** — proving the highest-correctness piece (exactly-once) *without the gateway*. Add the real recording pipe as a verdict *input upgrade* afterward.

### Inversion → **C3: "build the loop, then run it" → run it manually first (concierge loop).**
Level-1 invert "the loop must be built before it runs" → an operator runs the whole loop *by hand* (funds, eyeballs proof in chat, writes a points payout) for the first few real tasks. Level-2 (system): **the launchable-MVP's first validation isn't the code — it's whether anyone posts + does tasks.** A concierge loop tests the *product hypothesis* at near-zero build cost, before the automated engine exists. This challenges the seed's implicit assumption that "the next work is necessarily code."

### Constraint Manipulation
- **REMOVE "an operator must rule every proof" → C4: the Launcher can approve their own task's proof.** The Launcher knows if their task was done. Launcher-approves on the happy path, operator as the *dispute backstop only* — removes the operator bottleneck from the common case. Lighter S3 for a capped/invite launch (collusion risk bounded by small N + the operator backstop).
- **ADD "no new gateway work allowed this milestone"** → forces C2 (stub-verdict, settlement-first). The constraint *focuses* rather than limits: it surfaces the thin-slice path.

### Absence Recognition
- **Patch-level → C5a: there is no DISPUTE path.** approve/reject exists; "Launcher and Jumper disagree" does not. The moment real money flows, dispute resolution becomes load-bearing — and it's absent from every artifact.
- **Redesign-level → C5b: the verdict→settlement EVENT seam doesn't exist yet.** If designed from scratch, a domain event `ProofVerdict(approved|rejected)` would be the contract settlement subscribes to. Defining that seam **first** (before P1c or P2b is built) is what *lets* the stub-verdict thin-slice (C2) work and lets P1/P2 be built in parallel.
- **Already-present-in-different-form:** S3/S5 are **not greenfield** — the project already has an operator-review-write pattern (R3), an `audit` service, a `notifier`, and `approve_jump`. The money-loop verdict + state machine are *recombinations of existing patterns*, not new inventions.

### Domain Transfer → **C6: marketplace auto-release-unless-disputed.**
From Upwork/Fiverr/Stripe-escrow: settlement doesn't need an operator approve per task — **auto-release the hold to the Jumper after an N-day review window unless the Launcher disputes.** This inverts the verdict default (approve-by-timeout vs approve-by-click) and collapses operator load to the dispute exceptions only. It is the *same primitive* as the roadmap's two-phase claw-back hold — so it's nearly free, and it makes C4's "operator only on disputes" the natural shape.

### Extrapolation → **C7: the "verified-but-never-ran" trajectory.**
If "deepen the trust/verification layer" continues (face-embedding, R4 cockpit, more KYC), the codebase accretes a beautifully-verified marketplace that **has never moved a cent**. The longer the loop waits, the more the project optimizes for a product whose core hypothesis is still unvalidated. The corrective pull: run *some* money loop (even concierge) soon, for the product signal.

---

## Phase 3 — Test (5-test survival)

| Cand | Novelty | Scrutiny survival | Fertility | Actionable | Mech-independence | Verdict |
|---|---|---|---|---|---|---|
| **C1** R3 = verdict template | MED (reframe) | Strong — code paths are structurally identical (operator-gate + approve/reject + audit) | opens cheap-S3 | YES — copy the `verify_user`/`reject_proofs` shape for proof-verdict | Lens+Absence both reach it | **ACTIONABLE** |
| **C2** decouple verdict/pipe | HIGH | Strong — settlement's exactly-once logic is independent of *how* the verdict arrives | opens settlement-first | YES — stub verdict = an operator approve button | Combination+Constraint+Absence converge | **ACTIONABLE** |
| **C3** concierge loop | MED | Survives "but it doesn't scale" — it's a *validation*, not the product | opens product-signal-before-engine | YES — an operator + a spreadsheet | Inversion+Extrapolation converge | **ACTIONABLE (as a validation option)** |
| **C4** Launcher-approves | HIGH | Partial — collusion/dispute risk; survives only bounded (capped/invite + operator backstop) | opens lighter-S3 | YES, conditionally | Constraint-only | **DEFERRED** (revival: if operator-bottleneck becomes real at launch) |
| **C5a** dispute path absent | MED | Strong — verifiably absent; load-bearing at real money | opens a needed M2 piece | YES — name it in P6/safety-gate | Absence-only | **ACTIONABLE (as a flagged gap)** |
| **C5b** verdict→settlement event seam | HIGH | Strong — it's the decomposition's P1c→P2 interface, made first-class | enables C2 + parallel P1/P2 | YES — define the event before building either side | Absence+Combination | **ACTIONABLE** |
| **C6** auto-release-unless-disputed | HIGH | Strong — proven in marketplaces; = the claw-back primitive | reshapes the whole verdict model | YES (a design choice for P2c/P6) | Domain+Constraint+Inversion converge | **ACTIONABLE (as a design option)** |
| **C7** verified-but-never-ran | MED | Strong — it's the F2 risk extrapolated | motivates the priority | YES (it's a *why*, not a build) | Extrapolation+Inversion | **ACTIONABLE (as the motivating pull)** |

---

## Assembly Check — the emergent architecture

Combining the ACTIONABLE survivors yields one coherent reframe a plain reading misses:

> ### The "thinnest viable money loop" — prove settlement BEFORE the recording pipe.
>
> 1. **Define the `ProofVerdict` event seam first (C5b)** — the contract between verdict and settlement. Both sides build against it in parallel.
> 2. **Build P2 (exactly-once settlement) against a STUB verdict (C2)** — an operator approve/reject button **reusing the R3 operator-write pattern (C1)**. No gateway needed. The highest-correctness, highest-value piece gets proven *first and in isolation*.
> 3. **Run a points pilot with a few REAL invited users (C3)** doing real tasks, operator-approved-on-trust — validating **both** money-correctness **and** the product hypothesis at near-zero risk.
> 4. **Then add the recording pipe (P1a gateway + P1b capture)** as a verdict *input upgrade* — the heavy infra no longer blocks the validation.
> 5. **Adopt auto-release-unless-disputed (C6)** as the verdict default + add the **dispute path (C5a)** — lightening operator load to exceptions and pre-building M2's safety primitives.

**Emergent value:** this **re-sequences the decomposition's critical path** — P2 (settlement) can be proven *before* P1 (the recording pipe), inverting the apparent "gateway-first" order, because the verdict can be stubbed. The single highest-correctness build gets de-risked earliest, and the gateway (an external-dependency risk) moves off the critical path of *validating the money loop*.

**On F2 (the "off-path" verdict), softened:** the recent attribute-verification burst was not purely off-path — it produced the **operator-review-write pattern** (C1) the money verdict reuses, and pre-built part of M2's **identity floor**. It ran ahead of sequence, but it left reusable tools on the path it ran ahead of.

**On the OPEN (launch-loop-now vs trust-first), collapsed:** they are not exclusive. "Launch-loop-now" can be the **thin/concierge loop (C3)** — cheap, validating the hypothesis — *while* the already-built trust layer waits for when real money + scale arrive. The dilemma dissolves: run a thin loop now; the trust depth is already there for later.

---

## Telemetry

- Coverage: all 7 mechanisms fired (4 Generators + 3 Framers). Minimum (1G+1F) exceeded.
- Convergence: C2 (decouple) reached by Combination + Constraint + Absence; C6 (auto-release) by Domain + Constraint + Inversion → high confidence on the thin-slice architecture.
- Inherited-frame audit: the seed's central assumption — "the recent burst was off-path / the gateway-first order is fixed" — was explicitly challenged (C1 softens off-path; C2/C5b invert gateway-first). Audit does not fire.
- Survivors: 6 ACTIONABLE + 1 DEFERRED (C4) + dispute-path flagged.
- Failure modes checked: premature-evaluation (held testing to Phase 3), survival-bias (C4 kept DEFERRED not forced), innovation-without-grounding (every candidate cites real code: R3 pattern, settlement spine, approve_jump, claw-back).
