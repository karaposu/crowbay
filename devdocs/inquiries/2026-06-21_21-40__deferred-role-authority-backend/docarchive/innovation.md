# Innovation — the deferred role-authority backend

## User Input

`devdocs/inquiries/2026-06-21_21-40__deferred-role-authority-backend/_branch.md` + consume `sensemaking.md` + `decomposition.md` + `surfacing.md`. STRUCTURAL+PROCESS layer — non-obvious MOVES/REFRAMES on the role-authority MODEL (P1 schema / P2 registry / P3 swap-keystone / P4 enforcement-cutover / P5 backward-compat / P6 migration / P7 M1-reconciliation). Sharpen/harden/right-size; grounded in the built capability layer (R1/R3) + DB-migration / auth prior-art. Do NOT re-open the diamond, the capability vocabulary, or the /me contract. Seven mechanism-targets: M1 the single-swap-point · M2 the capability as the middle term · M3 the decoupled cutover as expand/contract · M4 is_operator's redefinition · M5 the no-lockout fallback as permanent break-glass · M6 contrarian-reject (generic RBAC / require_role) · M7 the totality invariant as a contract test. Each generic/focused/contrarian + 5-test + Inherited Frame Audit + assembly check. Save innovation.md.

---

## Phase 1 — Seed

**Seed (type: dissatisfaction + collision).** The SV6 model is correct but the *framing* a plain build would inherit is "add RBAC to the dashboard" — which summons a permissions framework, a DB table, multi-role sets, a big-bang gate rewrite. The seed is the gap between that heavy framing and what R4 *actually is*: re-sourcing one function the prior route deliberately left as a seam. The decomposition handed up the spine (P3 the swap) + the load-bearing hidden coupling (P3-without-P5 = lockout) + the 2-phase = the dependency order. Innovation sharpens HOW each piece is framed so the build is *small and safe*, not *a permissions system*.

**Methodology-mode consideration (seed-time, fires once).**
- **Inherited mode:** *Standard default* (balanced 4G+3F). The seed says "sharpen/harden/right-size" + names seven targets spanning Generators (combination, domain-transfer, absence-recognition) and Framers (lens-shift, constraint-manipulation, inversion). It elaborates a committed direction (SV6), so the stance is "produce ship-ready reframes," not "challenge the frame."
- **Alternative mode named:** *Contrarian-rethink (Framer-weighted).* Under it, innovation would treat "single-swap-point, not RBAC" as a candidate to invalidate and lead with the generic-RBAC inversion.
- **What follows under the alternative:** the run would re-litigate the right-sizing (RBAC? DB table? multi-role?) that sensemaking already resolved HIGH — re-opening settled ground. That contrarian work is warranted but *scoped*, which is exactly what M6 does.
- **Decision:** **default (Standard).** Run the seven targets as sharpen/harden/right-size, with the contrarian stance *localized to M6* + the Inherited Frame Audit. *Mode confirmed: Standard default; contrarian isolated to M6.*

**Production-task framing.** The seed is a piece-list (P1–P7 → the seven targets map onto pieces). Several targets are **meta-decision pieces** committing a *framing-semantic* the rest operates under (M1 "it's a one-function swap, not RBAC"; M2 "compose through the capability"; M3 "it's expand/contract"; M5 "the fallback is permanent break-glass"; M7 "totality is a CI invariant"). Per the Piece-Level Inversion Rule, each gets an explicit **contrarian (inversion) candidate** naming its reversed assumption — delivered as the third variant per mechanism.

---

## Phase 2 — Generate

Each target → **generic** (the move) · **focused** (the sharp, code-grounded form) · **contrarian** (the piece-level inversion — names the reversed assumption, tested not assumed-to-win).

### M1 — The Single-Swap-Point  *(Combination + Lens Shift)*

