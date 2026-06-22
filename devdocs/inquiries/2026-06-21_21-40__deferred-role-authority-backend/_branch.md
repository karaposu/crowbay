# Branch: the deferred role-authority backend

## Source Input

```text
the deferred role-authority backend (User.role + require_role + registry)    project    teleological    INVESTIGATE-FRONTIER    MED lets do this one
```

(Full context — the R4 route provenance, the built capability shim R1/R3, the flat-gate substrate, the settled findings, the likely shape, and the negative spec — is in `articulate_simple.md`'s User Input.)

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-21_21-40__deferred-role-authority-backend/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** `I1` (open/design the deferred role-authority backend)
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none — but the load-bearing `design-vs-build` openness is preserved (the loop yields the DESIGN; a build may follow at user request, as with R1).

## Backend Substrate (built / settled; this inquiry binds to it)

- **The CAPABILITY SHIM (R1, built):** `src/services/capabilities.py` — a `Capability` str-enum (6 capabilities grounded in built operator-gated actions); `is_operator(user)` (the flat predicate); `capabilities_for(user) -> frozenset[Capability]` (TODAY operator ⇒ all, else none — the ONE swap-point); `GET /auth/me` returns the capability set (the UI gates on it). `services.admin.require_operator` delegates to `capabilities.is_operator`.
- **The GATING MODEL (R3, built):** `ACTION_CAPABILITY: dict[str, Capability]` — the canonical action→capability map (the UI button + the future backend gate name the same capability).
- **The FLAT GATE (being replaced):** `settings.OPERATOR_USER_IDS` (a `list[int]` in `src/config.py`); per-action gates do `if operator.id not in settings.OPERATOR_USER_IDS` inline (verdict / wallet / verification / clarifier_drafts / tasks). No `User.role`, no `require_role`, no role model on the User.
- **DESIGNED-NOT-BUILT:** `User.role` + `require_role` + the action→role REGISTRY (the structural-surface finding's M1). R4 IS that seam's build-out, as a source-SWAP under `capabilities_for`.

## Question

**Literal statement (I1):** "the deferred role-authority backend (User.role + require_role + registry) — project / teleological / INVESTIGATE-FRONTIER / MED — lets do this one."

**What KIND of ask this carries (MQ1, preserved as ambiguities):**
- `design-vs-build` — open/DESIGN the role-authority backend (the INVESTIGATE-FRONTIER finding the build follows) vs BUILD it now (column + registry + enforcement + migration, as R1 was built).
- `scope-of-the-backend` — which coupled facets are in: the role SCHEMA (`User.role`) · the role→capability REGISTRY · the ENFORCEMENT (`require_capability`/`require_role` over the flat gates) · the MIGRATION (`OPERATOR_USER_IDS`→roles) · the founder-BOOTSTRAP.
- `role-model-shape` — single-role-per-user (a `User.role` enum) vs multi-role (a held set) vs role-as-capability-bundle.

**What action-endpoint is sought (MQ3, WHAT-axis, preserved as ambiguities):**
- `produce-a-design/finding` vs `produce-the-build` vs `produce-both`.
- `enforcement-endpoint` — `replace-the-flat-gate` (move every inline check to `require_capability`) vs `add-a-role-layer-above` (keep `is_operator`, re-source `capabilities_for` from roles, swap gates incrementally) vs `registry-only` (define the source; defer wiring).
- `registry-form` — an in-code `ROLE_CAPABILITIES` map (mirroring `ACTION_CAPABILITY`) vs a DB-backed role/permission table.

## Goal

**Deliverable shape (Deconstruct):** a design/model of the staff role-authority backend (extensible to a build). **Kinds:** a role schema (`User.role`) · a role→capability registry (the `capabilities_for` swap source) · an enforcement mechanism (`require_capability`/`require_role` over the flat gates) · a migration + founder-bootstrap path · a backward-compat plan. **Bounds:** the staff role-authority backend — the swap from the flat `OPERATOR_USER_IDS` gate to a role-sourced capability model.

**Motivations a good answer might serve (WHY-axis, preserved as ambiguities):**
- `realize-real-role-separation` — make the first staff hire possible (scope a moderator to only WORK; an operator to only MONEY) so the founder can delegate without granting everything.
- `complete-the-capability-keystone` — finish the swap the shim (R1) was built for; close the "designed-not-built" gap.
- `harden-security` — move off the flat all-or-nothing operator gate to least-privilege per-role.
- `pay-down-deferred-debt` — systematically work the routelister field; R4 is the next deferred route.

**Context the answer needs (MQ2, preserved as ambiguities):**
- **verdict (priors):** the built capability layer (`capabilities_for` / `ACTION_CAPABILITY` / `/auth/me`); the roles-diamond finding; the structural-surface finding's registry (M1) + role-gate seam; the flat-gate call-sites.
- **kinds:** role schema · role→capability registry · enforcement mechanism · migration + bootstrap · backward-compat.
- **stance:** design-first (INVESTIGATE-FRONTIER) vs build-now · solo-founder-scale (4 roles, NOT generic RBAC) · source-SWAP under `capabilities_for` (NOT a /me-contract rewrite) · is the deferral trigger (first hire) reached now, or still designing-the-deferred?

**Negative spec — what would FAIL the ask (MQ4 exclusions):**
- Re-opening the roles diamond or the capability vocabulary (settled).
- A generic third-party RBAC / permissions framework (over-engineering for a 4-role solo-founder marketplace).
- Member-facing roles (members are TG, not staff — the dashboard is staff-only).
- Breaking the built capability shim or the `/auth/me` contract (R4 must be a source-SWAP under `capabilities_for`).

## Considered Articulations

**Item I1 — the deferred role-authority backend:**
1. Design the role-authority backend MODEL (the INVESTIGATE-FRONTIER finding): the `User.role` schema (single vs multi-role), the role→capability REGISTRY `capabilities_for` re-sources from, the `require_capability` enforcement replacing the inline flat gates, the `OPERATOR_USER_IDS`→role migration, the founder-bootstrap — the design the build follows.
2. Center the ROLE SCHEMA + REGISTRY (the structural core): what `User.role` is + the role→capabilities table/map (the registry the swap reads).
3. Center the ENFORCEMENT SWAP (the process core): how `require_capability` replaces the inline gates + how `capabilities_for` re-sources from `User.role`, keeping `is_operator`/`require_operator` working during transition.
4. Center the MIGRATION + BOOTSTRAP: today's `OPERATOR_USER_IDS` members become `role=admin` (or all-roles); the founder is the first admin; backward-compat.
5. Build the whole role-authority backend NOW (design + implement): the column + migration + `ROLE_CAPABILITIES` registry + `require_capability` wired into the gates + the `capabilities_for` swap + tests (as R1 was built).

## Scope Check

**Question covers goal.** The Question (the role-authority backend's schema + registry + enforcement + migration, with the design-vs-build openness) maps onto the Goal's deliverable (a design/model of the role-authority backend, extensible to a build) within the bounds (the staff role-authority swap; excludes diamond/vocabulary re-opening, generic RBAC, member roles, /me-contract breakage). MQ4 exclusions honored.

**Specific-vs-pattern check:** the ask names specific artifacts (`User.role` + `require_role` + registry) as the facets of one backend. Default applied: address the WHOLE role-authority backend design (schema + registry + enforcement + migration), not just one named facet — the three names are the coupled parts of the single backend, per Itemize keep-together.

## Synthesis Trigger

This inquiry rests on (and re-tests against) prior commitments — it is the build-out of a seam several prior outputs designed:
- `devdocs/inquiries/2026-06-21_10-40__administrative-roles/finding.md` — the roles diamond (admin/operator/moderator/member); role-scoped capabilities; two orthogonal axes (staff role ⟂ participation). R4 must place its `User.role` enum on this diamond.
- `devdocs/inquiries/2026-06-21_11-49__admin-dashboard-structural-surface/finding.md` — the gate-capability surface, the role-gate seam, and the action→role registry (M1) as the single source the gate reads. R4 IS this seam's build-out; it may FEED BACK a reconciliation (the built capability shim is the registry's near-term read-surface).
- `devdocs/inquiries/2026-06-21_17-00__dashboard-ui-design/finding.md` + its `capability-gating-model.md` — scoped R4 explicitly as "the backend ENFORCEMENT moving from the flat `OPERATOR_USER_IDS` inline gates to `require(<capability>)`, and `capabilities_for` re-sourcing from `User.role` + a registry … a source-swap, not a rewrite."
- BUILT capability layer — `src/services/capabilities.py` (`capabilities_for`, `ACTION_CAPABILITY`, `is_operator`, `/auth/me`) — the contract R4 re-sources under without breaking.

CONCLUDE will require an `## Inherited Commitments Re-test` section: each commitment re-tested (does the `User.role` enum match the diamond? does the registry realize M1's action→role source while preserving the shim's swap-point? does the enforcement swap keep `is_operator`/`/me` working?) or flagged inherited-without-re-test. Sensemaking + Critique must do the re-testing.
