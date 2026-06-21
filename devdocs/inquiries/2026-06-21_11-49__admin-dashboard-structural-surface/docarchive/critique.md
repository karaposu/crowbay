# Critique — Admin Dashboard structural surface

## User Input

Consume surfacing/sensemaking/decomposition/innovation. STRUCTURAL layer. Evaluate the load-bearing claims grounded in the REAL code + prior findings + solo-founder reality. Especially: (1) the capability model (gate not router); (2) the service-level gate + registry (M1) + seam-without-store (M4); (3) the _SIGN totality (M2) + dispute-as-compensating-settlement (M3) — the sharpest, where the model is most likely WRONG (the engine draws from a TASK hold; a dispute may pay system→jumper with no hold); (4) moderator-admission home; (5) right-sizedness. [Full guidance in the invocation.]

---

## (a) Dimensions (weighted)

| # | Dimension | Weight | Extracted from | Success = |
|---|---|---|---|---|
| D1 | **Money-invariant correctness** | CRITICAL | anti-god-mode (meaning) + conservation/_SIGN (settlement engine) | every money path stays a balanced ledger event; no built read silently breaks |
| D2 | **Coherence with built code** | CRITICAL | the built /admin + settlement engine + flat gate | extends, doesn't break, the shipped surface + engine |
| D3 | **Code-grounding (external anchor)** | CRITICAL | the user's "check relevant codes first" | claims true against settlement.py / user.py / the gate sites verbatim |
| D4 | **Right-sizedness / elegance** | HIGH | solo-founder cold-start; minimum-sufficient | the NOW-floor is cheap; nothing premature for solo scale |
| D5 | **Completeness** | MED | the whole surface (gate+reads+actions+unbuilt) | covers the 3 parts + the open leaves |
| D6 | **Feasibility (no-migration floor)** | MED | the built code | the NOW-spine ships without a migration |

**Frame-premise test (inherited frame = the gate-capability model).** Load-bearing premises: (P-a) the unifying structure is the gate, not /admin; (P-b) a dispute can reuse the settlement engine; (P-c) roles eventually need a stored column. Each gets a what-if-wrong prosecution below (C1, C3, C2). **External-anchor:** D3 demands checking settlement.py's literal hold model, the non-route callers, and User-has-no-role — all checked firsthand.

## (b) Fitness Landscape

- **Viable:** the capability model (C1); M1 registry; M2 _SIGN assert; M4 seam (with caveat); re-homing (C2); admin_state column (C4); the NOW/FORWARD split.
- **Boundary (REFINE):** M3 dispute-as-settlement (oversimplifies the hold model — needs the two-reuse-levels correction); M4 (sound but must not oversell role-distinction-now).
- **Dead (already rejected by innovation; confirmed):** the /admin façade; per-task maker-checker-now; the merged worklist queue.
- **Unexplored:** the exact `Dispute`↔`Settlement` reference (does resolving a dispute on an already-PAID jump cite the original settlement_id?) — a build-time detail, flagged.

## (c) Candidate Verdicts

### C1 — The CAPABILITY model (the surface is a gate, not /admin) → **SURVIVE**
- **Prosecution (what-if-wrong on P-a):** this rationalizes the status quo — the actions ARE scattered today; calling that a virtue avoids the work of consolidating. A single `/admin` façade is more discoverable.
- **Defense:** two external-anchor facts decide it. (i) **Non-route callers exist:** `sweep_expired_tasks` and the clarifier operator fan-out (`clarifier_drafts.py:224`) invoke gated operations with NO HTTP route — a `/admin` router literally cannot express them; a gate-capability can. (ii) **Domain mutations have transaction homes:** verdict→`services.verdict`, faucet→`services.wallet`, extract→`services.verification`, each with the `get_db` commit boundary + tests; a façade re-calls them (duplication), it can't move them. The model CHANGES the gate (flat→role) and only KEEPS the location — so it is NOT status-quo (the duplicated gate is the thing it fixes).
- **Collision:** defense wins decisively on D3 (the non-route callers are code-fact). SURVIVE. **Caveat:** a thin `/admin` façade as a pure UI/OpenAPI presentation layer is fine later — preserved, not the model.

