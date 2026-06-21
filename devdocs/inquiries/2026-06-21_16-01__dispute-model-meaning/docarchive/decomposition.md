# Decomposition — Dispute model (R6), the meaning layer

## User Input

Consume sensemaking.md + surfacing.md. MEANING layer — decompose the conceptual structure of the stabilized dispute meaning model (NOT the build). Candidate pieces P1–P8; surface the hidden coupling (P2 router = spine; P6 jumper-debt ↔ the no-debt ledger; P4/P5/P6 the REVERSE cluster; P8 ↔ the settled exactly-once mechanics; P1 presupposed by all); distinguish SETTLED meaning vs OPEN policy-leaves; order foundational→derived. [Full guidance in the invocation.]

---

## 1. Coupling Map

**Elements:** the claim-essence · the money-state router · the DEFLECT regime · the REVERSE regime · the cell grid · the jumper-debt edge · the lifecycle · the invariant-placement · (external substrate) the no-debt ledger, the settled settlement engine, the built auto_release/release_jump/close_out, the solvency reserve.

```
                      ┌─────────────────────────────────────────────┐
                      │  P1  ESSENCE — a jump-attached CLAIM of      │  (presupposed by ALL)
                      │      wrong-outcome + a requested correction  │
                      └───────────────────┬─────────────────────────┘
                                          │ a claim to route
                                          ▼
                      ┌─────────────────────────────────────────────┐
                      │  P2  MONEY-STATE ROUTER (held vs paid)       │  ← the SPINE
                      │      = the dispute's hardness lives HERE     │
                      └──────────┬───────────────────────┬──────────┘
                       held →    │                       │  ← paid
                                 ▼                       ▼
                  ┌──────────────────────┐    ┌────────────────────────────────────┐
                  │ P3  DEFLECT regime    │    │ P4  REVERSE regime (the hard core) │
                  │  = a re-verdict;      │    │  compensating dispute_id event;    │
                  │  reuses release_jump/ │    │  the settled DISPUTE pair+system-U │
                  │  close_out (built)    │    └──────┬──────────────┬──────────────┘
                  └──────────┬───────────┘           │ STRONG       │ STRONG
                             │ reuse                  ▼              ▼
                    auto_release/release_jump   ┌──────────┐  ┌──────────────────┐
                    /close_out (BUILT)          │ P5 CELLS │◄─┤ P6 JUMPER-DEBT   │
                                                │ benef ×  │  │ cap-at-balance;  │
                                                │ loss-bearer│ │ ↔ no-debt LEDGER │
                                                │ valid set│  │ → system backstop│
                                                └──────────┘  └──────────────────┘
   P7 LIFECYCLE (open→resolved/rejected; side-object on the jump; window ↔ P2)  ── spans P1..P4
   P8 INVARIANT-PLACEMENT (1 settlement + N dispute events; never-an-edit; solvency) ── constraint over P3/P4
```

