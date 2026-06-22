# Articulate-Simple — the deferred role-authority backend

## User Input

```text
the deferred role-authority backend (User.role + require_role + registry)    project    teleological    INVESTIGATE-FRONTIER    MED lets do this one
```

(Full CONTEXT block — the R4 route provenance, the built capability shim R1/R3, the flat-gate substrate, the settled findings, the likely shape, and the negative spec — was passed with the invocation and is treated as warm substrate.)

---

## Itemize

- **count:** 1
- **items:** `I1` — "open/design the deferred role-authority backend (User.role + require_role + registry)".

Keep-together holds: `User.role`, `require_role`, and the `registry` are not three separate asks — they are the three coupled facets of ONE backend (the role model, its enforcement, and the role→capability source). The trailing route-metadata (`project / teleological / INVESTIGATE-FRONTIER / MED`) types the ask; "lets do this one" selects it. One work item.

---

## Item I1 — the deferred role-authority backend

### Stage 2 — Meta-questions + MQA

**MQ1 (verdict-axis) — what is the user asking for?**
identified-ambiguities-list:
- `design-vs-build` — open/DESIGN the role-authority backend (the INVESTIGATE-FRONTIER loop output → a finding the build follows) **vs** BUILD it now (the User.role column + registry + enforcement + migration, as R1 was built after its design). The route engagement-type is INVESTIGATE-FRONTIER (open the concept), but the session pattern has been build-after-design.
- `scope-of-the-backend` — which coupled facets are in: the role SCHEMA (`User.role`) · the role→capability REGISTRY (the swap source) · the ENFORCEMENT (`require_role`/`require_capability` replacing the inline flat gates) · the MIGRATION (`OPERATOR_USER_IDS` → roles) · the founder-BOOTSTRAP. All, or a load-bearing subset?
- `role-model-shape` — single-role-per-user (a `User.role` enum) **vs** multi-role (a user holds a set of roles) **vs** role-as-capability-bundle (roles are just named capability sets).

**MQ2 (context-need axis) — what context does the response need that isn't in the statement?**
identified-ambiguities-list:
- `verdict` (priors needed): the built capability layer (`services.capabilities` — `capabilities_for`, `ACTION_CAPABILITY`, `is_operator`, `/auth/me`); the roles-diamond finding; the structural-surface finding's action→role registry (M1) + the role-gate seam; the flat-gate call-sites (`OPERATOR_USER_IDS` inline checks in verdict/wallet/verification/clarifier_drafts/tasks).
- `kinds`: a role schema (column/enum + migration) · a role→capability mapping (the registry — table vs in-code map) · an enforcement mechanism (`require_capability`/`require_role`) · a migration + bootstrap path · backward-compat (keep `is_operator`/`require_operator` working during transition).
- `stance`: design-first (INVESTIGATE-FRONTIER) vs build-now · solo-founder-scale (4 roles — NOT generic RBAC) · source-SWAP under `capabilities_for` (NOT a rewrite of the /me contract) · is the deferral trigger (first hire) reached NOW, or is this still designing-the-deferred (design now, hold the build)?

**MQ3 (intent-axis, WHAT) — what is the user trying to accomplish?**
identified-ambiguities-list:
- `produce-a-design/finding` (the role-authority backend model, the INVESTIGATE-FRONTIER output) **vs** `produce-the-build` (the actual column + registry + require_capability + migration + tests) **vs** `produce-both` (design via the loop, then build).
- `enforcement-endpoint` — `replace-the-flat-gate` (move every inline `OPERATOR_USER_IDS` check to `require_capability`) **vs** `add-a-role-layer-above` (keep `is_operator` as the legacy predicate, re-source `capabilities_for` from roles, swap gates incrementally) **vs** `registry-only` (define the role→capability source; defer wiring the gates).
- `registry-form` — an in-code `ROLE_CAPABILITIES` map (mirroring the built `ACTION_CAPABILITY`) **vs** a DB-backed role/permission table (queryable, admin-editable).

**MQ4 (boundary-axis) — what is the user explicitly excluding?**
identified-ambiguities-list (the negative spec):
- NOT re-opening the roles diamond (admin/operator/moderator/member) or the capability vocabulary (both settled).
- NOT a generic third-party RBAC / permissions framework (over-engineering for a 4-role solo-founder marketplace).
- NOT member-facing roles (members are Telegram users, not staff — the dashboard is staff-only).
- NOT breaking the built capability shim or the `/auth/me` contract (R4 must be a SOURCE-SWAP under `capabilities_for`, not a UI-contract rewrite).

