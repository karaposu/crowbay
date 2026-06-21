# Branch: Admin Dashboard — the structural surface (what the seat exposes)

## Source Input

```text
R3    Open the STRUCTURAL-layer inquiry (what the seat exposes)    project    teleological    INVESTIGATE-FRONTIER    MED

lets do this , dive deeper and explore meaning gaps

but first make sure to check relevant codes from existing codebase
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-21_11-49__admin-dashboard-structural-surface/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** `I1` (the structural surface of the Operator's Seat)
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none

## Grounded Code State (the precondition the user demanded — checked first)

- **BUILT exposed surface** = `/admin` router, 6 endpoints, ALL `admin.require_operator`: `GET /admin/overview` (money-positions + **solvency** + busyness), `/admin/users` (derived aggregates), `/admin/worklist/verdicts` (+ proof ref), `/admin/worklist/verdicts/{jump_id}/recording` (streams bytes), `/admin/worklist/extractions`, `/admin/worklist/extractions/{user_id}` (proof drill-down, metadata only).
- **Operator ACTIONS live OUTSIDE `/admin`, scattered:** `POST /tasks/{task_id}/jumps/{jump_id}/verdict`; cancel + sweep-expired (`tasks.py`); `POST /wallet/faucet`; `POST /verification/{user_id}/verify` + `/reject`; clarifier draft resolution (`/tasks/drafts`, `clarifier.py:144`).
- **The GATE = flat `OPERATOR_USER_IDS`, DUPLICATED inline ≥3 forms:** `admin.require_operator` (admin.py), `operator.id not in settings.OPERATOR_USER_IDS` (tasks.py:326, clarifier_drafts.py:201), implicit in verification.py.
- **DESIGNED-NOT-BUILT** (prior structural finding's deltas): `Task.auto_release` (G1), `Dispute` entity (G2), `DISPUTE_DEBIT/DISPUTE_CREDIT` PaymentType + `Payment.dispute_id` (G2 transfer), reserved **system User** (G3). NONE built. PaymentType today = DEPOSIT/WITHDRAWAL/ESCROW_HOLD/PAYOUT/COMMISSION/REFUND only.
- **The ROLES model unbuilt** — no `Role` on User, no `require_role(action)`, no action→role map, no read-tiering. Flat gate everywhere.
- **`Task`** has `accept_jumpers_manually` + `launcher_review` (the LAUNCHER's own controls) + `commission_rate`, but **no admin flag/approve-admission field** → moderator's flag/approve-task has no schema home.

## Question

**Literal statement (I1):** "Open the structural-layer inquiry (what the seat exposes); dive deeper and explore meaning gaps; but first check relevant code from the existing codebase."

**What KIND of ask this carries (MQ1, preserved as ambiguities):**
- `design-the-exposed-surface` — the schema / endpoints / views / projections the seat exposes ·
- `make-the-surface-role-aware` — reconcile with the money-sensitivity diamond the prior structural inquiry lacked ·
- `reconcile-with-built-code` — state the surface as a DELTA over the shipped R1/R2, not greenfield ·
- `surface-the-meaning-gaps` — name the conceptual unclarities in what-to-expose (what IS "the surface"; where the role-gate attaches; where moderator task-admission lives; read-tiering) ·
- `locate-vs-build` — the structural DESIGN/model, or the actual RBAC/schema BUILD?

**What action-endpoint is sought (MQ3, WHAT-axis, preserved as ambiguities):**
- `produce-a-structural-design` (a finding fixing the surface's shape) ·
- `consolidate-the-scattered-surface` (unify the operator endpoints + the duplicated gate) ·
- `specify-the-role-gate-seam` (the single `require_role(action)` attach-point + action→role map) ·
- `enumerate-the-build-deltas` (concrete schema/endpoints to add atop the built surface).

**MQA joint axis (load-bearing):** **deliverable-depth** — the structural DESIGN (what to expose + how roles attach + the build-deltas named) vs the BUILD (the migration/RBAC code). Signals ("open the inquiry", "explore meaning gaps", a `/traverse` run) lean DESIGN/meaning-gaps; openness preserved (the design may bottom out in a buildable delta-list without becoming the build).

## Goal

**Deliverable shape (Deconstruct):** a structural-layer design/finding — the Operator's Seat's exposed surface. **Kinds:** schema-deltas · endpoint/router surface · view/projection shapes · the role-gate attach-point + action→role map · the NOW(built)/FORWARD(designed) split. **Bounds: the structural surface of the admin seat; excludes the RBAC build, the role meaning, the dashboard meaning, the money-loop internals.**

**Motivations a good answer might serve (WHY-axis, preserved as ambiguities):**
- `buildable-surface` — turn the settled meaning + roles into a concrete, buildable surface (the Meaning→Structural next step).
- `coherence/consolidation` — the scattered operator surface + duplicated flat gate is structural debt; unify it.
- `role-readiness` — give the roles model its structural home (the gate seam) so the team-later payoff is reachable.
- `correctness-preservation` — the surface must keep the anti-god-mode ledger invariant + realize maker-checker structurally.
- `avoid-premature-commitment` — surface the meaning gaps BEFORE freezing schema.

**Context the answer needs (MQ2, preserved as ambiguities):**
- **verdict (priors to inherit + re-test):** the meaning finding (Operator's Seat / two faces / anti-god-mode); the roles finding (diamond / maker-checker / two-axes / still-open KYC-extract + read-tiering); the prior structural finding (the 4 money-mutation deltas); the BUILT code state (6 /admin reads + scattered actions + flat duplicated gate).
- **kinds:** schema-deltas · endpoint surface · view shapes · the role-gate attach-point (`require_role(action)`) · the action→role classification · the NOW/FORWARD split.
- **stance:** which LAYER (structural model now vs RBAC build later); solo-founder-now vs team-later; whether "the surface" = the `/admin` router only or the union of all operator-gated endpoints.

**Negative spec — what would FAIL the ask (MQ4 exclusions):**
- Re-opening the role MEANING (the diamond is settled).
- Re-opening the dashboard MEANING (the Operator's Seat is settled).
- Touching the money-loop internals (settlement/ledger are built + done).
- Jumping to the full RBAC BUILD (clarify the structure + meaning-gaps first — preserved as the `locate-vs-build` stance-ambiguity, not a hard exclusion).

## Considered Articulations

**Item I1 — the structural surface of the Operator's Seat:**
1. Produce a structural design of the seat's exposed surface (endpoints / schemas / views) reconciled with the roles diamond + the built R1/R2, surfacing the meaning gaps, WITHOUT building the RBAC.
2. Consolidate the scattered surface (verdict / faucet / extract / draft-resolution + the duplicated flat gate) into one coherent role-gated dashboard-surface design.
3. Specify the role-gate seam structurally — a single `require_role(action)` attach-point + the action→role classification — replacing the ≥3 inline `OPERATOR_USER_IDS` checks.
4. Enumerate the structural build-deltas the seat still needs atop the built read/worklist surface (release queue/`auto_release`, dispute-action surface, moderator task-admission field, read-tiering) as a buildable delta-list.
5. Map the whole exposed surface (built + designed-unbuilt) and resolve the meaning gaps in what-to-expose — the structural model the build follows (the superset reading).

## Scope Check

**Question covers goal.** The Question (the seat's exposed surface + its meaning gaps + the role-reconciliation) maps onto the Goal's deliverable (a structural-surface design, code-grounded, role-aware) within the bounds (the structural surface; excludes the build, the two settled meanings, the money-loop internals). MQ4 exclusions honored.

**Specific-vs-pattern check:** the user points at "what the seat exposes" broadly (not a specific endpoint). Default applied: address the WHOLE exposed surface (built + designed-unbuilt) as one structural model, using the grounded code state as the fixed substrate to design the delta over — not just one endpoint.

## Layer Commitment

**Trigger present** — `locate-vs-build` (MQ1) + the deliverable-depth MQA axis make the layer load-bearing.

**Primary layer — STRUCTURAL.** What the seat's surface LOOKS LIKE: the schema-deltas, the endpoint/view shapes, the role-gate attach-point + action→role map, the NOW/FORWARD split — reconciled with the built code + the roles diamond. The disciplines adjudicate the surface's SHAPE, not its implementation.

**Other layers — explicitly OUT of scope for THIS run:**
- **Meaning** — the dashboard essence (Operator's Seat / two faces / anti-god-mode) and the role essences (the diamond) are SETTLED by the prior meaning + roles findings; this run consumes them, doesn't re-open them.
- **Process / Build** — the RBAC migration, the `require_role` implementation, the schema migrations, the action wiring. OUT: that's the natural NEXT layer once the surface is fixed; building before the surface + meaning-gaps are settled would be premature (the user said "dive deeper and explore meaning gaps").

**Sequential plan:** Meaning (done: dashboard + roles) → **Structural (this run — the exposed surface + its meaning gaps + the role-gate seam)** → Process/Build (the RBAC + schema migration + action wiring). This run fixes the surface so the build has a settled target.

## Synthesis Trigger

This inquiry consolidates / re-tests prior commitments under the new (roles + built-code) reality:
- `devdocs/inquiries/2026-06-20_23-09__admin-dashboard-meaning/finding.md` — commits to: Operator's Seat; two faces (Worklist + State-of-the-World); anti-god-mode (authorities = ledger events); the NOW/FORWARD split.
- `devdocs/inquiries/2026-06-21_10-40__administrative-roles/finding.md` — commits to: the money-sensitivity diamond (admin/operator/moderator/member); maker-checker realized by the operator/moderator split; two orthogonal axes (admin-role ⟂ participation); STILL-OPEN: KYC-extract PII-tier + read-tiering.
- `devdocs/inquiries/2026-06-21_02-11__admin-dashboard-structural/finding.md` — commits to: the 4 money-mutation schema-deltas (`auto_release`; `Dispute`; the balanced `DISPUTE_DEBIT/DISPUTE_CREDIT` pair + `Payment.dispute_id`; the reserved system User) + intrinsic-sign hardening.
- BUILT code (R1/R2) — commits to: the 6 `/admin` reads; the scattered operator actions; the flat duplicated `OPERATOR_USER_IDS` gate.

CONCLUDE will require an `## Inherited Commitments Re-test` section: each commitment re-tested with cited evidence (does it still hold under the roles model + the built surface?) or flagged inherited-without-re-test with a reason. Sensemaking + Critique must do the re-testing (esp.: do the prior structural deltas survive role-awareness? does the scattered surface need consolidation? where does the role-gate attach?).
