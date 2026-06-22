# Surfacing — Dashboard UI design (separate web page)

## User Input

territory: this inquiry's `_branch.md` + the settled backend (the Operator's Seat meaning, the roles diamond, the built API) + dashboard-UI design conventions. STRUCTURAL layer — the UI's information architecture (pages/sections/separation/auth-flow) + the design approach. The backend is SETTLED (substrate, not re-opened); the frontend BUILD is deferred. Center on: the AUDIENCE · the IA/page-section inventory · the role-based separation · the auth flow · the design approach.

**Mode:** artifact + possibility (dual) · **Entry point:** signal-first. **Workspace:** populated (the settled backend is in context from the whole session — the two faces, the roles diamond, the built `/admin` + auth API; the design-conventions are general ops-dashboard prior-art).

---

## Traversal Trace

| # | Region | Item identifier(s) — NOT content | Relevance | Conf | Note |
|---|---|---|---|---|---|
| 1 | R-AUDIENCE | the dashboard is **STAFF-only** (admin/operator/moderator); members (launcher/jumper) = TG users, never touch the web dashboard | core | HIGH | THE resolution that shapes everything (incl. auth) |
| 2 | R-AUDIENCE | consequence: **"signup" collapses** — staff don't self-register; access is GRANTED (admin invites). The auth flow = LOGIN + invite, not public signup | core | HIGH | directly answers the user's "login and signup" |
| 3 | R-AUDIENCE | the founder-BOOTSTRAP: the first admin = the founder's existing account (flagged via OPERATOR_USER_IDS today) | sub | HIGH | who's the first user |
| 4 | R-FACES | the TWO FACES = the two top-level UI regions: a **Board** (State-of-the-World) + an **Inbox** (Worklist) | core | HIGH | the meaning → the IA's spine |
| 5 | R-FACES | the **Worklist/Inbox is the PRIMARY workspace** — where the operator spends time (triaging parked decisions); the Board is glance-and-go | core | HIGH | sharpest design implication: the inbox gets the most care |
| 6 | R-ROLES | the diamond drives the SEPARATION: admin = PLATFORM (money/solvency/faucet) · operator = MONEY (release/dispute/edit-task) · moderator = WORK (verdict/extraction/admission) | core | HIGH | sections re-home by role |
| 7 | R-API | the built endpoints = the UI's data/action bindings (`/admin/overview`, `/users`, `/worklist/{verdicts,extractions,releases}`, `/recording`, `/{user_id}`; POST verdict/release/faucet/verify/reject) | core | HIGH | each endpoint → a screen/panel |
| 8 | R-COMPONENTS | a worklist = an **INBOX pattern** (queue list → detail/review pane → action button) | core | HIGH | the reusable interaction shape for ALL queues |
| 9 | R-COMPONENTS | the verdict inbox NEEDS a **recording PLAYER** (the `/recording` stream) — the moderator watches the proof to rule; a load-bearing CUSTOM component, not a table | core | HIGH | the one non-standard component |
| 10 | R-COMPONENTS | the extraction inbox NEEDS a per-user proof viewer (metadata-only now; KYC bytes withheld — PII-tier open) | sub | MED | the extraction detail pane |
| 11 | R-COMPONENTS | the overview = a situation **BOARD** (money cards + solvency green/red + busyness counters that double as inbox-badges) | core | HIGH | the Board's shape |
| 12 | R-PAGES | the page/section inventory: Login · Home (role-dependent) · Inbox (verdicts/extractions/releases/+disputes) · Users · Tasks · (admin) Money/Treasury · (admin) Staff/Roles · (forward) Audit · Settings | core | HIGH | the core deliverable |
| 13 | R-NAV | the IA shape = left **SIDEBAR** (role-scoped sections) + top bar (account/role/notifications) + content — the standard ops-dashboard shell | core | HIGH | the navigation frame |
| 14 | R-SEPARATION | **one app, role-gated SECTIONS** (the sidebar shows only your role's sections) vs separate apps per role — lean one-app | core | HIGH | the separation mechanism |
| 15 | R-SEPARATION | solo-founder-NOW: ONE person sees ALL sections (the role-separation is LATENT until a hire) — the UI must work as one-surface-for-all-roles now + role-scope later (the role-gate seam) | core | HIGH | the now/later tension |
| 16 | R-SEPARATION | role-gated SECTIONS vs role-gated ACTIONS — a moderator sees the verdict queue but NOT the faucet; both layers gate | sub | MED | two granularities of gating |
| 17 | R-DESIGN | the character: a money/trust-OPS tool → **dense, data-first, table-heavy, neutral/calm** (not marketing-flashy); fast-scan; keyboard-friendly | core | HIGH | the design approach |
| 18 | R-DESIGN | conventions to lean on: the admin-shell (sidebar+topbar+content), the **inbox-zero** pattern for worklists, the situation-board for overview, status-colors for solvency | sub | HIGH | reuse, don't invent |
| 19 | R-AUTH | the auth screens: login (email+password — the built `/auth`); admin-invites-staff (email invite → set password → role assigned); NO public signup; (forward) 2FA for a money tool | core | HIGH | the resolved auth flow |
| 20 | R-AUTH | the **role-on-the-session** — the UI reads the logged-in user's role to render the right sidebar/sections (depends on the role-gate, currently flat) | sub | MED | the mechanism that drives separation |
| 21 | R-HOME | the HOME is **role-dependent** — operator/moderator land on their Inbox (their work); admin lands on the Board (oversight) | core | MED | resolves "what's the landing page" |
| 22 | R-DEFERRED | the UI must leave ROOM for: dispute-resolve (a three-outcome decision pane: reject/system-absorbs/claw — from the dispute finding), moderator task-admission (flag/approve), the audit-face | sub | HIGH | forward sections, designed as seams |
| 23 | R-GAPS | the worklist is the workspace, NOT the overview — invert the usual "dashboard = charts" instinct (this is an ops console, not an analytics dashboard) | core | HIGH | the framing gap |

---

## State Summary

- **Territory echo:** the dashboard-UI design space (the settled backend the UI binds to + the UI IA/separation/auth/design conventions).
- **Purpose echo:** surface the audience + the page/section IA + the role-based separation + the auth flow + the design approach, for the UI design model.

**Coverage map (per region):**
| Region | Coverage | Aggregate relevance |
|---|---|---|
| R-AUDIENCE (staff-only → no signup) | confirmed | core |
| R-FACES (Board + Inbox) | confirmed | core |
| R-ROLES (the separation driver) | confirmed | core |
| R-API (the UI bindings) | confirmed | core |
| R-COMPONENTS (inbox / player / board) | confirmed | core/sub |
| R-PAGES (the inventory) | confirmed | core |
| R-NAV (sidebar + topbar shell) | confirmed | core |
| R-SEPARATION (role-gated sections; solo-now) | confirmed | core |
| R-DESIGN (ops-dense) | confirmed | core/sub |
| R-AUTH (login + invite) | confirmed | core |
| R-HOME (role-dependent landing) | confirmed | core |
| R-DEFERRED (dispute/admission/audit seams) | confirmed | sub |

**Confirmed-absent:** no public signup (staff-only); no member-facing web pages (members = TG); no analytics-charts-as-the-point (it's an ops console, not a BI dashboard); no frontend code yet (greenfield).

**Concept-names list (provenance → trace#):**
- *staff-only → signup-collapses* (#1, #2) — access is granted, not self-registered.
- *Board + Inbox* (#4) — the two faces as the two top regions.
- *the inbox IS the workspace* (#5, #23) — the operator lives in the worklist, not the overview.
- *the inbox pattern* (#8) — list → detail → act, the reusable shape for every queue.
- *the recording player* (#9) — the one load-bearing custom component.
- *role-scoped sidebar, one app* (#13, #14) — separation by section-gating, not separate apps.
- *one-surface-now / role-scope-later* (#15) — the solo-founder/role-gate tension.
- *role-dependent home* (#21) — operator→inbox, admin→board.
- *ops-dense, not flashy* (#17) — the money/trust-ops design character.

**Frontier flags (for sensemaking):**
- **F-1 (CENTER, resolve first):** the AUDIENCE (#1–3) — staff-only → "signup" collapses to login + admin-invite. This reframes the user's "login and signup" question entirely. Confirm + state the founder-bootstrap.
- **F-2:** the IA shape (#4, #12, #13, #14) — one role-gated app (sidebar sections) over the two faces (Board + Inbox); the page/section inventory; the separation mechanism.
- **F-3 (the design center):** the Inbox-as-primary-workspace (#5, #8, #9, #23) — the worklist's interaction pattern (list→detail→act), the recording player, batchability; this is where the design effort concentrates (NOT the board).
- **F-4:** the role-separation now/later (#15, #16, #20) — one-surface-for-all-roles NOW (solo founder) that role-scopes the sidebar later (the role-gate seam); section-gating vs action-gating.
- **F-5:** the auth flow + design approach (#19, #17, #18, #21) — login + invite + role-on-session; the ops-dense character + conventions; the role-dependent home.

**Workspace-populated status:** `{populated: true, extent: "the settled backend (two faces / roles / built API) + the UI design space surfaced; the staff-only resolution + the inbox-as-workspace insight centered"}`.

**Recency distribution (descriptive):** R-API / R-COMPONENTS = newest (the just-built `/admin` endpoints); R-FACES / R-ROLES = the settled findings (this session); R-PAGES / R-NAV / R-DESIGN / R-AUTH = `source: none` (possibility — the UI design space). Recency not used to weight relevance.

---

## Telemetry

- Mode: artifact + possibility (dual) · entry: signal-first.
- Cycles: 12 regions · items enumerated: 23 · core: 17 · sub: 6 · side: 0 · umbrella: 0.
- Sub-phase (boundary-discovery): not fired (explicit-bounded).
- Convergence: territory swept at identity resolution; a second sweep surfaced only #23 (the ops-console-not-BI-dashboard framing, added). 
- `items_with_mtime`: ~7 (API/components, code-backed) · `items_without_mtime`: ~16 (possibility/design candidates).
- Workspace-overload: not triggered.
- Failure modes checked: Missed-relevance (mitigated — surfaced the staff-only→signup-collapse + the inbox-is-the-workspace insight a plain "what pages" reading misses); Over-coverage (avoided — the IA/audience/inbox tagged core, the design-conventions sub); Territory-mis-binding (held to the UI STRUCTURAL layer — did not re-open the backend meaning/roles/API); Interpretive-overstep (avoided — the audience + IA shape named as frontiers to resolve, not yet adjudicated).
- **Self-assessment: PROCEED** — the UI design territory is enumerated + backend-grounded; the center (the staff-only audience → no signup · the Board+Inbox IA over a role-scoped sidebar · the inbox-as-primary-workspace · the auth flow · the ops-dense design) is surfaced and handed to sensemaking as F-1…F-5.
