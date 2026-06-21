# Route-Map — Onward Field: Settlement Engine

## User Input

```
territory: the inquiry's artifacts. goal: the settlement-engine design (should/shouldn't + meaning gaps). Stabilized: a structurally-enforced per-jump conservation engine — exactly-once = a per-jump unique key inserted ATOMICALLY with the payout (a duplicate rolls back) + a row-lock; conservation = a locked derived query (Σreleases ≤ hold); completeness = enumerated triggers (every terminal path settles, no money stranded) + idempotent re-click; atomicity = one DB txn; finality = one-way (DISPUTED=claw-back hook). Must-build-now: the unique key + REFUND type (migration) + the release op + the double-entry test oracle. The OUTBOX + automated SWEEP are crypto/scale graduations (keep backend.send() abstracted). The COMMISSION model is the build-prerequisite USER decision (recommend off-the-top + rate). Serve: what to build + in what order.
```

## Map Header

- **Identities (routes):** 11
- **High-priority:** 6 (R1, R2, R3, R4, R5, R6) — the must-build-now set
- **Mode:** root / project-space (breadth) · **Entry:** fresh
- **The first move:** R1 (settle the commission model with the user) — the release math depends on it.

## Route Index

| # | Direction | grain | kind | engagement | Priority |
|---|---|---|---|---|---|
| R1 | Settle the COMMISSION model with the user (off-the-top + rate?) | project | epistemic | PURSUE-SEED | **HIGH** |
| R2 | The schema migration — per-jump unique settlement key + REFUND(+1) type | project | teleological | DEVELOP | **HIGH** |
| R3 | The RELEASE operation (settle: atomic key+payout, row-lock, conservation, COMPLETED-direct) | project | teleological | DEVELOP | **HIGH** |
| R4 | Funding / escrow-hold (the precondition, build item #2) | project | teleological | DEVELOP | **HIGH** |
| R5 | The trigger wiring (stub operator approve/reject + every refund path) | project | teleological | DEVELOP | **HIGH** |
| R6 | The double-entry money-correctness TEST ORACLE | project | epistemic | TEST | **HIGH** |
| R7 | Conservation as a derived query (reuse balance()) | project | teleological | DEEPEN | MED |
| R8 | The points pilot (flip SETTLEMENT_BACKEND=points; run the loop) | project | epistemic | TEST | MED |
| R9 | The OUTBOX seam (PENDING intent + async sender) — crypto graduation | project | teleological | INVESTIGATE-FRONTIER | LOW |
| R10 | The automated reconciliation SWEEP — scale/robustness graduation | project | teleological | INVESTIGATE-FRONTIER | LOW |
| R11 | The SUBMITTED-never-verified timeout policy | project | epistemic | REFRAME | LOW |

---

## Per-Route Records

### R1 — Settle the COMMISSION model with the user
- **epistemic · PURSUE-SEED** — **Movement:** decide the commission model (recommended: off-the-top, a configurable rate — `you_earn` is gross, platform takes a %) vs on-top (Launcher pays you_earn + commission). **WHY:** the release math (net = you_earn − commission) depends on it — a **build-time prerequisite**, the one genuine product decision. **Priority HIGH · Confidence HIGH.**

### R2 — The schema migration
- **teleological · DEVELOP** — **Movement:** add a **per-jump unique settlement key** (a `Settlement{jump_id UNIQUE,...}` row or a unique index — the DB rejects a 2nd settle) + a **`REFUND` (+1) type** to `PaymentType` + the `_SIGN` map. **WHY:** the DB-level exactly-once guarantee + the missing refund type; one migration. **Priority HIGH · Confidence HIGH.**

### R3 — The RELEASE operation (the core)
- **teleological · DEVELOP** — **Movement:** `settle(jump)` — under a **row-lock**, insert the unique key + write the rows (PAYOUT+COMMISSION or REFUND) as **COMPLETED** in **ONE transaction** (a duplicate → the key fails → the payout rolls back); conservation-check (Σreleases ≤ hold) **in the same lock**; call `backend.send()` (no-op on points). **WHY:** the highest-correctness piece. **Priority HIGH · Confidence MED.**
  - Meaning-gaps: *atomicity of key+payout* — high — the key insert and the payout MUST be one transaction (the real exactly-once mechanism); *lock scope* — high — the conservation check + write in the same lock.

### R4 — Funding / escrow-hold (the precondition)
- **teleological · DEVELOP** — **Movement:** an ESCROW_HOLD on the Launcher for the budget; reversible; settlement releases against it. **WHY:** settlement has nothing to release without a hold (build item #2). **Priority HIGH · Confidence HIGH.**
  - Meaning-gaps: *hold-accounting* — high — R3's conservation ASSUMES this records the hold correctly; build/test both against the same `held=Σreleases` identity. Depth-link: money-loop R4/S2.

### R5 — The trigger wiring (completeness)
- **teleological · DEVELOP** — **Movement:** VERIFIED→pay; REJECTED/FORFEITED/submission-expiry/unfilled-slots→refund; CANCELLED→refund-remaining; DISPUTED→hold; **a stub operator approve/reject button** drives it at launch. **WHY:** every terminal path settles → no money stranded; a crash is operator-recoverable via idempotent re-click. **Priority HIGH · Confidence HIGH.**
  - Depth-link: `2026-06-20_02-05__proof-verdict-design` — the real verdict replaces the stub button later.

### R6 — The double-entry TEST ORACLE
- **epistemic · TEST** — **Movement:** assert the accounting identities (`held = Σreleases` per task; global conservation) after **random approve/reject/double-click/retry/crash** sequences. **WHY:** the way to *prove* exactly-once + no-over-release + completeness — far stronger than hand-written assertions; this IS how you trust the scariest code. **Priority HIGH · Confidence HIGH.**

### R7 — Conservation as a derived query
- **teleological · DEEPEN** — **Movement:** `hold_remaining = task_hold − Σ(releases)`, computed from the ledger (reuse the `balance()` derivation), no stored field. **WHY:** auditable/reconstructable; part of R3. **Priority MED · Confidence HIGH.**

### R8 — The points pilot
- **epistemic · TEST** — **Movement:** flip `SETTLEMENT_BACKEND=points`; run post→fund→jump→operator-approve→settle→notify end-to-end. **WHY:** the M1 proof-of-life (after the engine + funding). **Priority MED · Confidence HIGH.** Depth-link: money-loop R8/S6.

### R9 — The OUTBOX seam *(crypto graduation)*
- **teleological · INVESTIGATE-FRONTIER** — **Movement:** settle writes PENDING intent; a separate sender does `backend.send()`→COMPLETED+tx_ref. **WHY:** decouples the txn-ledger from the non-txn crypto send (`status`/`tx_ref` already exist → half-built). **Priority LOW** — at launch write COMPLETED directly; this lands with the TON rail.

### R10 — The automated SWEEP *(scale/robustness graduation)*
- **teleological · INVESTIGATE-FRONTIER** — **Movement:** a periodic job settles terminal-but-unsettled jumps + retries PENDING sends. **WHY:** automates completeness + crash-recovery (safe because idempotent). **Priority LOW** — at launch a manual/cron reconciliation suffices; the unique-key (R2) is what makes it safe.

### R11 — The SUBMITTED-never-verified timeout policy
- **epistemic · REFRAME** — **Movement:** decide what happens to a submitted jump the operator never rules (auto-refund? auto-pay after N days? — note auto-release was killed as a launch default). **WHY:** a completeness edge; deferred. **Priority LOW.**

---

## Excluded (candidate-concepts considered, not routes)

| Candidate | Reason |
|---|---|
| The verdict / criterion | Stubbed (operator button); the proof-verdict inquiry's concern — the real verdict replaces the stub later (R5). |
| The crypto SEND / TON rail | The send is a no-op on points; the rail is deferred (R9 is the seam). |
| Claw-back / reversal | Deferred; DISPUTED is the hook (R5 holds; no settlement until resolved). |

---

## Telemetry

- Mode: root / project-space (breadth) · entry: fresh
- Identities: 11 · teleological: 7 · epistemic: 4 (R1 PURSUE-SEED, R6/R8 TEST, R11 REFRAME) · high-priority: 6
- Individuations: R1 (commission decision) split as its own route — the build-prerequisite USER decision, distinct from R3 (which consumes it); R6 (double-entry test) split from R3 — the TEST of correctness is distinct from building it (and is itself a must-build-now); R9 (outbox) + R10 (sweep) kept distinct as the two deferred crypto/scale graduations. Lean-to-split honored.
- Cross-inquiry depth-links: R4 → money-loop R4/S2 (funding); R5 → proof-verdict (the real verdict); R8 → money-loop R8/S6 (the pilot).
- Stale: none (fresh). Convergence: reached. Frontier flags: R9/R10/R11 = the deferred crypto/scale/edge frontiers.
- Failure modes checked: Over-merge (R1/R3/R6 kept distinct); Wrong-grain (identities); Goal-loss (every route biased to the settlement-engine goal); Selection-creep (no winner — R1 is listed as a decision to make, not made here); Process-coupling (no control-flow).
- **Self-assessment: PROCEED** — the onward build-field is typed, ordered (R1 decision → R2 schema ∥ R4 funding → R3 release → R5 triggers → R6 test → R8 pilot), with the crypto/scale graduations (R9/R10) correctly deferred.
