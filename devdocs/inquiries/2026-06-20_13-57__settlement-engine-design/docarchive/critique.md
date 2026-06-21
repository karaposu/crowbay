# Critique — Settlement Engine

## User Input

```
_branch.md + all prior outputs. Evaluate the engine design: the 3 invariants (exactly-once via per-jump unique key + row-lock; conservation = derived query; completeness = enumerated triggers); the self-healing architecture (Settlement record, outbox, sweep, double-entry test oracle); the commission USER decision. Stress-test: is "the DB enforces exactly-once" actually right (order/atomicity)? is the outbox+sweep over-engineered for a points launch? Ground in the code.
```

---

## (a) Dimensions + Weights

| Dim | What it asks | Weight |
|---|---|---|
| **D1 — Grounding** (external-anchor) | Matches the actual ledger/Payment/backend code? | CRITICAL |
| **D2 — Money-correctness** | Do the invariants actually hold — esp. the exactly-once order/atomicity? | CRITICAL |
| **D3 — Completeness** | Is no money stranded across all paths? | CRITICAL |
| **D4 — Right-sized** | Is the outbox + sweep over-engineered for a points/stub launch? | HIGH |
| **D5 — Frame-premise: "DB enforces exactly-once"** | Is the unique-constraint actually sufficient, in what order? | CRITICAL |

**Frame-premise test (D5).** Premises: **FP-a** the unique constraint makes settle idempotent; **FP-b** conservation-as-query is race-safe; **FP-c** completeness via enumeration. FP-a is prosecuted below (it has an order subtlety).

---

## (b) Fitness Landscape

- **Viable:** a per-jump unique key + an atomic release (key + payout in one transaction) + a conservation check under the lock + enumerated triggers + a double-entry test — right-sized to points-launch, with crypto seams kept light.
- **Dead:** writing the payout *before* the idempotency key (a race pays then fails the key); a conservation check *outside* the lock (two settles both pass); building the full outbox/sweep infra for a no-op points send.
- **Boundary:** the outbox + sweep (correct at crypto/scale, premature machinery at launch); the Settlement table (clean) vs a unique index (lighter).

## (c) Candidate Verdicts

### CANDIDATE 1 — "the DB enforces exactly-once" (the core, FP-a)
**Prosecution (D5 — the order subtlety):** a unique constraint only helps if the **key is inserted in the same transaction as the payout** — and a duplicate must fail *before* the money is considered moved. If settle writes the PAYOUT row, *then* tries to insert the key, a concurrent duplicate could write a second payout before either key-insert fails. The guarantee isn't "there's a unique key" — it's "**the unique-key insert and the payout are one atomic transaction**, so a duplicate settle fails the key → the whole transaction (including the payout) rolls back."
**Defense:** that's exactly the design intent (one transaction; the request boundary commits); the row-lock additionally serializes concurrent attempts.
**Collision:** **SURVIVE + REFINE.** The guarantee is **the unique key + the payout in ONE atomic transaction** (a duplicate → the key insert fails → the payout rolls back), plus the **row-lock** for concurrency. State the *atomicity-of-key-and-payout* explicitly — it's the load-bearing detail, not "a unique key exists."

### CANDIDATE 2 — conservation = a derived query under the lock (C2, FP-b)
**Prosecution:** computing `Σreleases` per task on each settle is a query, and if the check is *outside* the lock, two concurrent settles could both read "hold-remaining ok" and both release → over-pay.
**Defense:** the design puts the check **under the same row-lock** as the write — so concurrent settles serialize, and the second sees the first's release.
**Collision:** **SURVIVE (caveat).** Correct, but the **conservation check and the release write must be inside the same lock** (the lock covers read-check-write). Reusing the `balance()` derivation is sound; the lock-scope is the load-bearing detail. (At scale the per-task query is O(releases) — fine for launch; an index/aggregate later.)

### CANDIDATE 3 — the outbox (PENDING intent + async sender) (C4)
**Prosecution (D4):** for a **points** launch the send is a **no-op** — so PENDING→COMPLETED is instant and the whole outbox (intent rows, a sender process, retries) is **machinery for a problem that doesn't exist yet.**
**Defense:** `status` + `tx_ref` already exist, so the seam is half-built, and crypto *will* need it.
**Collision:** **REFINE → crypto graduation.** At launch, **settle writes COMPLETED rows directly** (points: the ledger row *is* the settlement). Keep the **send abstracted** (the backend already does — `backend.send()`), which *is* the seam. **Do not build the PENDING-intent + sender machinery now** — it's the TON-rail graduation. The cheap seam = the existing `backend.send()` call + the existing `status`/`tx_ref` columns; that's enough.

