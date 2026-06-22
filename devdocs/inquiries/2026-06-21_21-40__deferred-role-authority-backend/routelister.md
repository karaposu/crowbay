# Routelister — the deferred role-authority backend (onward route-field)

## User Input

**territory:** this inquiry's artifacts (`_branch.md` + the six discipline outputs). **goal:** turn the settled role-authority backend DESIGN into onward directions — the design decisions to confirm, the 2-phase build (when revived at first-hire) with the CRITIQUE-CORRECTED coupling, and the cross-finding reconciliation. The BUILD stays deferred (no first hire yet, solo founder, points-scale), so the field is mostly **confirm / seed / reconcile + the corrected build-plan**, not build-now. The concluded model (post-critique): R4 = a **one-caller read-side PIVOT** (`capabilities_for`→`User.role`) over **pre-decoupled** money-path gates that migrate individually, guarded by a **permanent config break-glass** — an EXPAND/CONTRACT migration. The critique's key correction: the decomposition's "swap-without-P5 locks out the inline gates" is FACTUALLY WRONG (the money-path gates read `OPERATOR_USER_IDS` directly; `capabilities_for` has one caller, `/me`) — the swap touches only `/me`; the gates migrate individually in Phase 2; the narrow Phase-1 risk is only `admin.require_operator`, fixed by keeping `is_operator`'s fallback. Save the route-map to routelister.md; the persistent index lives at `_route.md` (fresh — create it).

---

## Map Header

- **Identities enumerated:** 7 · **high-priority:** 2 · **mode:** root / project-space (breadth) · **entry:** fresh
- **Headline route:** R1 — the **EXPAND build (Phase 1)**: the one-caller read-side pivot. The whole transition's keystone; revival = first staff hire.

## Route Index

| # | Direction | grain | kind | engagement | Priority |
|---|---|---|---|---|---|
| R1 | the EXPAND build (Phase 1 — the read-side pivot) | project | teleological | DEVELOP | HIGH |
| R2 | the MIGRATE build (Phase 2 — cut the gates) | project | teleological | DEVELOP | MED |
| R3 | the CONTRACT step (OPERATOR_USER_IDS as permanent break-glass) | project | teleological | DEVELOP | LOW-MED |
| R4 | the role SCHEMA decision (single nullable enum) | project | epistemic | CONSOLIDATE | HIGH |
| R5 | the REGISTRY assignments + the totality invariant | project | epistemic | REFINE | MED |
| R6 | the M1 RECONCILIATION (feed back to the structural-surface finding) | project | epistemic | CONSOLIDATE | MED |
| R7 | the never-zero-admins invariant (break-glass graduation) | project | teleological | INVESTIGATE-FRONTIER | LOW |

---

## Per-route records