**Coupling gradient read:**
- **P1 (essence) is presupposed by ALL** — P2 routes a *claim*, P5 moves money for a *claim*, P7 is the *claim's* lifecycle. Foundational. Its jump-vs-task grain couples (weakly) to the vestigial `TaskStatus.DISPUTED` (reconcile as a derived rollup). No upstream dependency → foundational.
- **P2 (money-state router) is the SPINE (load-bearing).** P3 and P4 EXIST ONLY because P2 splits by money-state; P5/P6 change *meaning by regime* (in DEFLECT there's no clawback, so the cells/jumper-debt barely apply — they bite only in REVERSE). Drop P2 → the model collapses to the under-specified "one transfer." Strong one-to-many hub.
- **P4 + P5 + P6 are the tightly-coupled REVERSE CLUSTER** (the genuinely hard core):
  - P4 couples OUT to the **settled structural mechanics** (the `DISPUTE_*` pair + system-User) — a constraint, not a re-decision.
  - P6 (jumper-debt) is STRONGLY coupled to the **no-negative-balance LEDGER reality** (a coupling to CODE), to **P5** (it's the `loss-bearer=jumper` cell's edge), and to **P4** (only paid-then-spent money creates the empty-jumper case). Its cap-at-balance resolution has a consequence that loops back into P5+P4: **for already-spent money the only fully-fundable loss-bearer is the system.**
- **P3 (DEFLECT) couples to the BUILT `auto_release`/`release_jump`/`close_out`** — it REUSES them. The "dispute ≈ re-verdict" collapse means P3 may not need a `Dispute` object at all; the object lives in P4.
- **P8 (invariant-placement) couples to the SETTLED settlement engine** (`Settlement(jump_id)` + anti-god-mode) — a constraint: a dispute MUST be a separate `dispute_id` event, never a re-settlement. Cross-cuts P3/P4.
- **P7 (lifecycle) is mostly independent** (the claim's open→resolved/rejected states), EXCEPT the *window* couples to the regime (P2) + the unbuilt withdrawal.

**Boundaries (cut at low coupling):** P1 | P2 | P3 | P7 | P8 are clean cuts. The one place NOT to cut is INSIDE the **REVERSE cluster (P4+P5+P6)** — the cells, the jumper-debt edge, and the reversal mechanics interlock around "moving already-paid money" and reasoning about one without the others loses the system-backstop consequence.

---

## 2. Question Tree (pieces as meaning-questions + verification criteria)

### P1 — ESSENCE (foundational): *What IS a dispute, and what is it attached to?*
- [ ] a dispute = a **jump-attached claim that the outcome was wrong + a requested money correction** (not primarily "a transfer").
- [ ] the attachment grain is the **jump** (the unit that settles / is ruled / can be wrong); `TaskStatus.DISPUTED` = a derived rollup ("≥1 disputed jump"), not the home.
- [ ] **fault ⟂ funding** — who erred is distinct from who bears the loss (the operator chooses the loss-bearer by policy).
- [ ] verification: every downstream piece (router, cells, lifecycle) operates on "a claim about one jump."

### P2 — MONEY-STATE ROUTER (the spine): *What determines how a dispute is resolved?*
- [ ] the resolution mechanism is selected by the **money-state** (held vs paid), NOT by operator intent.
- [ ] the money-state is a **derived fact** (is the jump's share still in the undrawn hold, or drawn by a PAYOUT settlement?).
- [ ] the operator does NOT pre-classify; the system routes.
- [ ] verification: removing the router collapses the model to "one undifferentiated transfer" (the under-specified original) → the router is load-bearing.

### P3 — DEFLECT regime: *What does resolving a dispute mean when the money is still HELD?*
- [ ] steer the undrawn hold the other way — pay the jumper (`release_jump`) or refund the launcher (`close_out`/`REFUND`).
- [ ] no clawback, no system account, no `DISPUTE_*` types.
- [ ] recognized as **≈ a re-verdict**: the cleanest meaning re-rules the held jump; a full `Dispute` object is NOT strictly required here.
- [ ] verification: a held-jump dispute reuses the built release/refund machinery with no new money path.

### P4 — REVERSE regime (the hard core): *What does resolving mean when the money is already PAID?*
- [ ] a **compensating counter-event** (the structurally-settled balanced `DISPUTE_DEBIT/CREDIT` pair + the system-User), because the hold is gone.
- [ ] keyed by `dispute_id` (a separate event), NOT a re-settlement of the jump.
- [ ] consequence (couples to P5/P6): for already-spent money the only fully-fundable loss-bearer is the **system**.
- [ ] verification: a paid-jump dispute moves money via a balanced pair that nets zero, leaving the original settlement intact.

### P5 — CELL GRID: *What do loss-bearer × beneficiary mean, and which cells are valid?*
- [ ] meaning = (**beneficiary** = who is made whole) × (**loss-bearer** = who funds the make-whole).
- [ ] valid set = {system→jumper, system→launcher, jumper→launcher, launcher→jumper}; self→self excluded (no make-whole).
- [ ] (OPEN leaf) AMOUNT — full share vs partial (lean full at launch).
- [ ] verification: every valid cell names a distinct (funder, recipient) with funder ≠ recipient.

### P6 — JUMPER-DEBT: *What does "the jumper bears the loss" mean when the balance is empty?*
- [ ] grounded in the no-negative-balance LEDGER reality (no debt concept).
- [ ] resolution: **cap-at-balance** (claw what's there; the **system backstops** the rest) — keeps the no-negative-balance invariant.
- [ ] (OPEN leaf) cap-at-balance vs allow-debt (allow-debt needs a new ledger primitive — deferred).
- [ ] verification: a clawback never drives a balance below zero; the shortfall routes to the system.

### P7 — LIFECYCLE: *What is a dispute as an object over time?*
- [ ] a **side-object on the (usually terminal) jump**: states open → resolved (the chosen transfer) | rejected (no money moves).
- [ ] an already-settled jump CAN be disputed (the REVERSE regime's whole point).
- [ ] (OPEN leaves) who-opens (lean operator-only at launch) · the window (bounded; couples to the regime + the unbuilt withdrawal).
- [ ] verification: the dispute's states are independent of the jump's terminal status (a VERIFIED+PAID jump can carry an open dispute).

### P8 — INVARIANT-PLACEMENT: *How does a dispute sit on exactly-once + anti-god-mode + solvency?*
- [ ] a jump = **1 settlement (`jump_id`) + N dispute counter-events (`dispute_id`)** — exactly-once ⟂ reversible by key-separation.
- [ ] the original settlement is **never edited** (anti-god-mode); the dispute appends.
- [ ] (OPEN leaf) solvency — a system-absorbed loss draws the reserve; **surface-not-floor** (lean) vs a hard insolvency floor.
- [ ] verification: after any dispute, the original `Settlement` row is unchanged and balances still sum correctly (the pair nets zero).

---

## 3. Interface Map

| Source → Target | What flows | Direction | Strength |
|---|---|---|---|
| P1 → P2/P5/P7 | "a claim about one jump" (the object everything operates on) | one-way | strong (presupposition) |
| P2 → P3/P4 | the regime selection (held → DEFLECT / paid → REVERSE) | one-way | strong (the split) |
| P3 → built release/close_out | reuse (no new path) | one-way | moderate (to BUILT code) |
| P4 → settled DISPUTE mechanics | the compensating pair + system-User (constraint) | one-way | strong (to SETTLED structure) |
| P4 ↔ P5 ↔ P6 | the REVERSE cluster — cells + jumper-debt + the system-backstop consequence | bidirectional | **strong (don't cut)** |
| P6 → no-debt LEDGER | cap-at-balance (a coupling to code, not a choice) | one-way (constraint) | strong |
| P7 → P2 | the window couples to the regime + the unbuilt withdrawal | one-way | weak |
| P8 ↔ P3/P4 | exactly-once + never-an-edit (constraint over both regimes) | cross-cutting | constraint |

**Assumptions-not-data check (hidden coupling):**
- P5/P6 ASSUME the REVERSE regime (P4) — in DEFLECT there's no clawback, so "loss-bearer" and "jumper-debt" barely apply. If a reader applies the cells uniformly across both regimes, they'll over-complicate DEFLECT. (Mitigation: the cells/jumper-debt are REVERSE-regime concepts; DEFLECT just steers the hold.)
- P6 ASSUMES the ledger cannot hold a negative balance — TRUE today, and that truth is exactly why cap-at-balance is forced (not chosen).
- P8 ASSUMES the settlement is a separate key from the dispute — TRUE (the structural finding's `dispute_id`); if a future build keyed disputes by `jump_id` it would collide with `Settlement(jump_id)` and break exactly-once.

---

## 4. Dependency Order

```
FOUNDATION:  P1 (essence)  +  P2 (money-state router)     ← P1 = the object; P2 = the spine; no upstream dep
                │                    │
                │          ┌─────────┴──────────┐
                │     held │                    │ paid
                ▼          ▼                    ▼
            P7 (lifecycle) P3 (DEFLECT)      P4 (REVERSE) ───┐  the hard core
            the claim's    = a re-verdict;   compensating    │
            states         reuses BUILT      dispute_id event│
                           release/close_out                 ▼
                                              ┌──── P5 (cells) ↔ P6 (jumper-debt) ────┐
                                              │ who-funds×who-receives; cap-at-balance │  ← REVERSE cluster
                                              │ → system is the backstop loss-bearer   │     (don't cut apart)
                                              └────────────────────────────────────────┘

CROSS-CUTTING CONSTRAINT: P8 (1 settlement + N dispute events; never-an-edit; solvency) — over P3/P4.

OPEN policy-leaves sit INSIDE their piece, gate nothing structural:
  who-opens (P7) · window (P7, ↔P2) · full-vs-partial amount (P5) · cap-vs-debt (P6) · insolvency-floor (P8).
```

- **P1 + P2 strictly first** (the object + the spine; everything routes through them).
- **P3 is the cheapest derived piece** (it reuses built machinery; ≈ a re-verdict) → the model's "free" half.
- **P4/P5/P6 are the REVERSE cluster** — the genuinely hard, tightly-coupled core; reason about them together.
- **P7 derives from P1** (the claim's lifecycle), mostly independent.
- **P8 is a constraint** inherited from the settled mechanics, applied across both regimes.

---

## 5. Self-Evaluation

| Dimension | Check | Verdict |
|---|---|---|
| **Independence** | Each piece answerable without reading siblings, except via interfaces? | **PASS** — P1/P2/P3/P7/P8 are independent given their interfaces; P5/P6 are deliberately a cluster with P4 (captured, not hidden). |
| **Completeness** | Do pieces cover the whole dispute meaning? | **PASS** — essence (P1) + router (P2) + both regimes (P3/P4) + cells (P5) + the debt edge (P6) + lifecycle (P7) + invariant-placement (P8) cover SV6 + the 5 policy leaves. |
| **Reassembly** | Pieces + interfaces = the dispute meaning model? | **PASS** — a claim (P1) routed by money-state (P2) into a re-verdict (P3) or a compensating event (P4) with cells (P5)/debt-cap (P6), as a lifecycle'd side-object (P7), on the invariants (P8) → the SV6 model. |
| **Tractability** | Each piece a single focused pass? | **PASS** with a flag — the REVERSE cluster (P4+P5+P6) is the heaviest; it's atomic-by-necessity (the system-backstop consequence links them), so it's a larger single pass, not a sub-decomposition. |
| **Interface clarity** | All cross-piece flows explicit, no hidden deps? | **PASS** — the assumptions-not-data check pinned the 3 hidden assumptions (cells-are-REVERSE-only; no-debt-forces-cap; dispute_id≠jump_id). |
| **Balance** | Complexity roughly proportional? | **FLAG** — the REVERSE cluster (P4+P5+P6) is ~50% of the model's subtlety; P3/P7 are light (P3 reuses built code; P7 is mostly flags). The imbalance is INHERENT (reversing paid money is the hard part) — flagged so the critique/build budget it accordingly, exactly as the structural finding's dispute-is-40%-of-risk flag predicted. |
| **Confidence** | Top-down + bottom-up agree on boundaries? | **PASS** — atoms (the claim, the held/paid state, each regime's mechanism, each cell, the cap rule, each lifecycle state, the key-separation) group into P1–P8 the same way both directions; the only "don't cut" (inside the REVERSE cluster) is explicit. |

**Determination-mechanism check:** the load-bearing runtime determination is "which regime?" — P2 (the money-state router) IS the determination-mechanism piece (not presupposed): it specifies that the regime is read from the derived money-state, not the operator. PASS.

**Headline for downstream (innovation/critique):** P2 (the money-state router) is the spine — the dispute's hardness lives in the money-state, not the operator's choice. The REVERSE cluster (P4+P5+P6) is the hard core, and its load-bearing consequence is **"for already-spent money the only fully-fundable loss-bearer is the system"** (cap-at-balance + the no-debt ledger force it). The settled structure is the essence + router + regime mechanics + cell semantics + cap-at-balance + invariant-placement; the 5 policy-leaves sit inside their pieces and gate nothing structural.