### CANDIDATE 4 — the reconciliation sweep (C3)
**Prosecution (D4):** a periodic sweep for crash-recovery + forgotten-triggers is robustness infra; at a capped launch with a stub operator button, a crash is **operator-recoverable** (the jump stays SUBMITTED; the operator re-clicks — made safe by the unique key) and forgotten-triggers are few.
**Defense:** completeness (no stranded money) is a real invariant.
**Collision:** **REFINE → the unique-key is the must; the automated sweep is the seam.** The **idempotent retry** (enabled by the unique key) is the must-build-now correctness property — it makes "re-click after a crash" safe. The **automated sweep** is deferred (a cron/manual reconciliation at launch; automated at scale). So completeness at launch = enumerated triggers + operator-recoverable idempotent retry; the sweep automates it later.

### CANDIDATE 5 — double-entry as the test oracle (C5)
**Prosecution:** none material — it's the right way to test money.
**Collision:** **SURVIVE (HIGH) — must-build-now.** The money-correctness suite asserts the **accounting identities** (`held = Σreleases` per task; global conservation) after random approve/reject/double-click/retry sequences. This is how you *prove* exactly-once + no-over-release + completeness — far stronger than hand-written assertions.

### CANDIDATE 6 — the commission USER decision (the meaning gap)
**Prosecution:** is it deferrable?
**Collision:** **SURVIVE — but it's a build-time PREREQUISITE, not a deferral.** The release's payout math (net = you_earn − commission) depends on it, so the **commission model + rate must be settled with the user *before* coding the release (P2).** Recommend off-the-top + a configurable rate; flag on-top as the alternative.

---

## (d) Coverage Map

| Region | Status |
|---|---|
| Exactly-once (unique key + atomic txn + lock) | SURVIVE + REFINE (atomicity-of-key-and-payout is the load-bearing detail) |
| Conservation (derived query under lock) | SURVIVE (caveat: check+write in the same lock) |
| Outbox | REFINE → crypto graduation (write COMPLETED directly at launch; keep send abstracted) |
| Sweep | REFINE → the unique-key is the must; automated sweep deferred |
| Double-entry test oracle | SURVIVE (HIGH) — must-build-now |
| Commission | SURVIVE — a build-time prerequisite (settle with the user first) |

## (e) Signal — TERMINATE with the design + corrections

**Clean SURVIVE:** the **money-conservation core** — a **per-jump unique settlement key inserted atomically with the payout** (a duplicate → rolls back → no double-pay), under a **row-lock**, **conservation-checked in the same lock**, settling **every enumerated terminal path** — proven by a **double-entry test oracle**.

**The must-build-now (right-sized for the points launch):**
1. **The exactly-once anchor:** a per-jump unique key (a `Settlement` row or a unique index) inserted **in the same transaction as the payout**; the row-lock for concurrency.
2. **The release** writes **COMPLETED** PAYOUT+COMMISSION (approve) or REFUND (refund) directly (points: the send is a no-op); **keep `backend.send()` abstracted** (the crypto seam — don't build the outbox now).
3. **Conservation** as a derived query, **checked under the lock**.
4. **Enumerated triggers** for every terminal path; a crash is **operator-recoverable via idempotent re-click** (the automated sweep is deferred).
5. **The double-entry test oracle** — assert the accounting identities under random op sequences.

**The one thing to settle with the user first:** the **commission model** (off-the-top + rate, recommended) — the release math depends on it.

## Convergence Telemetry

- **Dimension coverage:** 5; D2/D4/D5 (critical) each discriminated.
- **Adversarial strength:** STRONG — FP-a prosecuted to the atomicity-of-key-and-payout detail (the real exactly-once mechanism); the outbox + sweep right-sized to crypto/scale graduations (not launch machinery); the conservation lock-scope + the commission-prerequisite surfaced.
- **External-anchor:** SATISFIED — cites `record_payment` (doesn't commit), `balance()`, `backend.send()`, `status`/`tx_ref`, the jump/task states. Not quarantined.
- **Landscape stability:** STABLE — one clean SURVIVE (the conservation core) + the architecture right-sized on outbox/sweep.
- **Failure modes checked:** Rubber-Stamping (avoided — outbox + sweep REFINED to graduations); Nitpicking (avoided — the core survives strongly); Inherited-Frame Preservation (caught — "a unique key = exactly-once" sharpened to "atomic key+payout"); Wrong-Dimensions (D4 right-size + D5 frame-premise added).
- **Verdict: PROCEED** — the engine's correctness core is sound and right-sized: exactly-once is the **atomic key+payout + row-lock**, conservation is a **locked derived query**, completeness is **enumerated triggers + idempotent re-click**, proven by a **double-entry test oracle**; the outbox + sweep are cheap crypto/scale seams (keep `backend.send()` abstracted, don't build the machinery now); and the **commission model is the one decision to settle with the user before coding the release.**
