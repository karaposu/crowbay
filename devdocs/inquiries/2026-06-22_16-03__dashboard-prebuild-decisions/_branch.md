# Branch: dashboard pre-build decisions

## Source Input

```text
read fe/devdocs/dashboard_ascii_design.md fully , 
we will build this dashboard  but before moving forwards what should be resolved and fixed and decided? give me list at least 10 things with how essential they are
```

(Full context — the design being built, the built-vs-designed-not-built backend reality, the likely item-kinds, the negative spec — is in `articulate_simple.md`'s User Input.)

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-22_16-03__dashboard-prebuild-decisions/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** `I1` (the pre-build decision list)
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none — load-bearing openness preserved: the *typed* essentiality scale + the decide/fix/build-gap unification.

## Substrate (settled inputs; this inquiry enumerates over them, does not re-open)

- **The DESIGN being built:** `fe/devdocs/dashboard_ascii_design.md` — a staff ops console (sidebar+topbar+content); a Board (alert surface over `GET /admin/overview`) + an Inbox (3-pane triage index over the typed `/admin/worklist/*` fetches → typed detail panes; verdict pane = the recording PLAYER); capability-rendered (`GET /auth/me`); staff-only auth (login + accept-invite, no register); diamond-grouped sidebar; entity pages; admin sections; a sibling of `fe/`.
- **BUILT backend:** `/auth/login` `/auth/register`(open) `/auth/refresh` `GET /auth/me`({id,email,name,is_operator,capabilities} — NO role); `GET /admin/overview` `/admin/users` `/admin/worklist/{verdicts,extractions,releases}` `…/{jump_id}/recording` `…/extractions/{user_id}`; POST verdict/release/faucet/verify|reject; the capability layer (6-cap `Capability`, `ACTION_CAPABILITY`, `capabilities_for`, `ROLE_CAPABILITIES`, `User.role`, the backfill+break-glass); `require_operator` gates ALL `/admin` reads coarsely (= any staff role).
- **DESIGNED-NOT-BUILT (the gap source):** invite/accept-invite endpoint; the dispute lane (no entity/endpoint/action); per-read capability gating; forward capabilities (resolve_dispute/invite_staff/admit_task); user-detail + task list/detail admin endpoints; `role` on `/auth/me`; CORS for the dashboard origin; range-requests on `/recording`; 2FA; multi-coin vs POINTS-only.

## Question

**Literal statement (I1):** "we will build this dashboard but before moving forwards what should be resolved and fixed and decided? give me list at least 10 things with how essential they are."

**What KIND of ask this carries (MQ1, preserved as ambiguities):**
- `the-deliverable-shape` — a prioritized readiness checklist: ≥10 entries, each = a thing-to-resolve + an essentiality rating.
- `three-senses-of "resolve/fix/decide"` — **DECIDE** (open design/scope choice) · **FIX** (correct something already wrong) · **RESOLVE/BUILD** (fill a designed-not-built gap). Whether the list mixes all three or centers one is open.
- `item-grain` — coarse strategic decisions vs fine concrete tasks.

**What action-endpoint is sought (MQ3, WHAT-axis, preserved as ambiguities):**
- `produce-a-prioritized-decision-list` vs `produce-a-build-plan/sequence` vs `produce-a-gap-audit` (built-vs-design diff).
- `the-essentiality-semantics` — what "how essential" means: **blocks-the-build** vs **blocks-correctness** vs **blocks-security** vs **cosmetic/deferrable** (the rating axis is itself part of the ask).

## Goal

**Deliverable shape (Deconstruct):** a prioritized pre-build readiness list — ≥10 entries, each = (a thing to resolve/fix/decide) + (an essentiality rating). **Kinds:** backend gaps · design/scope decisions · security decisions · build-stack decisions · right-sizedness/sequencing — each rateable; plus the essentiality scale. **Bounds:** the staff-dashboard pre-build readiness; excludes building it now, re-opening the UI design or the role/capability backend, <10 items, unranked.

**Motivations a good answer might serve (WHY-axis, preserved as ambiguities):**
- `de-risk-the-build` — avoid building on a gap / wrong assumption (the dashboard leans on designed-not-built endpoints).
- `sequence/prioritize` — know what must be done FIRST (the blockers) vs what can wait.
- `scope-control / v1-cut` — decide what's IN v1 vs deferred before committing effort.
- `completeness-confidence` — make sure nothing load-bearing is missed (the "at least 10" signals wanting thoroughness).

**Context the answer needs (MQ2, preserved as ambiguities):**
- **verdict (priors):** the design doc; the dashboard-UI finding; the BUILT backend vs the DESIGNED-NOT-BUILT gaps; `fe/`.
- **kinds:** backend gaps · design/scope decisions · security decisions · build-stack decisions · right-sizedness; + the essentiality scale.
- **stance:** PRE-build (enumerate, don't build); the UI design + role/capability backend are SETTLED inputs; ground every item in built-vs-designed reality; honest about premature-ness.

**Negative spec — what would FAIL the ask (MQ4 exclusions):**
- Actually building the dashboard now.
- Re-opening the settled UI design model.
- Re-opening the role-authority / capability backend design.
- A list under 10 items; an unranked list.

## Considered Articulations

**Item I1 — the pre-build decision list:**
1. A prioritized pre-build readiness checklist (the superset): ≥10 items spanning backend gaps + design/scope decisions + security + build-stack + right-sizedness, each rated by a (possibly typed) essentiality.
2. Center the BACKEND GAPS: what's designed-not-built that the dashboard leans on (invite endpoint, per-read gating, `role` on `/me`, entity-detail endpoints, range-requests, the dispute lane), rated by whether each blocks v1.
3. Center the DESIGN/SCOPE decisions: the v1 cut (dispute lane in/out, multi-coin vs points, notifications, the action contracts, the `fe-admin/` build-stack), rated.
4. Center the SECURITY decisions: the trust-tool risks (moderator-sees-money via the coarse `/admin` gate, the open `/auth/register`, 2FA/session), rated by exposure.
5. Center the RIGHT-SIZEDNESS / sequencing: is the dashboard premature at points-scale; the minimal correct v1; the build order — rated by blocker-ness.

## Scope Check

**Question covers goal.** The Question (≥10 ranked things to resolve/fix/decide before build) maps onto the Goal's deliverable (a prioritized pre-build readiness list) within the bounds (pre-build; excludes building + re-opening; ≥10; ranked). MQ4 exclusions honored.

**Specific-vs-pattern check:** the ask says "at least 10 things" — a floor, not a fixed set. Default applied: enumerate the BROADER field of pre-build open items (and rate them), not a pre-fixed 10; the floor is a thoroughness signal. The essentiality rating is required on each.

## Synthesis Trigger

This inquiry enumerates over (and re-tests against) settled prior commitments — the readiness list IS a re-test of whether the design's reliance on the built/designed backend holds:
- `devdocs/inquiries/2026-06-21_17-00__dashboard-ui-design/finding.md` (+ its `fe/devdocs/dashboard_ascii_design.md`, `inbox-ia-contract.md`, `capability-gating-model.md`) — the UI design model the dashboard builds; the readiness list re-tests its reliance on designed-not-built endpoints (invite, per-read gating, dispute lane, entity endpoints).
- `devdocs/inquiries/2026-06-21_21-40__deferred-role-authority-backend/finding.md` — the role-authority/capability model (EXPAND built); the list re-tests what the dashboard needs from it that's NOT yet built (role on `/me`, per-read gating, forward capabilities).
- `devdocs/inquiries/2026-06-21_11-49__admin-dashboard-structural-surface/finding.md` — the built `/admin` read/worklist surface the dashboard binds to; the list re-tests gaps (entity-detail endpoints, range-requests).
- BUILT backend code (`src/routers/admin.py`, `auth.py`, `services/capabilities.py`) + the member client `fe/` — the actual endpoints/conventions; the list re-tests built-vs-needed.

CONCLUDE will require an `## Inherited Commitments Re-test` section: each commitment re-tested (does the design's reliance on each settled/designed thing hold, or is it a gap the build must fill first?) or flagged inherited-without-re-test. Sensemaking + Critique must do the re-testing against the real code.
