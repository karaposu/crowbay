# Sensemaking — the deferred role-authority backend

## User Input

Consume `surfacing.md` (10 regions + F-1…F-5). STRUCTURAL+PROCESS layer (the role schema/registry shape + the enforcement mechanism; the capability layer R1/R3 + the diamond are settled substrate; the BUILD is a downstream option). Build the stable role-authority MODEL SV1→SV6, grounded in the built capability layer + the diamond, preserving genuine decisions as flags. Resolve F-1 (schema: single nullable enum) · F-2 (registry: in-code role→cap, admin=all, total) · F-3 (enforcement: require_capability + decoupled 2-phase cutover) · F-4 (migration: OPERATOR_USER_IDS→admin, no lockout) · F-5 (M1 reconciliation + design scope). [Full SHOULD-BE / SHOULDN'T-BE / PRESERVE in the invocation.]

---

## SV1 — Baseline Understanding

Add a `role` column to the User model and check it in the gates instead of the operator list. Define which role can do what, and migrate the current operators over.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints (grounded in the built code):**
- C1 — `capabilities_for(user)` (in `src/services/capabilities.py`) is the SINGLE function that resolves a user's capability set. Today it branches on `is_operator` (flat `OPERATOR_USER_IDS`). It is the one swap-point.
- C2 — `GET /auth/me` returns the capability set; the UI gates on it. R4 must be a SOURCE-swap *under* `capabilities_for` — it must NOT change the `/me` shape or the `Capability` vocabulary (both settled in R1/R3).
- C3 — `ACTION_CAPABILITY` (built, R3) maps each gated action → the capability it needs. The new registry is the SISTER map: role → capabilities.
- C4 — the inline gates (`if operator.id not in settings.OPERATOR_USER_IDS`) live in 5 services (verdict, wallet, verification, clarifier_drafts, tasks-router) + `admin.require_operator`. These are the cutover surface.
- C5 — the roles diamond is SETTLED: admin (PLATFORM) / operator (MONEY) / moderator (WORK) / member (TG, NOT staff). The `User.role` enum must match it, not re-invent it.
- C6 — `is_system` is an existing User flag (the reserved platform account) — orthogonal to any staff role.

**Key Insights:**
- K1 — Because `capabilities_for` is the single swap-point (C1), **re-sourcing it from `User.role` makes `/me` + the whole UI gating role-correct WITHOUT touching a single inline gate.** The swap and the gate-cutover are SEPARABLE. This is the load-bearing sequencing insight.
- K2 — The registry is **role→capabilities**, the sister of the built **action→capability**. Composed, they are the full chain **role → caps → actions** — and that chain IS the structural-surface finding's action→role registry (M1) with the capability as the middle term.
- K3 — The **capability** is the stable gate-unit, not the role. A role's capability set can change (re-assign a capability); the action always needs the same capability. So gates should require a CAPABILITY, not a role — `require_capability(user, cap)`.
- K4 — At 4 roles + solo-founder scale, a **single nullable enum** suffices. Multi-role / generic RBAC / a DB permission table are all over-engineering — admin already = all capabilities, so the only "two-role" case collapses to admin.
- K5 — The migration's one hard requirement is **no lockout**: today's operators must keep full access through the swap. `OPERATOR_USER_IDS → role=admin` (founder-all) + an `is_operator` fallback to the flat list when `role is None` guarantees it.

**Structural Points:**
- S1 — `User.role`: a single nullable enum column (`admin` / `operator` / `moderator`; `None` = non-staff/member).
- S2 — `ROLE_CAPABILITIES: dict[Role, frozenset[Capability]]` — in-code, in `capabilities.py`, beside `ACTION_CAPABILITY`. admin → all 6; operator → {release_payment, view_dashboard}; moderator → {verify_proof, extract_attribute, view_dashboard}.
- S3 — `capabilities_for(user)` re-sourced: `ROLE_CAPABILITIES.get(user.role, frozenset())` (with the no-role fallback during transition).
- S4 — `require_capability(user, cap)` — the new gate helper; the inline flat gates migrate to it in Phase 2.

**Foundational Principles:**
- P1 — Mirror the built layer, don't rebuild it: re-source `capabilities_for`, add a sister registry, keep the `Capability` vocabulary + `/me` intact.
- P2 — Decouple the swap from the cutover: swap `capabilities_for` first (low-risk, makes the UI correct), cut the money-path gates over incrementally (high-care, one at a time).
- P3 — No lockout, ever: the migration + fallback must preserve founder-all through every intermediate state.
- P4 — Right-size: a single enum + an in-code dict for 4 roles; DB tables / multi-role / RBAC frameworks are graduations, not now.

**Meaning-Nodes:** the single swap-point (`capabilities_for`) · role→caps→actions (two composing maps) · capability-as-the-gate-unit · the decoupled 2-phase cutover · the no-lockout migration · single-nullable-enum.

### SV2 — Anchor-Informed Understanding

The naive "add a column and check it in the gates" misses three things. First, there's **one place** to swap (`capabilities_for`), and swapping it alone makes the UI role-correct — the gates can wait. Second, the registry isn't a new invention — it's the **sister of the built action→capability map**, and the two compose into the action→role registry a prior finding already designed. Third, the gate should check a **capability, not a role** (the capability is the stable unit). The schema is a single nullable enum; the work is a careful, decoupled cutover, not a column-add.

*Meta-inspection (H4/H5): "the swap-point", "role→caps→actions", "capability-as-gate-unit", "decoupled cutover" — real distinctions or gloss? Tested below. H5: the model is built from the whole built capability layer + the diamond, not a few examples — low specific-vs-pattern risk.*

---

## Phase 2 — Perspective Checking

- **Technical:** the swap is `capabilities_for` → read `user.role`, look up `ROLE_CAPABILITIES`. Adding the column is a migration (nullable, default None). The gates' Phase-2 cutover is mechanical (`if op.id not in OPERATOR_USER_IDS` → `require_capability(op, THE_CAP)`). No `/me` change. Low technical risk if sequenced.
- **Human/Operator:** the founder notices nothing at Phase 1 (they become `role=admin`, see everything — founder-all preserved). The first HIRE is when it pays off: grant `role=moderator` → their `/me` returns only {verify_proof, extract_attribute, view_dashboard} → their UI shows only the WORK lanes, and (after Phase 2) the money-path gates 403 them. Least-privilege, no founder friction.
- **Strategic/Long-term:** a single enum + in-code dict scales to the realistic staff size (a handful). If a real need for partial multi-role or runtime-editable permissions ever appears, the in-code dict graduates to a DB table WITHOUT changing `capabilities_for`'s consumers (it still returns a `frozenset[Capability]`). The capability-as-the-unit choice is what makes that graduation cheap.
- **Risk/Failure/Security:** the danger is LOCKOUT (a bad migration strips the founder's access) and DRIFT (the gate and the UI disagree). No-lockout is handled by `OPERATOR_USER_IDS→admin` + the `role is None → OPERATOR_USER_IDS` fallback. Drift is handled by the single source: `capabilities_for` feeds both `/me` (UI) and (post-Phase-2) `require_capability` (gates). The 2-phase cutover bounds blast radius — Phase 1 can't break a gate (it doesn't touch them).
- **Resource/Feasibility:** Phase 1 is tiny (one column + one migration + re-source one function + redefine `is_operator`). Phase 2 is N small mechanical edits (one per gated action) + tests. All in-code; no infra.
- **Definitional/Internal-consistency:** does "re-source `capabilities_for` from role" contradict R1's "operator ⇒ all"? No — it GENERALIZES it: today operator⇒all is the special case where the only role is admin-equivalent. After the swap, `ROLE_CAPABILITIES[admin] = all` reproduces founder-all exactly for the migrated operators. Consistent — the swap is a refinement of the same function, not a contradiction. And `require_capability` is consistent with R3's `ACTION_CAPABILITY` (it gates on the capability the map already names).
- **Frame-exit completeness (gating fires — inherited multi-value terms):** the inquiry inherits "role" (admin/operator/moderator/member/None) + "user" (staff/member/system) used across distinct registry rows. Existence-enumeration of "role" project-wide: (TYPE) staff role (`User.role`) vs `is_system` (a platform-account FLAG) vs marketplace participation (launcher/jumper — per-action, not stored). Role-assessment: `is_system` is load-bearing for the platform account BUT orthogonal to staff authority → re-locate (it stays a flag; `capabilities_for` for the system user is moot — it's not a dashboard login). The MEMBER referent is load-bearing for the marketplace but OUT of the staff-role frame → `User.role` is staff-only; a member's `role` is None. Verdict-rigor: the clean verdict "`User.role` is staff-only, `is_system` orthogonal" survives — members authenticate via TG and never carry a staff role; the system account isn't a person. Boundary holds.

### SV3 — Multi-Perspective Understanding

The model sharpens into: **a single nullable `User.role` enum (admin/operator/moderator; None=non-staff) feeding an in-code role→capability registry, swapped in under the one function `capabilities_for`, with a decoupled 2-phase cutover and a no-lockout migration.** Every perspective reinforced the single-swap-point + capability-as-the-unit + right-sized-schema shape. The one tension (does re-sourcing contradict R1's operator-all?) resolved cleanly: the swap GENERALIZES `capabilities_for`, reproducing founder-all for migrated admins. No perspective forced a multi-role or DB-table patch.

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 (F-1) — Single-role enum, or a multi-role set?
**Strongest counter-interpretation:** a real org has people who wear two hats (an operator who also moderates); a held SET of roles models that honestly, and generic RBAC is the "correct" general solution.
**Why the counter fails (structural grounds):** the capability set is what actually gates everything (R1/R3) — and a "two-hat" user's needs are exactly the UNION of their roles' capabilities. With **admin = all capabilities**, the only real two-hat case (someone who needs everything) is just `admin`. For any genuine partial-overlap need that isn't admin, the cheap move is a new role whose capability set is that union — still a single enum value. A held set adds join-logic to `capabilities_for` (union across roles) for a case that doesn't exist at 4-roles/solo-scale. Over-engineering with no present referent.
**Confidence:** HIGH (the capability layer makes role-union expressible as a single role's set; the diamond has no partial-overlap role today).
**Resolution:** `User.role` = a **single nullable enum** (`admin`/`operator`/`moderator`; `None` = non-staff). Roles are **disjoint capability sets**, with `admin`'s set = the union of all (so admin functionally covers everyone — a property of the registry, NOT a schema nesting relation). `is_system` stays an orthogonal flag.
**What is now fixed?** one role per user; the enum values = the diamond's three staff roles; None = non-staff.
**What is no longer allowed?** a held multi-role set; a generic RBAC role-bundle; a role hierarchy in the schema.
**What now depends on this choice?** the registry is keyed by a single role; `capabilities_for` does one lookup (no union logic); the migration sets one value.
**What changed in the model?** the schema collapsed from "a permissions system" to "one nullable enum + a lookup".
**PRESERVED flag:** multi-role is a **graduation** if a real staffer ever needs a partial-overlap that isn't admin and isn't worth a named role.

### Ambiguity 2 (F-2) — In-code registry or a DB permission table?
**Strongest counter:** a DB role/permission table is admin-editable at runtime (grant a capability without a deploy) — the "real" RBAC shape.
**Why it fails:** runtime-editable permissions are a feature for orgs that re-org frequently; at solo/handful scale the role→capability assignments change about as often as the code does, and version-controlling them (in-code, reviewable, diff-able, testable) is SAFER for a money tool than a mutable table an admin could misconfigure live. The in-code dict also mirrors the built `ACTION_CAPABILITY` exactly (one consistent pattern).
**Confidence:** HIGH (the safety + consistency argument is structural; the runtime-edit need has no present referent).
**Resolution:** an **in-code `ROLE_CAPABILITIES: dict[Role, frozenset[Capability]]`** in `capabilities.py`. Assignments: **admin → all 6**; **operator → {release_payment, view_dashboard}**; **moderator → {verify_proof, extract_attribute, view_dashboard}**. **Totality:** the union of all roles' sets = the full `Capability` vocabulary (a testable invariant, mirroring R3's exhaustiveness test).
**What is now fixed?** the registry is code; admin=all; the operator/moderator assignments; totality is enforced.
**What is no longer allowed?** a DB permission table now; a role whose caps aren't in the vocabulary; an orphan capability no role grants.
**What now depends on this choice?** `capabilities_for` reads this dict; a test asserts totality + that admin=all.
**What changed in the model?** the registry is a small, reviewed constant — the sister of `ACTION_CAPABILITY`.
**PRESERVED flags:** (1) the DB table is a **graduation**; (2) the home of **`resolve_clarifier_draft`** (operator edit-task vs moderator task-admission — lean operator, flag); (3) **`view_dashboard` as a baseline** every staff role holds (lean yes — any staffer may see the console).

### Ambiguity 3 (F-3) — Gate on capability or on role; big-bang or decoupled?
**Strongest counter:** `require_role(user, "operator")` reads naturally and is simpler than threading capabilities; and swapping everything at once is "cleaner" than a two-phase transition.
**Why it fails (structural grounds):** (a) gating on a ROLE hard-codes the role→action coupling at every call-site — re-assigning a capability later means hunting every `require_role`; gating on the CAPABILITY (the stable unit the action needs) keeps the role→cap mapping in ONE place (the registry). (b) Big-bang is the risky path: it touches the money-path gates AND the swap in one change — a bug locks out or mis-gates a payment. The decoupled path makes Phase 1 (the swap) provably unable to break a gate (it doesn't touch them).
**Confidence:** HIGH (the single-source + blast-radius arguments are structural).
**Resolution:** **`require_capability(user, cap)`** is the gate unit. The cutover is **decoupled into 2 phases**: **Phase 1** = re-source `capabilities_for` from `User.role` (→ `/me` + UI role-correct; gates untouched; redefine `is_operator` = has-any-staff-role for backward-compat so `require_operator` keeps working). **Phase 2** = migrate the inline `OPERATOR_USER_IDS` gates to `require_capability` one action at a time, each with its test.
**What is now fixed?** the gate unit = capability; the 2-phase order; `is_operator` redefined as has-staff-role.
**What is no longer allowed?** a big-bang gate rewrite; gating on a bare role string at call-sites.
**What now depends on this choice?** Phase 1 ships independently of Phase 2; each gate cutover is isolated + tested.
**What changed in the model?** the "swap" became a sequenced transition with a safe first step, not a single risky edit.

### Ambiguity 4 (F-4) — How does the migration avoid lockout?
**Strongest counter:** just backfill `role=admin` for the operator list and delete `OPERATOR_USER_IDS` — clean.
**Why it's risky:** if the backfill races the `is_operator` redefinition (or a config/data mismatch leaves someone with `role=None`), a deploy could strip access mid-transition. A money tool can't risk locking out its only operator.
**Confidence:** HIGH.
**Resolution:** the migration backfills **`role=admin` for every current `OPERATOR_USER_IDS` member** (founder-all preserved; the founder = the first admin). Plus a **safety net:** `is_operator(user)` returns true when `user.role` grants staff capability OR (`user.role is None` AND `user.id in OPERATOR_USER_IDS`) — so the flat list remains a fallback until every staffer has a role. No intermediate state removes access.
**What is now fixed?** OPERATOR_USER_IDS members → admin; the no-role→flat-list fallback; founder=first admin.
**What is no longer allowed?** a migration step that can strip access; deleting OPERATOR_USER_IDS before all staff have roles.
**What now depends on this choice?** the cutover order is safe at every step.
**What changed in the model?** the migration is a no-lockout transition with a fallback, not a backfill-and-delete.
**PRESERVED flag:** **retire vs keep `OPERATOR_USER_IDS`** after everyone has a role — lean KEEP as a break-glass/bootstrap fallback (a config-level emergency admin).

### Ambiguity 5 (F-5) — Is this the design, or the build?
**Strongest counter:** the prior routes (R1) were built; "lets do this one" means build it.
**Why it resolves to design-first (with build optional):** R4's route engagement-type is INVESTIGATE-FRONTIER (open the concept), and the backend touches the money path — it warrants a settled design before code. The traverse loop's product is the design/finding; the build can follow at user request exactly as R1's design preceded R1's build.
**Confidence:** HIGH (the loop's nature + the money-path risk).
**Resolution:** **this loop produces the DESIGN** (schema + registry + enforcement + 2-phase cutover + migration). The **BUILD** (the column + migration + `ROLE_CAPABILITIES` + `require_capability` + the gate cutover + tests) is a downstream option.
**What is now fixed?** the deliverable = the design; the build is explicitly optional/next.
**M1 reconciliation (fixed):** `ACTION_CAPABILITY` (action→cap) + `ROLE_CAPABILITIES` (role→cap) TOGETHER realize the structural-surface finding's action→role registry (M1) — the capability is M1's middle term. Feed this back to that finding.

### SV4 — Clarified Understanding

The role-authority backend is **a single nullable `User.role` enum (admin/operator/moderator; None=non-staff; `is_system` orthogonal) feeding an in-code `ROLE_CAPABILITIES` registry (admin=all, total over the 6 capabilities), swapped in under the one function `capabilities_for`, enforced by `require_capability` (the stable gate-unit), via a decoupled 2-phase cutover (swap `capabilities_for` first → /me+UI correct; cut the inline gates over incrementally) and a no-lockout migration (`OPERATOR_USER_IDS`→admin + a role-None fallback).** Five ambiguities resolved (all HIGH). The built `ACTION_CAPABILITY` + the new `ROLE_CAPABILITIES` compose into the structural finding's M1 registry. Preserved flags: multi-role (graduation), DB registry (graduation), `resolve_clarifier_draft` home, `view_dashboard` baseline, retire-vs-keep `OPERATOR_USER_IDS`, design-vs-build (this loop = design).

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed:**
- `User.role` = single nullable enum (admin/operator/moderator; None=non-staff); `is_system` orthogonal.
- `ROLE_CAPABILITIES` in-code dict (sister of `ACTION_CAPABILITY`); admin=all; operator={release_payment, view_dashboard}; moderator={verify_proof, extract_attribute, view_dashboard}; total over the 6 capabilities.
- `capabilities_for` re-sources from `user.role` (the single swap-point); `/me` + the `Capability` vocabulary unchanged.
- `require_capability(user, cap)` = the gate unit; the decoupled 2-phase cutover (swap first, gates incrementally); `is_operator` redefined = has-any-staff-role (with the role-None → `OPERATOR_USER_IDS` fallback).
- the no-lockout migration: `OPERATOR_USER_IDS`→`role=admin`; founder=first admin.
- M1 reconciliation: `ACTION_CAPABILITY` + `ROLE_CAPABILITIES` = the action→role registry.

**Eliminated:** a multi-role held set; generic third-party RBAC; a DB permission table (now); a big-bang gate rewrite; `require_role`-on-bare-strings at call-sites; member-facing roles; a `/me`-contract change; re-opening the diamond/vocabulary.

**Viable (open flags):** multi-role (graduation); DB registry (graduation); `resolve_clarifier_draft` home (operator vs moderator); `view_dashboard` baseline-for-all-staff; retire-vs-keep `OPERATOR_USER_IDS`; design-vs-build.

### SV5 — Constrained Understanding

The model is a **single nullable enum + an in-code role→capability registry, swapped under one function, enforced on capabilities, cut over in two safe phases, migrated without lockout.** The open flags are isolated and gate nothing structural — they are graduation choices (multi-role, DB table), one assignment placement (`resolve_clarifier_draft`), one baseline (`view_dashboard`), one config-lifecycle (`OPERATOR_USER_IDS`), and the design-vs-build scope.

---

## Phase 5 — Conceptual Stabilization

Model fit: every perspective (technical/operator/security/strategic/feasibility/definitional/frame-exit) reinforced the single-swap-point + capability-as-the-unit + right-sized-schema + decoupled-cutover + no-lockout shape; no perspective forced a multi-role or DB-table patch. The one genuine tension (does re-sourcing contradict R1's operator-all?) resolved cleanly as a GENERALIZATION (admin=all reproduces founder-all), not a model break. No Accommodation trigger.

### SV6 — Stabilized Model

**The role-authority backend is a single nullable `User.role` enum feeding an in-code role→capability registry, swapped in under the one function `capabilities_for`, enforced on capabilities, via a decoupled two-phase cutover and a no-lockout migration.**

1. **The schema (answers "what is User.role").** A **single nullable enum** column — `admin` / `operator` / `moderator`; `None` = a non-staff user (a member authenticating but not staff). One role per user. `is_system` stays a separate, orthogonal flag (the platform account, not a staff role). Roles are disjoint capability sets, but `admin`'s set is the union of all — so admin functionally covers everyone without any schema-level hierarchy. (Multi-role is a graduation with no present need.)

2. **The registry (answers "which role can do what").** An **in-code `ROLE_CAPABILITIES: dict[Role, frozenset[Capability]]`** in `src/services/capabilities.py`, beside the built `ACTION_CAPABILITY` — its sister map. Assignments, grounded in the diamond: **admin → all six capabilities**; **operator → {release_payment, view_dashboard}** (+ resolve_dispute when built); **moderator → {verify_proof, extract_attribute, view_dashboard}**. A **totality** invariant (testable, like R3's): the union of the roles' sets equals the full `Capability` vocabulary. (A DB-backed admin-editable table is a graduation.)

3. **The swap (answers "how capabilities_for re-sources").** `capabilities_for(user)` changes its SOURCE from the flat `is_operator` to `ROLE_CAPABILITIES.get(user.role, frozenset())`. This is the single pivot — it makes `/auth/me` and the entire UI gating role-correct. The `Capability` vocabulary and the `/me` shape do not change (R4 is a source-swap, not a contract rewrite). This generalizes R1's "operator ⇒ all": after migration `ROLE_CAPABILITIES[admin] = all`, so migrated operators keep founder-all exactly.

4. **The enforcement + the cutover (answers "how the gates change").** The gate unit is **`require_capability(user, cap)`** — the action gates on the capability it NEEDS (stable), not a role string (whose capabilities can change). The cutover is **decoupled into two phases**: **Phase 1** swaps `capabilities_for` (above) and redefines `is_operator(user)` = has-any-staff-role, so `require_operator` and the existing inline gates keep working — *Phase 1 cannot break a gate because it doesn't touch them*. **Phase 2** migrates each inline `OPERATOR_USER_IDS` gate to `require_capability` one action at a time, each with its own test. The swap ships independently of the cutover.

5. **The migration (answers "how nothing breaks").** A data migration backfills **`role=admin` for every current `OPERATOR_USER_IDS` member** (founder-all preserved; the founder is the first admin). A **safety net** keeps `is_operator` falling back to `OPERATOR_USER_IDS` membership whenever `role is None`, so no intermediate state can lock anyone out. (`OPERATOR_USER_IDS` is kept as a break-glass fallback — retiring it is a later flag.)

6. **The cross-finding reconciliation.** The built `ACTION_CAPABILITY` (action→capability) and the new `ROLE_CAPABILITIES` (role→capability) **together realize** the structural-surface finding's action→role registry (M1) — the capability is M1's middle term. The full authority chain is **role → capabilities → actions**, two composing maps. This feeds back as a refinement to that finding.

**Difference from SV1:** SV1 saw "add a column and check it in the gates." SV6 sees a **single-swap-point transition**: one nullable enum, an in-code sister registry, re-sourcing the *one* function `capabilities_for` (which alone makes the UI correct), gating on capabilities not roles, cutting the money-path gates over *incrementally* behind that swap, and migrating with a *no-lockout* fallback — a sequenced, low-risk source-swap, not a column-add-and-gate-edit.

**Preserved OPEN decisions (flags):** (1) multi-role held set (graduation — no present need); (2) DB-backed registry (graduation); (3) the home of `resolve_clarifier_draft` (operator edit-task vs moderator task-admission — lean operator); (4) `view_dashboard` as a baseline every staff role holds (lean yes); (5) retire vs keep `OPERATOR_USER_IDS` after full role coverage (lean keep as break-glass); (6) design-vs-build (this loop fixes the design; the build is the downstream option).

**Saturation:** perspective-saturated (technical/operator/security/strategic/feasibility/definitional/frame-exit converged on the single-swap-point capability-sourced model; no new anchor TYPES in the last two). Ambiguity-resolution ratio: 5/5 frontier ambiguities resolved (all HIGH), 6 flags OPEN. SV1→SV6 delta: large (column-add-and-gate-edit → a decoupled single-swap-point transition with a no-lockout migration). Anchor diversity: constraints (built code) + insights + structural points + principles + meaning-nodes from ≥6 perspectives.
