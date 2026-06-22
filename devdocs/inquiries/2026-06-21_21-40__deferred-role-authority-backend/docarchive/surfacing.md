# Surfacing — the deferred role-authority backend

## User Input

territory: this inquiry's `_branch.md` + the built capability layer (`src/services/capabilities.py`) + the flat-gate call-sites + the settled findings. STRUCTURAL+PROCESS layer (the role schema/registry shape AND the enforcement mechanism). The capability layer (R1/R3) + the settled findings are SETTLED substrate the design binds to — surfaced as the map, not re-opened. The BUILD is a downstream option. Center on: the role SCHEMA · the role→capability REGISTRY · the ENFORCEMENT swap · the MIGRATION/bootstrap.

**Mode:** artifact + possibility (dual) · **Entry point:** signal-first. **Workspace:** populated (the built capability layer + the flat gate + the settled findings are in context from the R1/R3 builds this session; the design space is possibility-generated).

---

## Traversal Trace

| # | Region | Item identifier(s) — NOT content | Relevance | Conf | Note |
|---|---|---|---|---|---|
| 1 | R-SHIM | `capabilities_for(user)` is THE swap-point — re-source it from `User.role` (look up the registry) instead of the flat `is_operator` | core | HIGH | the single function the whole backend pivots on |
| 2 | R-SHIM | the `/auth/me` contract must NOT break — R4 is a SOURCE-swap *under* `capabilities_for`, not a `/me`/UI rewrite | core | HIGH | the invariant that keeps R1/R3 intact |
| 3 | R-SHIM | `is_operator(user)` = today's flat predicate; its post-roles MEANING is a naming hazard (has-any-staff-role? vs role==operator?) | core | MED | a real ambiguity the design must resolve |
| 4 | R-REGISTRY | the registry is role→capabilities, the SISTER of the built action→capability (`ACTION_CAPABILITY`) — the full chain is **role → caps → actions** (two maps compose) | core | HIGH | the structural insight: R4 adds the upstream half |
| 5 | R-REGISTRY | registry FORM: an in-code `ROLE_CAPABILITIES` dict (mirrors `ACTION_CAPABILITY`; version-controlled; simplest) vs a DB-backed role/permission table (runtime-editable; heavier) | core | HIGH | the load-bearing registry decision |
| 6 | R-REGISTRY | the role→cap ASSIGNMENTS, grounded in the diamond: admin → all; operator → {release_payment, view_dashboard, +dispute(fwd)}; moderator → {verify_proof, extract_attribute, view_dashboard} | core | HIGH | the concrete content of the registry |
| 7 | R-REGISTRY | the registry must COVER all 6 built capabilities (a totality property — like the R3 `test_gating_model_exhausts_the_capability_vocabulary`) | sub | HIGH | a testable invariant |
| 8 | R-REGISTRY | where does `resolve_clarifier_draft` / `add_funds` / `view_dashboard` sit on the diamond? (clarifier-resolve = MONEY/operator? PLATFORM/admin? — a non-obvious assignment) | sub | MED | an assignment edge to resolve |
| 9 | R-GATE | the inline `OPERATOR_USER_IDS` call-sites the enforcement swap touches: `verdict.py`, `wallet.py`, `verification.py`, `clarifier_drafts.py`, `routers/tasks.py` + `admin.require_operator` | core | HIGH | the cutover surface (5 services + the admin gate) |
| 10 | R-SCHEMA | `User.role`: a single enum (admin/operator/moderator) vs a held SET of roles (operator+moderator) vs role-as-named-capability-bundle | core | HIGH | the load-bearing schema decision |
| 11 | R-SCHEMA | nullable / baseline: a logged-in non-staff user has role = None (or a 'member'/'none' sentinel)? | sub | MED | the default/baseline question |
| 12 | R-SCHEMA | `is_system` is ORTHOGONAL to the staff role (a reserved-platform-account flag, not a role) — don't conflate | sub | HIGH | a distinction the schema must keep clean |
| 13 | R-SCHEMA | do roles NEST/imply (admin ⊇ operator ⊇ moderator) or are they DISJOINT (each grants its own caps)? | core | MED | shapes single-vs-multi-role + the registry |
| 14 | R-ENFORCE | the inline gates move to `require_capability(user, cap)` (a new helper) vs `require_role(user, role)` | core | HIGH | the enforcement-unit decision |
| 15 | R-ENFORCE | `require_capability` is the more robust unit — a role's caps can change, the capability is stable (the action gates on what it NEEDS, not who) | core | HIGH | the argument for capability-as-the-gate-unit |
| 16 | R-ENFORCE | backward-compat: `is_operator`/`require_operator` keep working during transition (redefine `is_operator` = has-any-staff-role, derived from role) | sub | HIGH | how nothing breaks mid-swap |
| 17 | R-MIGRATE | the data migration: today's `OPERATOR_USER_IDS` members ⇒ `role=admin` (all-caps; preserves founder-all) | core | HIGH | the cutover that must NOT lock anyone out |
| 18 | R-MIGRATE | the founder-bootstrap: the founder = the first admin (already in `OPERATOR_USER_IDS` → becomes admin) | sub | HIGH | no chicken-and-egg |
| 19 | R-MIGRATE | post-migration: retire `OPERATOR_USER_IDS`, or keep it as an emergency fallback / break-glass? | sub | MED | a config-lifecycle decision |
| 20 | R-DECOUPLE | swap `capabilities_for` FIRST (role-sourced) — this makes `/me` + the UI gating correct WITHOUT touching the gates; THEN cut over the inline gates one by one | core | HIGH | the key SEQUENCING — decouples the swap from the gate-cutover |
| 21 | R-DIAMOND | the roles diamond (admin PLATFORM / operator MONEY / moderator WORK / member=TG-not-staff) is the SETTLED source of the `User.role` enum | core | HIGH | the enum must match it (not re-opened) |
| 22 | R-DIAMOND | member = TG user, NOT a staff role → `User.role` is staff-only; a member's role is None (members never get a dashboard role) | sub | HIGH | bounds the enum to staff |
| 23 | R-FEEDBACK | the structural-surface finding's action→role REGISTRY (M1) — R4 builds it out; the built `ACTION_CAPABILITY` + this role-registry together ARE M1 (reconcile back) | sub | HIGH | the cross-finding reconciliation |
| 24 | R-GAPS | the design-vs-build openness — this loop produces the DESIGN; the build (column + migration + registry + require_capability + tests) may follow at user request (as R1) | sub | HIGH | scope honesty |
| 25 | R-GAPS | least-privilege is the security WIN — a moderator literally cannot call the faucet (vs today's flat all-or-nothing operator) | sub | HIGH | the WHY made concrete |

---

## State Summary

- **Territory echo:** the role-authority backend design space (the built capability shim + the flat gate it replaces + the settled diamond) — schema · registry · enforcement · migration.
- **Purpose echo:** surface the role-authority backend's design choices so the stable model (and an eventual build) is correct: the role schema, the role→capability registry, the enforcement swap, the migration/bootstrap, grounded in the real code.

**Coverage map (per region):**
| Region | Coverage | Aggregate relevance |
|---|---|---|
| R-SHIM (the swap-point + the /me invariant + is_operator hazard) | confirmed | core |
| R-REGISTRY (role→caps; form; assignments; totality) | confirmed | core |
| R-GATE (the inline call-sites to cut over) | confirmed | core |
| R-SCHEMA (single-vs-multi; nullable; is_system; nesting) | confirmed | core |
| R-ENFORCE (require_capability vs require_role; backward-compat) | confirmed | core |
| R-MIGRATE (OPERATOR_USER_IDS→admin; bootstrap; retire-vs-keep) | confirmed | core/sub |
| R-DECOUPLE (swap capabilities_for first, cut gates later) | confirmed | core |
| R-DIAMOND (the settled enum source; staff-only) | confirmed | core |
| R-FEEDBACK (M1 reconciliation) | confirmed | sub |
| R-GAPS (design-vs-build; least-privilege win) | confirmed | sub |

**Confirmed-absent:** no generic third-party RBAC framework (over-engineering — excluded); no member-facing roles (members are TG); no re-opening the diamond or the capability vocabulary (settled); no `/me`-contract rewrite (source-swap only).

**Concept-names list (provenance → trace#):**
- *the swap-point* (#1, #20) — `capabilities_for` is the single function R4 re-sources; swapping it first decouples the swap from the gate-cutover.
- *role → caps → actions* (#4) — the registry (role→caps) is the sister of the built action→caps map; they compose into the full chain.
- *registry form* (#5) — in-code dict vs DB table.
- *single-vs-multi-role* (#10, #13) — the load-bearing schema decision; entangled with whether roles nest or are disjoint.
- *require_capability vs require_role* (#14, #15) — the enforcement unit; capability is the more stable gate-unit.
- *is_operator hazard* (#3, #16) — its post-roles meaning (has-any-staff-role vs role==operator) is a naming trap + the backward-compat lever.
- *no-lockout migration* (#17, #18) — OPERATOR_USER_IDS → admin preserves founder-all.
- *is_system ⟂ role* (#12) — the platform-account flag is orthogonal to staff role.
- *M1 reconciliation* (#23) — ACTION_CAPABILITY + ROLE_CAPABILITIES together realize the structural-surface finding's action→role registry.

**Frontier flags (for sensemaking):**
- **F-1 (the schema center):** the ROLE SCHEMA (#10, #11, #13) — single-enum vs multi-role-set; nullable baseline; do roles nest (admin ⊇ operator ⊇ moderator) or are they disjoint? This is load-bearing — it shapes the registry and the enforcement.
- **F-2 (the registry):** FORM (in-code dict vs DB table — #5) + the role→cap ASSIGNMENTS (#6, #8) + the totality property (#7). The in-code dict mirrors the built `ACTION_CAPABILITY` (lean simplest).
- **F-3 (the enforcement + the sequencing):** `require_capability` vs `require_role` (#14, #15) + the DECOUPLED cutover (#20 — swap `capabilities_for` first, cut the inline gates over incrementally) + backward-compat (#16, redefine `is_operator` = has-any-staff-role).
- **F-4 (the migration/bootstrap):** `OPERATOR_USER_IDS` → `role=admin`, no lockout (#17, #18); retire-vs-keep the flat config (#19).
- **F-5 (the cross-finding + scope):** the M1 reconciliation (#23) + the design-vs-build scope (#24) + `is_operator`'s post-roles meaning (#3) as a naming hazard to settle.

**Workspace-populated status:** `{populated: true, extent: "the built capability layer (capabilities_for / ACTION_CAPABILITY / is_operator / /me) + the flat-gate call-sites + the diamond surfaced as the substrate; the role-authority design space (schema/registry/enforcement/migration) surfaced as possibility; the decouple-the-swap-from-the-cutover insight centered"}`.

**Recency distribution (descriptive):** R-SHIM / R-REGISTRY / R-GATE = newest (the R1/R3 code built this session); R-DIAMOND / R-FEEDBACK = the settled findings; R-SCHEMA / R-ENFORCE / R-MIGRATE / R-DECOUPLE = `source: none` (possibility — the design space). Recency not used to weight relevance.

---

## Telemetry

- Mode: artifact + possibility (dual) · entry: signal-first.
- Cycles: 10 regions · items enumerated: 25 · core: 16 · sub: 9 · side: 0 · umbrella: 0.
- Sub-phase (boundary-discovery): not fired (explicit-bounded).
- Convergence: territory swept at identity resolution; a second sweep surfaced only #25 (the least-privilege security framing) + #8 (the clarifier-resolve assignment edge), both added. 
- `items_with_mtime`: ~9 (code-backed: the shim, gates, schema, ACTION_CAPABILITY) · `items_without_mtime`: ~16 (possibility/design candidates).
- Workspace-overload: not triggered.
- Failure modes checked: Missed-relevance (mitigated — surfaced the decouple-the-swap insight + the is_operator naming hazard a plain reading misses); Over-coverage (avoided — schema/registry/enforcement/migration tagged core, the assignment-edges + scope sub); Territory-mis-binding (held to the role-authority backend; did NOT re-open the diamond/vocabulary/capability layer); Interpretive-overstep (avoided — the schema/registry/enforcement decisions named as frontiers F-1…F-5, not adjudicated).
- **Self-assessment: PROCEED** — the role-authority design territory is enumerated + code-grounded; the center (the role schema · the role→cap registry · the enforcement swap + the decoupled cutover · the no-lockout migration) is surfaced and handed to sensemaking as F-1…F-5.
