# Branch: dashboard pending-backends shape

## Source Input

```text
u said 
and should I build the placeholder backends (e.g. a simple /admin/tasks list) as I go, or leave those as placeholders
  until you say?


i think lets dive deep into these backends and determine their shape and what needs to done to make them active,
```

(Full context — the 4 pending backends, the KINDS, the prior designs, the negative spec — is in `articulate_simple.md`'s User Input.)

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-22_20-41__dashboard-pending-backends-shape/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** `I1` (the pending-backends shape + activation map)
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none — load-bearing openness preserved: the *heterogeneous depth per backend* + the *read-view / new-entity+action / new-flow KINDS distinction*.

## The 4 pending backends (the territory; settled what exists vs not)

- **TASKS** — no `/admin/tasks` list, no `/admin/tasks/{id}`. `Task`/`Jump`/`Settlement` entities EXIST → a **read-view** (mirror the built `/admin/users`). Cheap.
- **USER-DETAIL** — `/admin/users` (list) exists, no `/admin/users/{id}`. `User`/`Jump`/`Payment`/`UserVerification`/`VerificationData` exist → a **read-view** (per-user aggregate). Cheap.
- **DISPUTES** — no `Dispute` entity / endpoint / resolve action. The dispute MODEL is DESIGNED (dispute-model-meaning + structural-surface findings) → a **new entity+action on the money path**. Expensive, deferred (no disputes at points-scale).
- **STAFF & ROLES** — no invite/accept-invite / role-grant endpoint. `User.role` + `ROLE_CAPABILITIES` (EXPAND) are BUILT → a **new flow** (invite token + accept-invite + role-grant) coupling to the role-authority MIGRATE. Moderate, deferred to first-hire.

## Question

**Literal statement (I1):** "lets dive deep into these backends and determine their shape and what needs to be done to make them active."

**What KIND of ask this carries (MQ1, preserved as ambiguities):**
- `the-deliverable` — a per-backend SHAPE (endpoints + schema + service/entity) + an ACTIVATION plan (build steps + deps + cost + when). Both, per backend.
- `shape-scope` — "shape" = the API contract only, OR also the service/entity internals (the new Dispute entity, the invite-token model)? The 4 differ.
- `depth/grain` — a buildable spec per backend vs a shape-sketch (enough to plan/sequence, leaning the priors).

**What action-endpoint is sought (MQ3, WHAT-axis, preserved as ambiguities):**
- `produce-per-backend-design-specs` vs `produce-an-activation-roadmap` (sequence/cost/deps/when) vs `produce-a-KINDS-classification` (the taxonomy deriving shape+cost). The ask carries all three.
- `depth-per-backend` — uniform full-specs vs depth-matched to the KIND (light for read-views, consolidated-spec for the designed-heavy Disputes + invite).

## Goal

**Deliverable shape (Deconstruct):** a per-backend shape + activation map for the 4 pending dashboard backends. **Kinds:** per-backend — the KIND (read-view / new-entity+action / new-flow) · the shape (endpoints + response schema + service + any new entity) · the activation plan (steps + deps + cost + when now-vs-deferred). **Bounds:** the 4 pending backends' design + activation; excludes building now, re-opening the priors, homogenizing the 4, re-inventing the already-designed.

**Motivations a good answer might serve (WHY-axis, preserved as ambiguities):**
- `build-readiness` — know each backend's shape so building it later is unblocked.
- `sequencing / cost-awareness` — which are cheap-now (read-views) vs expensive-deferred (Disputes, invite) → what to build first.
- `consolidate-the-priors` — pull the scattered dispute / role-authority designs into concrete endpoint/entity shapes.
- `de-placeholder` — convert the dashboard's "backend pending" sections into a plan to activate them.

**Context the answer needs (MQ2, preserved as ambiguities):**
- **verdict (priors):** the dispute-meaning + structural-surface + role-authority findings; the built `/admin` read pattern; the entities; the dashboard design.
- **kinds:** per-backend KIND · shape · activation plan.
- **stance:** determine-SHAPE (not build); CONSOLIDATE the priors (don't re-open); the KINDS distinction is load-bearing; honest about cost + deferral.

**Negative spec — what would FAIL the ask (MQ4 exclusions):**
- Actually BUILDING the backends now.
- Re-opening the dispute MEANING / role-authority / UI design (settled).
- Treating all 4 as one homogeneous "build the endpoints" task.
- Ignoring the prior designs (consolidate, not re-invent).

## Considered Articulations

**Item I1 — the pending-backends shape + activation map:**
1. A per-backend shape + activation map (the superset): for each of the 4 — its KIND · its shape (endpoints/schema/service/entity, leaning the priors) · its activation plan (steps/deps/cost/when).
2. Center the KINDS classification: group the 4 by kind (read-view / new-entity+action / new-flow) and derive shape+cost+timing from the kind.
3. Center the SHAPES: the concrete endpoint/schema/service per backend (the API contracts + any new entity), consolidating the prior designs into buildable form.
4. Center the ACTIVATION roadmap: the sequence + cost + dependencies + when (now/deferred) per backend — what to build first vs what waits.
5. Center the CHEAP-NOW subset: the read-views (Tasks, user-detail) as immediately buildable (mirror `/admin/users`), with Disputes + invite as the deferred-but-designed cluster.

## Scope Check

**Question covers goal.** The Question (the 4 backends' shape + activation) maps onto the Goal's deliverable (a per-backend shape + activation map) within the bounds (the 4 pending backends; excludes building, re-opening, homogenizing, re-inventing). MQ4 exclusions honored.

**Specific-vs-pattern check:** the ask names 4 specific backends ("these backends"). Default applied: address THESE 4 specific backends (the user scoped to the dashboard's pending sections) — not a general "all possible admin endpoints" pattern. The KINDS taxonomy that emerges is a tool for the 4, not a generalization mandate.

## Synthesis Trigger

This inquiry CONSOLIDATES prior designs into concrete backend shapes — it rests on (and re-tests against):
- `devdocs/inquiries/2026-06-21_16-01__dispute-model-meaning/finding.md` — the dispute MEANING (jump-attached claim; DEFLECT vs REVERSE money-state routing; three-outcome fault). The Disputes backend's shape consolidates this; re-test it produces a concrete entity+endpoint+action.
- `devdocs/inquiries/2026-06-21_11-49__admin-dashboard-structural-surface/finding.md` — the REVERSE mechanics (the `dispute_id` key, the balanced pair, `_SIGN`, the system-User) + the gate-capability surface. The Disputes resolve-action shape + the `/admin/worklist/disputes` gating consolidate this.
- `devdocs/inquiries/2026-06-21_21-40__deferred-role-authority-backend/finding.md` — `User.role` + the MIGRATE + the invite/accept-invite seam (designed-not-built). The Staff&Roles backend's shape consolidates this.
- The BUILT `/admin` read surface (`src/routers/admin.py`, `src/services/admin.py`, `src/schemas/admin.py`) — the pattern the Tasks + user-detail read-views mirror; re-test what they reuse vs add.
- The dashboard design (`fe/devdocs/dashboard_ascii_design.md` + the dashboard-ui-design finding) — what each section must display, constraining each backend's response shape.

CONCLUDE will require an `## Inherited Commitments Re-test` section: each prior design re-tested (does the Disputes shape correctly realize the dispute-meaning's DEFLECT/REVERSE + the structural REVERSE mechanics? does the invite shape match the role-authority seam? do the read-views correctly mirror the built `/admin` pattern?) or flagged inherited-without-re-test. Sensemaking + Critique must do the re-testing against the real code.