**MQA:**
- **reconcile** — MQ1's `design-vs-build` and MQ3's `produce-design/build/both` span the **same joint axis: the deliverable's nature (a DESIGN/finding vs the BUILD)**. Folded: the load-bearing openness is whether this run's output is the role-authority *design* (the loop's natural product) or the *implementation*. (The traverse loop produces a design/finding; a build can follow at user request, as with R1.)
- **surface** — irreducible overlap between MQ1's `scope-of-the-backend`, MQ3's `enforcement-endpoint`, and `registry-form`: how MUCH of the backend changes and HOW (replace-all vs add-above; in-code vs DB registry) are entangled — the enforcement strategy partly determines the scope and the registry form. Named, not forced into one joint axis.

### Stage 3 — Deconstruct + MultiDepth

**Deconstruct tuple:**
- **deliverable:** a design/model of the staff role-authority backend (extensible to a build).
- **kinds:** a role schema (`User.role`) · a role→capability registry (the `capabilities_for` swap source) · an enforcement mechanism (`require_capability`/`require_role` over the flat gates) · a migration + founder-bootstrap path · a backward-compat plan.
- **bounds:** the staff role-authority backend (the swap from the flat `OPERATOR_USER_IDS` gate to a role-sourced capability model). Excludes: re-opening the diamond/vocabulary; generic RBAC; member roles; breaking the `/me` contract.

*Late-split check:* the four kinds (schema / registry / enforcement / migration) are facets of one backend, not separate work items — no late split. (They will become decomposition PIECES downstream, not Itemize items.)

**MultiDepth literal-statement:**
"the deferred role-authority backend (User.role + require_role + registry) — project / teleological / INVESTIGATE-FRONTIER / MED — lets do this one."

**MultiDepth identified-purpose-motivation-ambiguities (WHY-axis):**
identified-ambiguities-list:
- `realize-real-role-separation` — make the first staff hire possible (scope a moderator to only WORK actions; an operator to only MONEY) so the founder can delegate without granting everything.
- `complete-the-capability-keystone` — finish the swap the shim (R1) was explicitly built for; close the "designed-not-built" gap the dashboard finding named.
- `harden-security` — move off the flat all-or-nothing operator gate to least-privilege per-role (a moderator can't touch the faucet).
- `pay-down-deferred-debt` — systematically work the routelister field; R4 is the next deferred route after R1/R2/R3.

### Stage 4 — Rephrase (considered articulations)

Bounded by the Deconstruct deliverable-shape (a design/model of the backend), the aggregated ambiguities (design-vs-build; scope; role-model-shape; enforcement-endpoint; registry-form; the WHY motivations), MQ4's NOT-list, and the warm substrate (the built capability layer + settled findings):

1. **Design the role-authority backend MODEL (the INVESTIGATE-FRONTIER finding):** define the `User.role` schema (single vs multi-role), the role→capability REGISTRY that `capabilities_for` re-sources from, the `require_capability` enforcement replacing the inline flat gates, the `OPERATOR_USER_IDS`→role migration, and the founder-bootstrap — as the design the eventual build follows. (design-first; the loop's natural product)
2. **Center the ROLE SCHEMA + REGISTRY (the structural core):** what `User.role` is (enum admin/operator/moderator; single-role vs a held set) and the role→capabilities table/map (the registry) — the data model the swap reads.
3. **Center the ENFORCEMENT SWAP (the process core):** how `require_capability` replaces the inline `OPERATOR_USER_IDS` gates and how `capabilities_for` re-sources from `User.role`, keeping `is_operator`/`require_operator` working during the transition — the mechanism + the cutover.
4. **Center the MIGRATION + BOOTSTRAP:** the transition path — today's `OPERATOR_USER_IDS` members become `role=admin` (or all-roles); the founder is the first admin; backward-compat so nothing breaks mid-swap.
5. **Build the whole role-authority backend NOW (design + implement):** the `User.role` column + migration + the `ROLE_CAPABILITIES` registry + `require_capability` wired into the gates + the `capabilities_for` swap + tests — the full implementation (as R1 was built).

---

## Self-check (LAYER 1, single light pass)

- **Mode 1 (premature split):** not fired — count = 1; the three named facets are one coupled backend.
- **Mode 2 (late multi-item):** not fired — the four kinds are facets/pieces of one design, not independent items.
- **Mode 3 (MQ over-extension):** not fired — four canonical axes only.
- **Mode 4 (operation missed):** not fired — all operations emitted.
- **Mode 5/6 (MQ2 missing axes):** not fired — verdict + kinds + stance all present.
- **Mode 7 (2-shape violation):** not fired — every MQ is an identified-ambiguities-list or explicit-empty; no commitment (the design-vs-build openness is preserved, not adjudicated).
- **Mode 8 (axis conflation):** not fired — MQ3 holds WHAT-axis (design-vs-build, enforcement endpoint); MultiDepth holds WHY-axis (motivations).
- **Mode 9 (variant drift):** not fired — all five variants preserve the deliverable shape, span identified dimensions, honor the NOT-list (no generic RBAC, no member roles), stay within substrate.

**Friction:** low-moderate — the one genuinely load-bearing ambiguity is `design-vs-build` (does this run produce a finding or an implementation?). The traverse loop resolves it cleanly: it produces the DESIGN (the INVESTIGATE-FRONTIER finding); a build may follow at user request (as R1 did). Preserved as a variant, not a structural defect.

## Self-assessment verdict

**HIGH-PROCEED** — clean self-check (zero fires), low-moderate friction. The framing is well-grounded in the built substrate and the settled findings; the load-bearing `design-vs-build` openness is preserved (the loop yields the design; the build is a downstream option). Proceed to construct `_branch.md`.