- **Generic.** The whole transition reduces to re-sourcing one function.
- **Focused.** `capabilities_for(user)` is a **seam R1 deliberately created** — a function whose body was written to be the one place capabilities resolve. R4 doesn't "add RBAC"; it **changes one function's data source** (`is_operator`-branch → `ROLE_CAPABILITIES[user.role]`). The minimal diff that makes `/auth/me` and the *entire* UI role-correct is that one function body + a column + a dict. The "permissions system" framing collapses to **"a function reads a column instead of a list."** Leverage a plain "build RBAC" reading misses: there is *nothing to build* on the read-side beyond the column, the dict, and the one-line re-source — the UI, the `/me` contract, and the `Capability` vocabulary are untouched.
- **Contrarian (piece-level inversion).** *Reversed assumption: "the swap is necessary + minimal."* Could `capabilities_for` stay flat while `User.role` just *annotates* (display-only)? **Test → confirms necessity:** without re-sourcing, `/me` can't be role-scoped — a moderator's UI would still show founder-all (every capability), defeating the whole point. The swap IS the irreducible core; the inversion proves it's not removable, and there's no *smaller* change that role-scopes the read-side. → swap survives as the irreducible keystone.

### M2 — The Capability as the Middle Term  *(Domain Transfer ← relational composition / indirection)*

- **Generic.** `role→caps→actions` is two maps, not one.
- **Focused.** `ROLE_CAPABILITIES` (role→cap) **composed with** the built `ACTION_CAPABILITY` (action→cap) gives the full authority chain. The **capability is the stable middle term** that decouples two independent kinds of change: *role-churn* (re-assign which capabilities a role grants — edit `ROLE_CAPABILITIES`) and *action-gating* (an action always needs the same capability — `ACTION_CAPABILITY` is fixed by what the action does). So gating on the **capability** (`require_capability`) means **re-assigning a role's capabilities NEVER touches a gate.** This realizes the structural-surface finding's action→role registry (M1) as a **composition through the capability**, not a single action→role table.
- **Contrarian (piece-level inversion).** *Reversed assumption: "compose through the capability."* Collapse the two maps into one direct **role→action** table (M1 literally). **Test → REJECT:** a role→action table is N×M (roles × actions) and must change when *either* roles *or* actions change; the capability-middle-term factors it into role→cap (small) + cap→action (small, already built), each evolving independently. It's the same win as a normalized schema over a denormalized join table. → composition wins; the contrarian names *why* (avoid the N×M coupling).

### M3 — The Decoupled Cutover as Expand/Contract  *(Domain Transfer ← parallel-change / strangler DB migration)*

