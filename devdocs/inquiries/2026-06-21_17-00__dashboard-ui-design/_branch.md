# Branch: Dashboard UI design (separate web page)

## Source Input

```text
okay now lets discuss how UI for dashboard should be , it is not gonna be in tg, it is a
speerate page ofc. and what sections pages it should have, what kind of design makes sense,
how login and signup will look like , how it will look in terms of what page contains what
and what kind of seperation makes sense etc
```

(Full context — the settled backend, the built API surface, the audience tension, the layer — is in `articulate_simple.md`'s User Input.)

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-21_17-00__dashboard-ui-design/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** `I1` (the dashboard UI design)
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none — but the loop must resolve the load-bearing AUDIENCE sub-question (staff-only vs staff+members) first; it shapes the whole IA + whether "signup" exists.

## Backend Substrate (settled; the UI binds to this)

- **The Operator's Seat MEANING:** two faces — a **State-of-the-World** (situation board: money-positions + solvency + busyness + users) and a **Worklist** (queues of parked decisions). Authority over the loop, never god-mode.
- **The ROLES diamond:** admin (PLATFORM — see/add money) · operator (MONEY — release / dispute / edit-task) · moderator (WORK — verify proofs / extract attributes / task-admission) · member (launcher/jumper — the TG users, NOT staff). The dashboard is **staff-facing**; sections re-home by role.
- **The BUILT API:** `GET /admin/overview` (money-positions + solvency + busyness), `/admin/users`, `/admin/worklist/{verdicts,extractions,releases}` (+ `/{jump_id}/recording` stream + `/{user_id}` extraction drill-down); the operator ACTIONS in domain routers (`POST /tasks/{id}/jumps/{jid}/verdict`, `/release`; `POST /wallet/faucet`; `POST /verification/{user_id}/verify|reject`); auth = `POST /auth/register` + login.
- **DESIGNED-NOT-BUILT** (the UI must leave room): the dispute-resolve surface, moderator task-admission, the role-gate (`require_role`). All currently flat `OPERATOR_USER_IDS`-gated.

## Question

**Literal statement (I1):** "how the dashboard UI should be (a separate web page, not TG); what sections/pages it should have; what kind of design makes sense; how login and signup look; what page contains what + what separation makes sense."

**What KIND of ask this carries (MQ1, preserved as ambiguities):**
- `design-the-information-architecture` — the pages/sections + per-page content + navigation (the core ask) ·
- `map-the-role-based-separation` — how admin/operator/moderator see different sections/capabilities ·
- `define-the-auth-flow` — login + "signup" (how staff get access) ·
- `recommend-the-design-approach/character` — what KIND of design makes sense (density, conventions, style) ·
- `resolve-the-audience` — staff-only vs staff+members; the dashboard's character (the upstream meaning sub-question that shapes everything, incl. whether "signup" exists).

**What action-endpoint is sought (MQ3, WHAT-axis, preserved as ambiguities):**
- `produce-an-IA-spec` (page/section map + content) · `produce-a-design-direction` (visual/UX approach) · `specify-the-auth-flow` (login/onboarding screens) · `map-the-role-separation` (who-sees-what).

**MQA joint axis (load-bearing):** the **deliverable's NATURE** — primarily the STRUCTURE (the information architecture: pages/sections/separation/auth-flow) vs the DESIGN-CHARACTER (the visual/UX approach), both resting on the upstream AUDIENCE meaning. Reconciled: the STRUCTURE as the spine + a design-approach recommendation, on a resolved audience. Openness preserved.

## Goal

**Deliverable shape (Deconstruct):** a dashboard UI design — primarily the information architecture (pages/sections/separation/auth-flow) + a design-approach recommendation. **Kinds:** page/section inventory · per-page content · navigation/IA · role-based separation · auth/onboarding flow · design character. **Bounds: the STAFF web dashboard UI design; excludes the TG bot, the frontend build, the settled backend, and full pixel mockups.**

**Motivations a good answer might serve (WHY-axis, preserved as ambiguities):**
- `buildable-frontend-plan` — a clear IA the eventual frontend build follows.
- `role-fit` — the UI mirrors the role-scoped capability model so each staffer sees their own work.
- `usable-for-the-solo-founder-now` — one person wearing all hats needs a coherent single surface NOW that scales to separated roles later.
- `coherence-with-the-two-faces` — the UI expresses the State-of-the-World + Worklist meaning.
- `onboarding/access-clarity` — how staff get in (resolving the "signup is unusual" tension).
- `design-sensibility` — what design fits a money/trust-ops tool (density, the situation-board + worklist-inbox patterns).

**Context the answer needs (MQ2, preserved as ambiguities):**
- **verdict (priors):** the Operator's Seat meaning (two faces); the roles diamond (role-scoped sections); the built API surface; the auth API; the deferred surfaces (dispute / admission / role-gate).
- **kinds:** page/section inventory · per-page content · navigation/IA · role-based separation · auth/onboarding flow · design approach.
- **stance:** STRUCTURAL (the IA) over an upstream MEANING (audience/character); staff-facing; the frontend BUILD deferred; solo-founder-now (one operator now / separated roles later).

**Negative spec — what would FAIL the ask (MQ4 exclusions):**
- The UI being in Telegram (explicitly a separate web page).
- Doing the frontend BUILD (this is the design discussion).
- Re-opening the backend meaning / roles / API (settled).
- A full pixel-perfect visual design system / finished mockups (preserved as a depth-ambiguity — "what makes sense," not a polished comp).
- Members as the PRIMARY audience (likely excluded — staff seat — but preserved as the `resolve-the-audience` ambiguity, not a hard boundary).

## Considered Articulations

**Item I1 — the dashboard UI design:**
1. Produce the UI information architecture — page/section map, per-page content, the role-based separation (admin/operator/moderator views), and the staff auth/onboarding flow — grounded in the two faces + the built API, with a design-approach recommendation.
2. Center the role-based SEPARATION — how one dashboard shows different sections/capabilities per role (the diamond → the navigation) and what that implies for the page structure.
3. Center the AUTH/onboarding flow — login (staff) + how new staff get access (invite vs signup vs role-grant), resolving the "signup is unusual for staff" tension.
4. Center the DESIGN-APPROACH/character — what kind of dashboard design fits a money/trust-ops tool (density, conventions, the situation-board + worklist-inbox patterns), with the IA as the frame.
5. Map the WHOLE UI design — audience + IA + per-page content + role-separation + auth-flow + design-approach — as one coherent dashboard-UI model the frontend build follows (the superset).

## Scope Check

**Question covers goal.** The Question (the UI's pages/sections + separation + auth + design-approach) maps onto the Goal's deliverable (a dashboard UI design: IA + design-approach + auth-flow) within the bounds (the staff web dashboard; excludes TG, the build, the backend, pixel mockups). MQ4 exclusions honored.

**Specific-vs-pattern check:** the user lists several facets (pages, design, login/signup, separation) as examples of the broader ask "how the UI should be." Default applied: address the WHOLE UI design (the coherent IA + design-approach + auth-flow), using the listed facets as its kinds — not just one facet (e.g., not only login/signup).

## Layer Commitment

**Trigger present** — the ask is to DEFINE the UI design ("how it should be"); MQ1 surfaces `design-the-information-architecture` + `resolve-the-audience` (a meaning sub-question).

**Primary layer — STRUCTURAL.** The UI's information architecture: the pages/sections, what each contains, the navigation, the role-based separation, and the auth-flow shape. The disciplines adjudicate the UI's STRUCTURE.

**Other layers — sequenced within / around this run:**
- **Meaning (upstream sub-question, resolved IN this run):** the AUDIENCE (staff-only vs staff+members) + the dashboard's character. It's small + load-bearing (it shapes the IA + whether "signup" exists), so the inquiry resolves it first, then derives the structure — rather than spawning a separate meaning inquiry. The Operator's Seat essence + the roles are already settled (the substrate).
- **Process / Build — OUT of scope:** the frontend implementation (framework, components, the actual build). DEFERRED — this run fixes the design so the build has a settled target.

**Sequential plan:** resolve the audience-meaning (in-run) → the STRUCTURAL UI design (this run — IA + separation + auth-flow + design-approach) → the frontend BUILD (deferred).

## Synthesis Trigger

This inquiry rests on (and re-tests against) prior commitments:
- `devdocs/inquiries/2026-06-20_23-09__admin-dashboard-meaning/finding.md` — the Operator's Seat: two faces (State-of-the-World + Worklist); authority-over-the-loop.
- `devdocs/inquiries/2026-06-21_10-40__administrative-roles/finding.md` — the roles diamond (admin/operator/moderator/member); role-scoped capabilities; the two orthogonal axes (admin-role ⟂ participation).
- `devdocs/inquiries/2026-06-21_11-49__admin-dashboard-structural-surface/finding.md` — the gate-capability surface; the role-gate seam; the built read/worklist endpoints the UI binds to.
- BUILT API + auth code — the actual endpoints/screens the UI calls.

CONCLUDE will require an `## Inherited Commitments Re-test` section: each commitment re-tested (does the UI's IA correctly express the two faces? does the role-separation match the diamond? does the auth-flow fit the staff-only model + the role-gate?) or flagged inherited-without-re-test. Sensemaking + Critique must do the re-testing.