### C2 — Service-level gate + registry (M1) + seam-without-store (M4) → **SURVIVE (REFINE M4's framing)**
- **Prosecution (what-if-wrong on P-c):** premature RBAC — ~8 actions + a solo founder don't need a registry; a FastAPI `Depends` suffices; and M4 leaves TWO role systems (`OPERATOR_USER_IDS` + the `require_role` vocabulary) = confusion.
- **Defense:** service-level is FORCED, not chosen — the non-route callers (C1) can't be gated by a route `Depends`; the existing code ALREADY gates service-level at `clarifier_drafts.py:201`. The registry is a dict keyed by an enum, not a framework — and it's the cure for the ≥3-site duplicated check that EXISTS today (D2). M4 is the standard `role_of()` indirection: ship the seam now, swap the body for a `User.role` read at first-hire.
- **Collision:** SURVIVE on D2/D4/D6. But the "two role systems" objection has real merit for the INTERIM: `role_of()` over `OPERATOR_USER_IDS` is all-or-nothing (founder = all roles), so the THREE roles **cannot be distinguished until `User.role` exists**. At solo scale that's moot (the founder IS all roles), but the model must not oversell it. **REFINE M4:** state the interim precisely — *seam-present, role-distinction-deferred*. M4 ships the gate vocabulary + the single attach-point; functioning role SEPARATION (moderator≠operator≠admin enforced) needs the store (first-hire). That's the correct solo posture, but label it honestly.

### C3 — _SIGN totality (M2) + dispute-as-compensating-settlement (M3) → **M2 SURVIVE · M3 REFINE (the sharp one)**

**M2 (_SIGN totality invariant) → SURVIVE (clean).**
- Prosecution: a test that restates the obvious = theater.
- Defense (external anchor): NOT theater — `admin._money_positions` and `ledger.balance` LITERALLY sum over `_SIGN`; a `PaymentType` missing from `_SIGN` contributes 0 and silently corrupts every balance + the built R1 solvency reads. The settlement-engine finding NAMED this invariant ("every PaymentType in _SIGN"); M2 promotes named→enforced for a 3-line cost, caught at CI not in production. SURVIVE — the single cheapest, highest-value hardening in the inquiry.