- **Generic.** The 2-phase cutover is a known migration pattern.
- **Focused.** It **IS expand/contract** (parallel-change / strangler-fig): **EXPAND** — add `User.role` + `ROLE_CAPABILITIES` + swap `capabilities_for`; both authority sources coexist (via P5's fallback). **MIGRATE** — cut the inline `OPERATOR_USER_IDS` gates to `require_capability` one at a time. **CONTRACT** — narrow/retire `OPERATOR_USER_IDS`. Domain-transferring the pattern imports its **guarantees**: every intermediate state is *deployable + reversible*; each step independently shippable and revertible; no big-bang. The ad-hoc "2-phase" gets a named, known-safe shape with a literature behind it.
- **Contrarian (piece-level inversion).** *Reversed assumption: "gradual expand/contract."* Big-bang — swap + cut all gates + drop `OPERATOR_USER_IDS` in one deploy. **Test → REJECT for a money tool:** big-bang couples the swap to the gate-cutover, so a single bug locks out the operator or mis-gates a payment with no safe per-step rollback. Expand/contract's *reversibility per step* is the entire value. → gradual wins; the contrarian sharpens the WHY (per-step reversibility on the money path).

### M4 — `is_operator`'s Redefinition  *(Lens Shift)*

- **Generic.** The predicate name stays; its meaning generalizes.
- **Focused.** `is_operator`'s **meaning** generalizes from "in the flat list" → "has any staff role" (with the flat-list fallback), while its **name + signature stay** — so every existing caller (`require_operator`, the inline gates) keeps working while the meaning is re-sourced *underneath them*. This **mirrors `capabilities_for`'s re-source exactly**: the run re-sources **two predicates under their callers** (`capabilities_for` + `is_operator`). The generalizable seam is *"re-source under the callers"* — change a function's data source without touching a single call-site. That seam is what lets EXPAND not touch the gates.
- **Contrarian (piece-level inversion).** *Reversed assumption: "keep `is_operator`, redefine it (permanently)."* Delete `is_operator`; make every caller use `require_capability` directly. **Test → REFINE (it's a lifecycle, not a permanent state):** deleting it in EXPAND = touching all the gates = big-bang (rejected by M3). But MIGRATE *does* move gates off it, and CONTRACT *does* reduce it. So `is_operator` has a lifecycle: **redefined in EXPAND (the bridge) → bypassed in MIGRATE → reduced to break-glass-only in CONTRACT.** The inversion clarifies that the redefinition is a *transitional bridge whose role shrinks*, not a forever-fixture. → survives as refined (a lifecycle).

### M5 — The No-Lockout Fallback as Permanent Break-Glass  *(Absence Recognition + Constraint Manipulation)*

- **Generic.** The `role=None → OPERATOR_USER_IDS` fallback is a migration safety net.
- **Focused.** Absence-recognized: a plain RBAC build **omits a break-glass path** — if the role data is wrong, empty, or corrupted, you're locked out of your own *money* tool with no recovery. So reframe the fallback as **permanent**: **keep `OPERATOR_USER_IDS` as a config-level break-glass admin** that grants admin capabilities when `role is None` (or as an override), working even if the DB role data is bad. Reframe CONTRACT: not "retire `OPERATOR_USER_IDS`" but **"narrow it to break-glass-only"** (it grants admin when no role is set; it never overrides a *set* role). This is what a money/trust tool needs that a generic RBAC build skips.
- **Contrarian (piece-level inversion, Constraint REMOVE + ADD).** *Reversed assumption (REMOVE the constraint): "keep the config break-glass."* Retire `OPERATOR_USER_IDS` fully at CONTRACT (a pure role model). **Test → REJECT at solo scale:** a config break-glass is cheap insurance against a role-data bug locking out the *only* admin; removing it deletes a safety net for ~no benefit. *(ADD-direction alternative:* enforce a **"≥1 admin always exists" invariant** instead of the config fallback. **Test → graduation:** the never-zero-admins invariant is the "right" pure-RBAC safety, but it's more machinery than a config list at solo scale.) → keep the config break-glass now; flag the never-zero-admins invariant as the graduation when the config list feels primitive.

### M6 — Contrarian-to-Test-and-Reject  *(Inversion — the localized contrarian stance)*

- **Inversion A — "use a generic RBAC framework / a DB permission table / multi-role held sets."** **Test → REJECT.** Over-engineering for a 4-role solo-founder marketplace: the single nullable enum + in-code dict is right-sized; `admin = union` collapses the only real multi-role case (someone who needs everything is just admin); a DB permission table adds a *mutable, live-misconfigurable* surface a money tool specifically doesn't want (an admin could strip `release_payment` from operator at runtime and break payouts). The rejection *names why simple is correct*, not merely smaller.
- **Inversion B — "gate on `require_role`, not `require_capability`."** **Test → REJECT.** Role-churn (re-assigning a role's capabilities) would break every role-gate scattered at the call-sites; the **capability is the stable unit** (M2). Confirms `require_capability`.
- **Depth-check / re-invert on A — "what if ZERO roles (stay flat forever)?"** → system-level: the flat gate is *fine* until the first hire; the role model's existence is justified *only* by delegation (a moderator who can't touch money). So the role model is correctly **DEFERRED until the first hire** (the build trigger) — designing now, building at first hire, is right. **Convergence:** the inversion of "build RBAC now" lands on the model's own deferral.

### M7 — The Totality Invariant as a Contract Test  *(Domain Transfer ← the built R3 exhaustiveness test)*

- **Generic.** `ROLE_CAPABILITIES` should be exhaustive.
- **Focused.** Give the **role registry the same exhaustiveness guard as the action registry** (R3's `test_gating_model_exhausts_the_capability_vocabulary`). Two invariants: **(i)** `union(role caps) == the full Capability vocabulary` (no capability exists that *no* role can grant — else it's a capability no staffer can ever exercise); **(ii)** `admin == that union` (admin can never silently lose a capability — admin must always be able to do everything). A test mirroring R3's. So **both** registries (action→cap and role→cap) are CI-guarded for totality — the role registry can't drift into an orphaned or admin-shorted state.
- **Contrarian (piece-level inversion).** *Reversed assumption: "the role registry must be fully total."* Maybe a capability *should* exist that no current role grants — a **forward capability** (e.g., `resolve_dispute` once the action is built but before any role is assigned it). **Test → REFINE:** a forward capability is a legitimate temporary orphan. So split the invariant by strength: the **hard** invariant is **`admin == union`** (admin is *never* locked out of any capability — the load-bearing guard); the **soft** guard is "no orphan" (every capability granted by ≥1 role), which may carry a documented forward-capability exception. → survives as refined: `admin == union` is the CI-hard invariant; full-totality is the soft guard with a forward-capability carve-out.

---

## Inherited Frame Audit

*(After Phase 2 Generate, before Phase 3 Test — scan the candidate set for un-challenged inheritance.)*

**Step (i) — Seed's central assumption.** From sensemaking SV6: **"the role-authority backend is a single-swap-point transition (re-source one function), NOT a permissions system."** Sub-assumptions: *compose-through-the-capability* (M2); *expand/contract gradual* (M3); *permanent break-glass* (M5); *right-sized single-enum schema* (M6).

**Step (ii) — Piece-level commitments.** Meta-decision targets + load-bearing commitments: M1 *(framing: one-function swap, not RBAC)* · M2 *(framing: compose through the capability)* · M3 *(framing: it's expand/contract)* · M5 *(framing: the fallback is permanent break-glass)* · M7 *(evaluation-criterion: totality is a CI invariant)*.

**Step (iii) — Challenge scan.**
- *Central assumption (single-swap-point, not RBAC):* **explicitly challenged** by **M6-A** (tests generic RBAC / DB table / multi-role and rejects it) + **M1's contrarian** (tests whether the swap is even necessary). ✓
- *compose-through-the-capability:* challenged by **M2's contrarian** (tests the collapse to a role→action table). ✓
- *expand/contract gradual:* challenged by **M3's contrarian** (tests big-bang). ✓
- *permanent break-glass:* challenged by **M5's contrarian** (tests full-retire + the never-zero-admins alternative). ✓
- *totality-as-invariant:* challenged by **M7's contrarian** (tests the forward-capability orphan). ✓
- *each meta-decision piece* carries its own named-assumption contrarian, tested. ✓

**Step (iv) — Firing condition.** Every seed-level and piece-level commitment has an explicit, tested challenge in the candidate set. **The audit does NOT fire.** (M6 + each per-piece contrarian supply the challenges; the contrarian work the methodology-mode decision localized to M6 + the audit did its job — the frame was challenged without dissolving the run.) *No override needed.*

---

## Phase 3 — Test

Per-target 5-test (novelty / scrutiny / fertility / actionability / mechanism-independence) was run through the generic→focused→contrarian collapse. Consolidated verdicts on the load-bearing survivors:

| Output | Novelty | Scrutiny survival | Fertility | Actionability | Mech-independence | Verdict |
|---|---|---|---|---|---|---|
| **M1 single-swap-point** | reframes "build RBAC" → "re-source one function" | survives (the inversion proved the swap irreducible) | high — sets the whole transition's shape | yes — a one-function body + column + dict | combination + lens-shift converge | **SURVIVE** |
| **M2 capability-middle-term** | the role→cap ∘ cap→action composition | survives (the role→action-table collapse rejected as N×M) | high — decouples role-churn from gates | yes — `require_capability` + the two maps | domain-transfer + the audit's eval-criterion converge | **SURVIVE** |
| **M3 expand/contract** | names the cutover as a known-safe pattern | survives (big-bang rejected — no per-step rollback) | high — the migration's named shape | yes — EXPAND→MIGRATE→CONTRACT steps | domain-transfer + the decomposition's 2-phase converge | **SURVIVE** |
| **M4 is_operator lifecycle** | the re-source-under-callers seam (×2 predicates) | survives (delete-now rejected; it's a bridge) | medium-high — clarifies the predicate's lifecycle | yes (redefine in EXPAND) | lens-shift + the M3 phases converge | **SURVIVE (refined → lifecycle)** |
| **M5 permanent break-glass** | absence-recognized (RBAC omits break-glass) | survives (full-retire rejected; net safety for a money tool) | high — a hardening a plain build skips | yes — keep + narrow OPERATOR_USER_IDS | absence-recognition + constraint REMOVE/ADD converge | **SURVIVE (refined) + DEFER (never-zero-admins)** |
| **M6-A reject generic-RBAC** | — (confirms right-sizing) | n/a (rejection) | names *why* simple is correct (mutable-misconfig surface) | confirms the single-enum + in-code dict | inversion + depth-check converge on the deferral | **REJECT-as-designed (frame-confirming)** |
| **M6-B reject require_role** | — (confirms the gate unit) | n/a (rejection) | fixes the gate unit | `require_capability` | inversion + M2 converge | **REJECT-as-designed** |
| **M7 totality invariant** | the role registry gets R3's exhaustiveness guard | survives (forward-capability split: admin==union hard, no-orphan soft) | high — a CI guard on the role map | yes — a test mirroring R3's | domain-transfer + the contrarian refine converge | **SURVIVE (refined → hard admin==union / soft no-orphan)** |

### Assembly check

*"Do single-swap-point (M1) + capability-middle-term (M2) + expand/contract (M3) + no-lockout-fallback (M5) compose into a coherent SAFE-MIGRATION?"* — **Yes, and they produce an emergent that none has alone.**

**The composed transition:** R4 is **a single reversible pivot guarded by a permanent break-glass.**
- The **pivot** = re-sourcing `capabilities_for` (M1) — one function, the minimal diff.
- It is **reversible + gradual** because it's **expand/contract** (M3) — every step deployable and revertible.
- It is **correct-by-composition** because the **capability is the middle term** (M2) — role-churn never touches a gate.
- It is **safe-against-its-own-data** because the fallback is a **permanent break-glass** (M5) — bad/empty role data never locks out.
- And it is **drift-guarded** because **both** registries carry totality invariants (M7) and **both** predicates are **re-sourced under their callers** (M1 `capabilities_for` + M4 `is_operator`).

**Emergent one-liner (the headline):** **R4 is not "build RBAC" — it is "exercise the seam R1 left": re-source one function from a column-plus-dict, behind an expand/contract migration, guarded by a permanent break-glass, with both authority maps CI-totality-guarded.** This "one reversible pivot, not a permissions system" property exists only at the intersection of M1+M2+M3+M5 — no single reframe yields it. It is the sharpest statement of the whole design.

**Compose-point tension (surfaced, not a defect):** M4 (`is_operator` redefined) vs M5 (`OPERATOR_USER_IDS` as permanent break-glass) — both touch the flat gate. Resolution: `is_operator`'s fallback branch (`role is None → OPERATOR_USER_IDS`) *is* the break-glass path. They compose into one predicate with two sources: `is_operator = has-staff-role OR (role is None AND in-the-break-glass-list)`. One predicate, the second source being the permanent break-glass. Coherent.

### Axis coverage check

| Axis | Variant present |
|---|---|
| Schema shape (single-enum ↔ multi-role / RBAC) | M6-A + M1's contrarian |
| Gating unit (capability ↔ role) | M2 + M6-B |
| Migration shape (gradual ↔ big-bang) | M3 + its contrarian |
| Fallback (permanent break-glass ↔ retire / never-zero-admins) | M5 + its contrarian |
| Predicate re-source (is_operator lifecycle) | M4 + its contrarian |
| Totality (hard admin==union ↔ soft no-orphan) | M7 + its contrarian |
| Swap necessity (re-source ↔ annotate-only) | M1's contrarian |

No relevant axis is left un-varied; the single-axis-inheritance bias is countered.

---

## Survivors & Dispositions

- **ACTIONABLE (multi-mechanism convergent, design-now):** M1 single-swap-point · M2 capability-middle-term · M3 expand/contract framing · M4 `is_operator` lifecycle · M5 permanent break-glass · M7 totality invariant (admin==union hard).
- **DEFERRED with revival trigger:** M5's **never-zero-admins invariant** (*trigger: when the config break-glass list feels primitive / a second admin exists*) · M7's **full no-orphan totality** (*trigger: when a forward capability lands without a role — until then admin==union suffices*).
- **REJECT-as-designed (frame-confirming):** M6-A generic-RBAC / DB-table / multi-role · M6-B `require_role`.
- **EMERGENT (assembly):** the **single reversible pivot guarded by a permanent break-glass** — the synthesizing headline; carry to Critique/Routelister.

**Headline for downstream:** the literal SV6 model ("re-source `capabilities_for` from a role enum + an in-code registry, behind a 2-phase cutover, with a no-lockout migration") sharpens into **"R4 is one reversible pivot, not a permissions system"**: the pivot is `capabilities_for` (M1); it's an **expand/contract** migration (M3) so every step is reversible; correctness is **by composition through the capability** (M2) so role-churn never touches a gate; it's **safe-against-bad-data** via a **permanent break-glass** (M5); and **both** authority maps are **CI-totality-guarded** (M7) with **both predicates re-sourced under their callers** (M1+M4).

---

## Telemetry

- **Generators applied:** 4 / 4 (Combination [M1] · Domain Transfer [M2/M3/M7] · Absence Recognition [M5] · Extrapolation [M6 depth-check / M5 + M7 deferrals — trend-extended to first-hire / forward-capability]).
- **Framers applied:** 3 / 3 (Lens Shifting [M1/M4] · Constraint Manipulation [M5 REMOVE+ADD] · Inversion [M6 + every piece-level contrarian]).
- **Convergence:** **YES** — ≥3 mechanisms converge on the emergent *single reversible pivot guarded by a permanent break-glass* (M1 + M2 + M3 + M5 assemble it; M6's depth-check independently lands on the deferral the model already commits).
- **Survivors tested:** 8 / 8 load-bearing outputs through the 5-test table + assembly + axis-coverage.
- **Per-piece mechanism log:** M1:[combination, lens-shift, inversion] · M2:[domain-transfer, inversion] · M3:[domain-transfer, inversion] · M4:[lens-shift, inversion] · M5:[absence-recognition, constraint-REMOVE, constraint-ADD] · M6:[inversion×2 + depth-check] · M7:[domain-transfer, inversion].
- **Meta-decision-piece classification:** M1/M2/M3/M5/M7 = meta-decision (framing-semantic / evaluation-criterion). M4 = framing-semantic (the seam pattern). M6 = inversion-native.
- **Piece-level Inversion compliance:** M1 · M2 · M3 · M4 · M5 · M7 all satisfied (each has a named-assumption contrarian, tested, not auto-won). M5 both-direction (REMOVE + ADD) satisfied.
- **Inherited Frame Audit:** did NOT fire (central assumption + each sub-assumption + each meta-decision commitment has an explicit, tested challenge — M6 + the per-piece contrarians).
- **Failure modes observed:** none. (Not single-mechanism: 7 mechanisms. Not early-frame-lock: every survivor refined by its inversion — M4/M5/M7 explicitly. Not survival-bias: M6 forced the reject-direction; the contrarians forced the challenge-direction into the set. Not premature-evaluation: generate-then-test held.)
- **Overall: PROCEED** — full coverage (4G + 3F), convergence on the emergent assembly, all survivors tested, all meta-decision pieces inversion-compliant, audit clean.
