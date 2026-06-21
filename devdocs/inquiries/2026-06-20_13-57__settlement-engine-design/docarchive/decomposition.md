# Decomposition — Settlement Engine Build

## User Input

```
_branch.md + sensemaking.md + surfacing.md. Decompose the settlement-engine BUILD (SV6): SCHEMA (per-jump unique key + REFUND type) → RELEASE op (settle(jump): row-lock, idempotent, conservation-checked, one txn, backend.send) → COMMISSION policy (USER) → TRIGGER wiring (every path) → FUNDING/HOLD precondition. Make the schema the clean foundation; surface the hidden coupling (P2's conservation assumes funding recorded the hold); show settled (record_payment+backend) vs new (schema+release+triggers) vs user-decision (commission).
```

**Whole being decomposed:** *the build of the settlement engine.* Sensemaking clarified it (SV6: the DB enforces exactly-once; 3 invariants).

---

## 1. Coupling Map

Five clusters; the dominant structure is **a DB-level guarantee (schema) under one release operation, fed by a policy, a trigger, and a hold**:

- **Cluster A — THE SCHEMA (the DB-enforced guarantee):** a **per-jump unique settlement key** (a constraint the DB refuses to double-insert) + a **`REFUND` (+1) type** (enum + SIGN map). One migration. Tightly coupled (both are schema changes the release relies on).
- **Cluster B — THE RELEASE OPERATION (the core):** `settle(jump | closure)` — under a **row-lock**, **idempotent** (the unique key), **conservation-checked** (Σreleases ≤ hold), write the rows (PAYOUT+COMMISSION or REFUND) + the key in **one transaction**, call `backend.send()`. Consumes A.
- **Cluster C — THE COMMISSION POLICY (the USER decision):** the rate + the split (net = you_earn − commission; the platform's cut). A pluggable policy B applies.
- **Cluster D — THE TRIGGER WIRING (completeness):** the resolution events → `settle` calls — VERIFIED→pay; REJECTED/FORFEITED/submission-expiry/unfilled-slots→refund; CANCELLED→refund-all; DISPUTED→hold; **a stub operator approve/reject button at launch.** Calls B.
- **Cluster E — THE FUNDING/HOLD (the precondition, build item #2):** the **ESCROW_HOLD** settlement releases. Settlement reads/draws it.

**Boundaries:**
- **A│B — the unique-key + REFUND-type** (A provides the DB primitives; B uses them). The clean foundation seam.
- B│C — the **commission rate/split** (C is a pluggable policy; B applies it). Clean.
- B│D — the **`settle()` call** (D triggers it on events). Clean.
- B│E — the **hold** (E creates it; B releases against it). The conservation interface.

---

## 2. Question Tree (pieces + verification criteria)

**P1 — The schema (THE DB GUARANTEE): "What schema makes exactly-once + refunds enforceable?"** *(new — a migration)*
- ✔ a **per-jump unique settlement key** (a column / unique index so the DB **rejects a 2nd settlement** of the same jump); a **`REFUND` (+1) type** added to `PaymentType` + the `_SIGN` map; one migration. *The determination "has this jump settled?" is answered by the DB, not Python.*

**P2 — The release operation (THE CORE): "How does `settle()` release the right share, exactly once, atomically?"** *(new — the highest-correctness code)*
- ✔ under a **row-lock** (`with_for_update` on the task/jump); **idempotent** (insert the unique key — a duplicate is a no-op); **conservation-checked** (Σreleases + this ≤ the hold, computed from the ledger); writes PAYOUT+COMMISSION (approve) or REFUND (refund) **in one transaction**; calls `backend.send()` (no-op on points). The key is **per-jump → pay OR refund, never both.**

**P3 — The commission policy (THE USER DECISION): "How much does the platform take, and how does the split land?"** *(USER)*
- ✔ a **configurable rate**; the recommended **off-the-top** split (net = you_earn − commission; the platform's cut recorded); the invariant **held-per-jump = net + commission** holds for any model. *(On-top is the alternative — the user's call.)*

**P4 — The trigger wiring (COMPLETENESS): "What events call `settle`, so every path settles?"** *(new)*
- ✔ VERIFIED→pay; REJECTED/FORFEITED/submission-deadline-expiry/unfilled-slots-at-close→refund; CANCELLED→refund-remaining; DISPUTED→hold; **a stub operator approve/reject button** drives it at launch (no gateway/criterion). **No terminal state strands money.**

**P5 — The funding/hold (THE PRECONDITION, build item #2): "How is the budget held so settlement has something to release?"** *(sibling build)*
- ✔ an **ESCROW_HOLD** on the Launcher for the budget (num_jumpers × you_earn, ± commission per the policy); reversible; settlement releases against it.

---

## 3. Interface Map

| Source → Target | What flows | Direction | Note |
|---|---|---|---|
| P1 → P2 | the **unique-key + REFUND-type** | one-way | A│B — the DB-guarantee foundation |
| P3 → P2 | the **commission rate/split** | one-way | a pluggable policy |
| P4 → P2 | the **`settle()` trigger** (the event + outcome) | one-way | every path calls it |
| P5 → P2 | the **hold** (the amount available to release) | one-way | the conservation source |
| **P5 ↔ P2** | the **hold-accounting** (an *assumption*) | shared | **HIDDEN-COUPLING RISK:** P2's conservation check (Σreleases ≤ hold) **assumes funding recorded the hold correctly** (the ESCROW_HOLD exists + equals the budget). If funding under/over-holds, settlement's conservation is silently wrong. P2 and P5 **share the hold-accounting invariant** — build/test them against the *same* `held = Σreleases` identity. Surfaced. |

---

## 4. Dependency Order (settled vs new vs user-decision)

```
SETTLED (the spine, built):  record_payment · the SIGN map · the backend seam · the per-request transaction discipline

PRECONDITIONS (parallel):
  P1 schema (unique key + REFUND type)        P5 funding/hold (ESCROW_HOLD)     P3 commission (USER decision — a config value)
        │                                            │                                │
        └──────────────┬─────────────────────────────┴────────────────────────────────┘
                       ▼
THE CORE:
  P2 settle(jump | closure)  — row-lock · idempotent(unique key) · conservation(≤ hold) · one txn · backend.send
                       │
                       ▼
COMPLETENESS:
  P4 trigger wiring  — VERIFIED→pay / REJECTED|FORFEITED|expire|unfilled→refund / cancel→refund-all / dispute→hold
                       (driven by a STUB operator approve/reject button at launch)
```

- **P1 (schema) + P5 (funding) + P3 (commission decision) are the preconditions** — mostly parallel. P1 is a migration; P5 is build item #2 (the sibling); P3 is a config value the user picks.
- **P2 (the release operation) is the core** — depends on all three preconditions; it is the highest-correctness piece.
- **P4 (trigger wiring) is last** — it calls P2 once P2 exists; at launch a **stub operator button** is the trigger (no gateway/criterion).
- **The settled spine** (`record_payment` + backend + transaction discipline) is *reused*, not rebuilt.

**Settled vs new vs user, in one line:** the **spine is built**; the **new work is P1 schema + P2 release + P4 triggers** (+ P5 funding, the sibling); the **one user decision is P3 commission.**

---

## 5. Self-Evaluation

| Dimension | Verdict | Evidence |
|---|---|---|
| **Independence** | PASS | P1 (schema), P2 (release), P3 (policy), P4 (triggers), P5 (hold) each designable/buildable alone; cross-piece needs are explicit interfaces (unique-key, rate, settle-call, hold). |
| **Completeness** | PASS | Covers SV6: exactly-once+atomicity = P1+P2; conservation = P2+P5; completeness = P4; commission = P3; the hold = P5. |
| **Reassembly** | PASS | P1+P5+P3 → P2 → P4 = the engine settles every terminal path exactly once. **Determination-mechanism check:** the runtime determination is "has this jump already settled?" — **P1's unique key answers it (the DB)**, not a presupposed check. |
| **Tractability** | PASS | Each piece is a focused build; P2 (the release) is the densest and correctly isolated as the high-correctness core. |
| **Interface clarity** | PASS (1 flagged risk) | All flows explicit; the **P5↔P2 hold-accounting** assumption is the one hidden risk, surfaced (build/test against the same conservation identity). |
| **Balance** | PASS | Weight concentrates in P2 (the core) + P1 (the guarantee); P3 is a decision, P4 wiring, P5 a sibling. Proportioned. |
| **Confidence** | HIGH | Top-down clusters (schema/release/policy/triggers/hold) agree with bottom-up atoms (the unique key, the row-lock, record_payment, the jump/task states, the ESCROW_HOLD) and with SV6. |

**Failure modes checked:** Wrong-boundaries (cut at the A│B DB-guarantee seam + the B│E hold seam — genuine low-coupling); Hidden-coupling (the P5↔P2 hold-accounting surfaced — the key risk); Missing-pieces (the funding precondition P5 + the trigger-completeness P4 both included, not assumed); Ignoring-dependencies (the precondition→core→completeness order is the deliverable, with the stub-trigger noted).