**M3 (dispute = a compensating settlement inheriting the engine's guarantees) → REFINE.**
- **Prosecution (the killer, external-anchor / D1+D3):** the engine's conservation is **per-task-hold**, not global-transfer. `settle_jump` (settlement.py) draws `share` from a **TASK's** escrow `hold = share × num_jumpers`, checks `already + share > hold`, and is keyed exactly-once by `Settlement(jump_id UNIQUE)`. A dispute where the loss-bearer is the **system** pays `system → jumper` — there is **no task hold to draw from**, and it is **not a jump drawing a share**. So the claim "the dispute is a compensating settlement that inherits exactly-once + conservation" **oversimplifies**: it cannot route through `settle_jump`'s hold-draw + per-task `already+share>hold` check. Forcing it through would be wrong (a dispute isn't bounded by a task's hold); skipping the engine entirely would risk re-breaking conservation.
- **Defense:** the engine's DEEPER guarantee is GLOBAL conservation — the double-entry identity (money neither created nor destroyed), which the built reads already maintain. A **balanced `DISPUTE_DEBIT` + `DISPUTE_CREDIT` pair nets zero globally**, so global conservation holds regardless of any task hold. And the engine's reusable PATTERNS — an exactly-once UNIQUE key, the row-lock, append-only "a compensating event, never an edit" (anti-god-mode) — DO transfer, keyed by `dispute_id` instead of `jump_id`.
- **Collision → REFINE (precise correction):** split the reuse into TWO levels the model conflated:
  1. **REUSE (yes):** the ledger's double-entry + the engine's guarantee *patterns* — a `Dispute` keyed exactly-once by `dispute_id` (mirroring `Settlement(jump_id)`); the row-lock; append-only compensating rows; the balanced pair nets zero → global conservation.
  2. **DO NOT REUSE (the oversimplification):** `settle_jump`'s per-task-hold DRAW and its `already + share > hold` check. A dispute is an inter-account transfer (system/jumper/launcher), **not** a draw against a task's escrow hold. Disputes on *already-settled* money especially have no hold left (`close_out`/payout already drew it).
  - **Why this is load-bearing:** this is exactly where the plain build goes WRONG — a developer reading "dispute = a settlement" would either shove it through `settle_jump` (incorrect — no hold) or hand-roll a transfer that forgets the balanced pair (breaks conservation). The refined claim tells them: own exactly-once key, own (global) conservation via the balanced pair, reuse the row-lock + append-only discipline, do NOT touch the hold-draw.
  - **System-User confirmed load-bearing:** the `DISPUTE_DEBIT` counterparty must be a real account or "system absorbs" has no row and solvency can't see the loss → the reserved system User is REQUIRED for M3-refined (not optional), built WITH the dispute tuple.

### C4 — moderator-admission home (`Task.admin_state` vs launcher controls) → **SURVIVE**
- Prosecution: redundant with `accept_jumpers_manually`/`launcher_review`; a new column is bloat.
- Defense (external anchor): those are the LAUNCHER's participation controls over THEIR own task; `admin_state` is the PLATFORM/moderator's policy control — different agent, different axis (the two-axes from the roles finding). No collision (orthogonal: a launcher's manual-accept doesn't encode "a moderator flagged this task for policy review"). SURVIVE. Column-vs-`TaskFlag`-table preserved as a leaf.

### C5 — Right-sizedness of the whole surface → **SURVIVE (FLAG the build-order)**
- Prosecution: over-designed for a solo founder with no team + no disputes; even the seam+registry is premature — keep the flat gate until first-hire.
- Defense: the NOW-spine (M1 registry + M4 seam + re-home) is a dict + an indirection + a gate-swap — **no migration** — and it DISSOLVES the ≥3-site duplicated-gate debt that EXISTS today (pays for itself now, D4/D6). The user EXPLICITLY asked to make roles clear "before moving on" — the seam is requested. The dispute/admission BUILDS are correctly DEFERRED (no disputes/team yet).
- **Collision → SURVIVE + FLAG:** ship the **NOW-spine** (gate seam + registry + re-home + the M2 `_SIGN` assert); **DEFER** the dispute/admission BUILD. The model's highest value concentrates in the two things the plain build gets WRONG — **M2 (the `_SIGN` landmine)** and **M3-refined (the hold-model distinction)**; the capability framing + registry are good consolidation but lower-urgency. Don't let "design the whole surface" become "build the whole surface now."

## (d) Coverage Map

- **Evaluated:** all 5 load-bearing claim-clusters (C1–C5) across D1–D6; the 3 innovation-rejected alternatives (façade / per-task-now / merged-queue) confirmed DEAD.
- **External-anchor checked:** settlement.py hold model (verbatim mechanism), user.py (no role column), the non-route callers (sweep, clarifier fan-out), `_money_positions`/`_SIGN` reads. → mechanism-independence **VALIDATED** (not quarantined).
- **Unexplored (flagged, build-time):** the `Dispute`↔`Settlement` reference for already-paid jumps; the exact `/admin/overview` money-tiering; whether `admin_state` is a column or a table.

## (e) Signal — **TERMINATE with survivors (PROCEED)**

Ranked survivors:
1. **M2 _SIGN totality invariant** — SURVIVE (highest value/cost ratio; defuses the headline landmine).
2. **M3-refined dispute reuse** — REFINE→adopt (the sharp correction: reuse the engine's PATTERNS + global-conservation balanced pair + own exactly-once key; do NOT reuse the per-task-hold draw; the system-User is required).
3. **C1 capability model** + **C2 gate/registry/seam** (M4 framed as seam-present/distinction-deferred) — SURVIVE.
4. **C4 admin_state** + **C5 NOW-spine-ships / dispute-admission-deferred** — SURVIVE/FLAG.

0 KILLs of the model's own claims; 2 REFINEs (M3 hold-model — load-bearing; M4 framing — honesty); the model's rejected alternatives stay dead.

## (f) Convergence Telemetry

- **Dimension coverage:** full (D1–D6; money-correctness + code-grounding weighted CRITICAL).
- **Adversarial strength:** STRONG — the M3 hold-model prosecution is a genuine killer that forced a precise REFINE (not rubber-stamped); the C1/C2 what-if-wrong prosecutions tested the inherited frame.
- **Landscape stability:** STABLE (the capability frame held; only M3's internal claim moved).
- **Clean SURVIVE exists:** yes (M2, C1, C4).
- **External-grounding:** VALIDATED (settlement.py / user.py / gate-sites cited firsthand) — no Mechanism-Independence Quarantine.
- **Failure modes observed:** none (not rubber-stamping — a REFINE was forced; not nitpicking — defenses preserved the core; not external-grounding-absence — code anchored).
- **Signal: PROCEED.**