### R1 — the EXPAND build (Phase 1 — the read-side pivot)
- **grain/kind/engagement:** project-space / teleological / **DEVELOP** · **Priority:** HIGH · **Confidence:** HIGH
- **Movement:** build the Phase-1 read-side pivot — add the `User.role` nullable enum column (+ Alembic migration); add the in-code `ROLE_CAPABILITIES` dict; swap `capabilities_for` to read `ROLE_CAPABILITIES[user.role]`; keep `is_operator`'s `OPERATOR_USER_IDS` fallback; backfill `OPERATOR_USER_IDS`→`role=admin` (no lockout). After this, `/auth/me` + the UI are role-correct.
- **WHY:** this is the keystone — `capabilities_for` has **exactly one caller** (`auth.py:75`, `/me`), so the pivot is a one-endpoint read-side change. It ships independently of the gate cutover (Phase 2) and cannot break a money-path gate (they don't call `capabilities_for`).
- **Guidance Mode:** full
  - · "the swap touches ONLY `/me` — do NOT touch the money-path gates in Phase 1 (they read `OPERATOR_USER_IDS` directly; leave them)" (bc the critique corrected the decomposition's false coupling)
  - · "keep `is_operator` = has-staff-role OR (`user.id in OPERATOR_USER_IDS`) — the fallback is what stops `admin.require_operator` 403-ing the founder mid-migration" (bc that is the ONE narrow Phase-1 lockout risk)
  - · "revival trigger = the first staff hire (when role separation is actually needed) — not before" (bc at solo scale it scopes nothing)
  - Meaning-gaps:
    - the migration ordering (backfill `role=admin` before vs after redefining `is_operator`) — **mid** — a wrong order risks a momentary `/admin`-reads lockout; resolvable by keeping the fallback so order doesn't matter
    - the `User.role` enum's storage form (a DB enum type vs a string column + a Python enum) — **low** — deferable; either works, lean string+Python-enum (migration-friendly)

### R2 — the MIGRATE build (Phase 2 — cut the gates)
- **grain/kind/engagement:** project-space / teleological / **DEVELOP** · **Priority:** MED · **Confidence:** MED
- **Movement:** add a `require_capability(user, cap)` helper (403 if `cap not in capabilities_for(user)`); migrate each of the 5 money-path inline gates (`verdict.py` ×2, `wallet.py`, `verification.py`, `clarifier_drafts.py`, `tasks.py` router) + `admin.require_operator` from the inline `OPERATOR_USER_IDS` check to `require_capability`, **one action at a time**, reusing the built `ACTION_CAPABILITY` to name the required capability — each with its own test.
- **WHY:** completes the enforcement so least-privilege actually bites (a moderator's release call 403s). Each cutover is independent + reversible (textbook expand/contract MIGRATE); the money-path gates were already decoupled, so this is N small, isolated edits — no big-bang.
- **Guidance Mode:** compact
  - · "read `ACTION_CAPABILITY` to know THE_CAP per gate — the gate and the UI button already name the same capability (R3)" (bc that's the no-drift reuse)
  - · "cut over one gate per change + keep its existing 403/200 test green on the capability path" (bc per-step reversibility on the money path)
  - Meaning-gaps:
    - the resolve_clarifier_draft gate's capability (operator edit-task vs moderator task-admission) — **mid** — determines who can resolve held drafts; couples to R5's open assignment

### R3 — the CONTRACT step (OPERATOR_USER_IDS as permanent break-glass)
- **grain/kind/engagement:** project-space / teleological / **DEVELOP** · **Priority:** LOW-MED · **Confidence:** MED
- **Movement:** after MIGRATE, do NOT retire `OPERATOR_USER_IDS` — **narrow it to a permanent config break-glass**: it grants admin capability additively when `user.role is None` (or as an emergency override), and it **never overrides a *set* role**.
- **WHY:** the critique made this load-bearing, not transitional debt — since the money-path gates already read `OPERATOR_USER_IDS`, keeping it means the founder retains money-path access via config **even if the role data is bad/empty** (a real money-tool safety property + the permanent recovery path).
- **Guidance Mode:** compact
  - · "additive for `role is None`, NEVER a re-grant over a set role — else a de-roled ex-admin keeps access via the config (a security hole)" (bc the critique pinned this break-glass semantics)

### R4 — the role SCHEMA decision (single nullable enum)
- **grain/kind/engagement:** project-space / epistemic / **CONSOLIDATE** · **Priority:** HIGH · **Confidence:** HIGH
- **Movement:** confirm the schema as a **single nullable `User.role` enum** (`admin`/`operator`/`moderator`; `None` = non-staff/member); one role per user; `is_system` stays orthogonal (a platform-account flag, not a role); `admin`'s capability set = the union of all (functional coverage, no schema hierarchy).
- **WHY:** the load-bearing schema commitment the registry + the swap + the migration all read; settled HIGH (the diamond + solo scale make a single enum right; multi-role has no present referent).
- **Guidance Mode:** compact
  - · "members are TG → a member's `role` is `None`; the dashboard is staff-only" (bc that bounds the enum to staff)
  - Meaning-gaps:
    - multi-role (a held set) — **low** — the graduation if a real staffer ever needs a partial-overlap that isn't admin; deferable, no present need

### R5 — the REGISTRY assignments + the totality invariant
- **grain/kind/engagement:** project-space / epistemic / **REFINE** · **Priority:** MED · **Confidence:** MED
- **Movement:** sharpen the `ROLE_CAPABILITIES` content — admin → all 6; operator → {release_payment, view_dashboard}; moderator → {verify_proof, extract_attribute, view_dashboard} — and pin the **invariants** as a test (mirroring R3's `test_gating_model_exhausts_the_capability_vocabulary`): **`admin == union` HARD** (admin never silently loses a capability); **no-orphan SOFT** (every capability granted by ≥1 role, with a documented forward-capability carve-out).
- **WHY:** the role→cap map is the swap's lookup table; the invariants are its drift-guard (an orphaned or admin-shorted registry would silently break authority). Two open assignment flags need a call.
- **Guidance Mode:** compact
  - · "make `admin == union` the CI-HARD assertion; no-orphan is the SOFT guard (a forward capability like resolve_dispute may be a temporary orphan)" (bc the critique split the invariant by strength)
  - Meaning-gaps:
    - `resolve_clarifier_draft` home (operator edit-task vs moderator task-admission) — **mid** — a real assignment decision; lean operator
    - `view_dashboard` as a baseline every staff role holds — **low** — lean yes (any staffer may open the read-only console); deferable

### R6 — the M1 RECONCILIATION (feed back to the structural-surface finding)
- **grain/kind/engagement:** project-space / epistemic / **CONSOLIDATE** · **Priority:** MED · **Confidence:** MED
- **Movement:** propagate back to `devdocs/inquiries/2026-06-21_11-49__admin-dashboard-structural-surface/finding.md` — its action→role registry (M1) is realized as the **composition** of the built `ACTION_CAPABILITY` (action→cap) and the new `ROLE_CAPABILITIES` (role→cap), with the **capability as the middle term**; the authority chain is **role → caps → actions** (two composing maps), not a single action→role table.
- **WHY:** cross-finding coherence — the same feed-back pattern as prior inquiries; keeps the registry concept aligned across findings (the structural finding's "single registry" is more precisely two normalized maps).
- **Guidance Mode:** compact
  - · "frame as a refinement (the registry is two composing maps), not a contradiction — the capability is M1's collapsed middle term" (bc that's the reconciliation)

### R7 — the never-zero-admins invariant (break-glass graduation)
- **grain/kind/engagement:** project-space / teleological / **INVESTIGATE-FRONTIER** · **Priority:** LOW · **Confidence:** LOW
- **Movement:** when the config break-glass (R3) feels primitive, open the alternative — a **"≥1 admin always exists" invariant** enforced in the role model (a de-role that would zero the admins is rejected), replacing the config-list recovery path with a self-consistent guarantee.
- **WHY:** the "pure RBAC" safety graduation; deferred — at solo scale the config break-glass is simpler and sufficient.
- **Guidance Mode:** compact
  - · "revive when a second admin exists / the config list feels primitive" (bc until then the break-glass is the right-sized recovery)

---

## Excluded (candidate-concepts considered, not routed — with reasons)

- **A generic RBAC / permissions framework / a DB-backed permission table / multi-role held sets** — actively rejected (innovation M6-A + sensemaking): over-engineering for a 4-role solo-founder marketplace; the single nullable enum + in-code dict is right-sized; `admin = union` collapses the only multi-role case; a DB permission table is a live-misconfigurable surface a money tool doesn't want. Routing it would invite the over-build the design exists to avoid.
- **`require_role`-on-bare-strings as the gate unit** — rejected (innovation M6-B): role-churn would break every role-gate; the capability is the stable unit (`require_capability`). Listed-as-excluded so a build doesn't reach for it.
- **Retiring `OPERATOR_USER_IDS` at CONTRACT** — folded into R3 (the decision is KEEP-as-break-glass, not retire); listing "retire" as a route would contradict the critique-strengthened break-glass.
- **The design-vs-build (build the whole thing now)** — not a route: the whole loop is the DESIGN; the build (R1→R2→R3) is deferred to the first-hire trigger. Building now would be premature (no role separation needed at solo scale).

---

## Telemetry

- **Mode:** root / project-space (breadth) · **entry:** fresh (no prior `_route.md` for this inquiry) · created `_route.md`.
- **Identities enumerated:** 7 · **routes by kind:** teleological 4 (R1,R2,R3,R7) · epistemic 3 (R4,R5,R6) · **high-priority:** 2 (R1,R4).
- **Individuations made:** split the **EXPAND build (R1)** / **MIGRATE build (R2)** / **CONTRACT (R3)** as three distinct build-phase identities (different artifacts, different revival timing, different risk) rather than one "build it" route — the 2-phase+contract structure is the load-bearing shape. Split the **schema decision (R4)** from the **registry assignments (R5)** (the enum shape vs the map content — distinct decisions). **Merged** "retire OPERATOR_USER_IDS" into R3 (CONTRACT = keep-as-break-glass; the retire-vs-keep decision IS the CONTRACT step). Split **R3 (the config break-glass)** from **R7 (the never-zero-admins invariant)** (the now-form vs the graduation — different engagements: DEVELOP vs INVESTIGATE-FRONTIER).
- **Uncertain individuations flagged:** R3↔R7 (the break-glass vs its graduation — lean-to-split kept them separate; mergeable if a consumer treats break-glass-policy as one identity).
- **Stale entries:** none (fresh).
- **Convergence:** breadth sweep at identity resolution; a second pass surfaced only the Excluded candidates (no new live identities).
- **Frontier flags:** R1's revival (the first-hire trigger) is the gate on the whole build chain (R1→R2→R3) — "drill here" when a hire is imminent.
- **Failure modes checked:** LAYER 1 — no Over-merge (lean-to-split applied at R1/R2/R3, R4/R5, R3/R7); no Wrong-grain (identities, not manifestations); no Goal-loss (every route biased to confirm/seed/reconcile + the corrected build-plan); types fit the membership test. LAYER 2 — no Selection-creep (full field, no winner chosen — Priorities attributive); no Process-coupling (concept-directions only; the EXPAND/MIGRATE/CONTRACT routes are *concept*-build-steps, not terminate/widen/merge process-control); no Description-collapse (prescriptive moves); no Manifestation-dump (compact at identity grain).
- **Self-assessment: PROCEED** — territory swept at identity resolution; the onward field is typed, guided, and compact; the keystone (R1, the EXPAND pivot) is the headline; the critique's corrected coupling is carried into R1's + R2's guidance; the deferred build (R1→R2→R3) and the cross-finding reconciliation (R6) are explicitly seated.
