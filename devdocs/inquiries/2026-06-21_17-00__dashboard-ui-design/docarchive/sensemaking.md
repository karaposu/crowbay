# Sensemaking — Dashboard UI design (separate web page)

## User Input

Consume `surfacing.md` (12 regions + F-1…F-5). STRUCTURAL layer (the dashboard UI's information architecture; backend settled, frontend build deferred). Build the stable UI design model SV1→SV6, grounded in the settled backend + UI conventions, preserving policy decisions as flags. Resolve F-1 (audience/signup) · F-2 (IA shape) · F-3 (inbox-as-workspace) · F-4 (role-separation now/later) · F-5 (auth + design). [Full SHOULD-BE / SHOULDN'T-BE / PRESERVE guidance in the invocation.]

---

## SV1 — Baseline Understanding

The dashboard is a web app with some pages — an overview with charts, a users list, the worklists, a login, and a signup. We need to list the pages, say what each holds, and sketch the login/signup screens and the look.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints (grounded in the settled backend):**
- C1 — The dashboard is the **STAFF seat** (admin/operator/moderator). Regular members (launcher/jumper) interact via the **Telegram bot**; they never touch this web app.
- C2 — The dashboard MEANING is **two faces**: a State-of-the-World (overview: money-positions + solvency + busyness + users) and a Worklist (queues of parked decisions). The UI must express both.
- C3 — The ROLES diamond scopes capability: admin = PLATFORM (money/solvency/faucet), operator = MONEY (release/dispute/edit-task), moderator = WORK (verify/extract/admission).
- C4 — The built API is the UI's bindings: `/admin/overview`, `/admin/users`, the three worklist queues + the `/recording` stream + the extraction drill-down; the action POSTs; `/auth` login.
- C5 — The role-gate (`require_role` + `User.role`) is **designed-not-built** — today access is the flat `OPERATOR_USER_IDS`; at solo scale the founder holds all roles.
- C6 — The dispute-resolve, moderator-admission, and audit surfaces are designed-not-built — the UI must leave room (seams), not build them now.

**Key Insights:**
- K1 — Because the audience is staff-only (C1), there is **no public self-registration**. "Signup" reframes: it's the **invited-staff onboarding** (admin sends an invite → the person sets a password), not open registration. A money/ops console with public signup would be a security hole.
- K2 — The staff's actual WORK is **clearing the worklist** (rule proofs, release payments, extract attributes) — that's where they spend their time. The overview is glance-and-go health. So the **Inbox, not the overview, is the primary workspace** — this is an OPS CONSOLE, not a BI/analytics dashboard.
- K3 — The two faces map to two UI shapes: a **Board** (the overview — cards + counters) and an **Inbox** (the worklist — a three-pane list→detail→act).
- K4 — At solo scale the role-separation is **latent**: one person (the founder) holds all roles, so they see all sections. The role-scoping is a property the UI ships with but that **activates** when the role-gate + `User.role` land (first hire) — mirroring the backend's seam-present/distinction-deferred posture.

**Structural Points:**
- S1 — One app, the standard ops-dashboard **shell**: a left sidebar (sections) + a top bar (account/role/notifications/search) + the content area.
- S2 — The sidebar is **role-scoped** (you see your role's sections); two gating layers — section-gating (sidebar items) + action-gating (buttons).
- S3 — The Inbox has sub-queues (Verdicts / Extractions / Releases / +Disputes); each queue is a list → a detail/review pane → an action.
- S4 — The verdict detail pane = the **recording player** (the one load-bearing custom component); the extraction detail = the per-user proof viewer (metadata-only).

**Foundational Principles:**
- P1 — Mirror the backend, don't reinvent: every UI screen binds to a built endpoint; the separation mirrors the roles; the auth uses the built `/auth`.
- P2 — Ship for the solo founder NOW (one surface, all sections), scope to roles LATER (when the role-gate lands) — don't block the founder on un-built RBAC.
- P3 — Ops-dense, not flashy: a money/trust tool wants calm, data-first, fast-scan, keyboard-friendly — a standard admin-shell kit, not a marketing aesthetic.

**Meaning-Nodes:** STAFF-only (no public signup) · the SHELL (sidebar+topbar) · the BOARD + the INBOX · the inbox-IS-the-workspace · the role-scoped sidebar · ops-console-not-BI.

### SV2 — Anchor-Informed Understanding

The naive "web app with pages + a signup + charts" is wrong on three counts. There is **no public signup** (staff-only → invite-onboarding). The overview is **not the centerpiece** — the worklist Inbox is, because that's where the work happens (this is an ops console, not a charts dashboard). And the role-separation is **latent now** (the founder sees everything) but built into the structure so it activates on the first hire. The UI is one app: a shell, a Board, and an Inbox, scoped by role.

*Meta-inspection (H4/H5): "Board/Inbox", "ops-console-not-BI", "invite-onboarding", "latent role-scoping" — real distinctions or gloss? Tested below. H5: the model is built from the whole settled backend (two faces / roles / API), not a few examples — low specific-vs-pattern risk.*

---

## Phase 2 — Perspective Checking

- **Technical:** the UI is a SPA over the built JSON API; the session carries the user (and, later, their role) → the sidebar/buttons render conditionally. The recording player streams `/recording`. No new backend needed for the NOW surface (the reads + actions exist); the role-scoping waits on `User.role`.
- **Human/Operator:** the operator opens the dashboard to DO WORK — "what's in my queue?" So they should land on their Inbox (not a chart). The Board answers "is everything healthy?" in a glance (solvency green, queue counts). The recording player must be fast (watch → Verify/Reject in seconds).
- **Strategic/Long-term:** one role-scoped app scales cleanly — add a hire → grant a role → their sidebar narrows to their sections. A member web-portal (launchers managing tasks via web) is a SEPARATE app (different audience, public signup, different IA) — not this dashboard. Keep them apart.
- **Risk/Failure/Security:** public signup on a money console = anyone probes operator endpoints → no. Staff-only + invite + (forward) 2FA is the safe posture. The role-gate being un-built means the NOW dashboard trusts any logged-in staff with all sections — acceptable at solo scale (the only staff IS the founder), but the UI must not HARDCODE "everyone sees everything" — it reads the role (which is "all" today).
- **Resource/Feasibility:** a standard admin-shell kit (sidebar+topbar+tables+cards) gets 80% of the UI nearly free; the custom work is the recording player + the worklist detail panes. The Board is just cards over `/overview`.
- **Definitional/Internal-consistency:** does "no signup" contradict the user's explicit "how login and signup will look"? No — it ANSWERS it: login is standard; "signup" is the invite-completion flow (set-your-password), not public registration. The user's word "signup" maps to the staff-onboarding screen, reframed by the staff-only audience. Consistent (and it's the honest answer, not a dodge).
- **Frame-exit completeness (gating fires — inherited multi-value terms):** the inquiry inherits "dashboard" (Board vs Inbox), "role" (admin/operator/moderator/member), "user" (staff vs member). Existence-enumeration of "user" project-wide: (TYPE) staff (dashboard) vs member (TG) vs the system account (not a person); (AGENT) who logs into the web = staff only. Role-assessment: the MEMBER referent is load-bearing for the BROADER product but OUT of this dashboard's frame (members are TG) → re-locate the member-web-portal to a SEPARATE future app, not this inquiry's dashboard. Verdict-rigor: the clean verdict "the dashboard is staff-only" survives — members have a different channel (TG) + a public-signup member portal would be a different app; the boundary holds on the audience.

### SV3 — Multi-Perspective Understanding

The model sharpens into: **a staff-only ops console** — one app (shell: sidebar + topbar + content) expressing the two faces as a glance-and-go **Board** and a work-in-it **Inbox** (the primary workspace), with a **role-scoped sidebar** that ships all-sections for the solo founder now and narrows per role when the role-gate lands. Auth = login + invite-onboarding (no public signup) + forward 2FA. Design = ops-dense on a standard admin-shell kit. The member web-portal is a separate future app, out of frame. Major reframe from SV1: not "charts + a signup" but "an inbox-centric ops console, staff-only, role-scoped."

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 (F-1, CENTER) — Does the dashboard have a public signup?
**Strongest counter-interpretation:** the user explicitly asked "how login and SIGNUP will look" — so they expect a signup screen; build a normal register flow.
**Why the counter fails (structural grounds):** the dashboard's audience is **staff** (admin/operator/moderator); regular members use the Telegram bot and never touch this web app (C1). Staff don't self-register — they're **granted** roles by an admin. A public self-registration on a money/operations console is a security hole (anyone could create an account and probe operator endpoints). So "open signup" doesn't fit the audience.
**Confidence:** HIGH (the staff-only audience is grounded in the roles model; the security argument is structural).
**Resolution:** **no public signup.** The user's "signup" is honored but reframed as the **invited-staff onboarding** flow: an admin invites a person (email invite link) → the person **sets their password** (the only "sign-up"-like screen) → they're granted a role. Plus the **founder-bootstrap** (the founder's existing account is the first admin). So the auth surface = a **Login** screen + an **Accept-invite / set-password** screen — not a public register.
**What is now fixed?** the dashboard is staff-only; access is invite-granted; the auth = login + invite-completion.
**What is no longer allowed?** a public/open signup; member-facing onboarding on this dashboard.
**What now depends on this choice?** the auth screens (login + accept-invite, not register); the Staff & Roles admin section (where invites are sent); the whole IA is staff-scoped.
**What changed in the model?** "signup" went from a public register to an admin-invite-completion — the honest answer to the user's question.
**PRESERVED flag:** a future **member web-portal** (launchers/jumpers managing tasks via web instead of TG) — that WOULD have public signup, but it's a **separate app** with a different audience/IA, not this staff dashboard. In/out of scope is the user's call.

### Ambiguity 2 (F-2) — One app or separate apps; and what's the IA shape?
**Strongest counter:** separate apps per role (an admin app, an operator app, a moderator app) for clean separation.
**Why it fails:** at solo scale ONE person holds all roles — separate apps would mean the founder juggles three logins. And the sections overlap (everyone needs the Board + their Inbox). One app with a role-scoped sidebar is simpler and matches reality.
**Confidence:** HIGH.
**Resolution:** **ONE app**, the standard ops-dashboard **shell** — a left **sidebar** (role-scoped sections) + a top bar (account / role / notifications / global search) + a content area. The two faces map to two primary regions: a **Board** (overview) and an **Inbox** (worklist). Page inventory: **Login / Accept-invite** · **Home** (role-dependent) · **Inbox** (sub-tabs: Verdicts · Extractions · Releases · +Disputes) · **Users** (+ detail) · **Tasks** (+ detail) · **Money / Treasury** (admin: totals/solvency/faucet) · **Staff & Roles** (admin: invite/grant) · **Audit** (forward) · **Settings**.
**What is fixed?** one app; the shell; the Board + Inbox; the page inventory.
**No longer allowed?** separate per-role apps.

### Ambiguity 3 (F-3, the design center) — Is the overview or the worklist the primary workspace?
**Strongest counter:** a dashboard leads with the overview (charts/metrics) — that's what "dashboard" means.
**Why it fails (structural grounds):** the staff's actual work is **clearing the worklist** (ruling proofs, releasing payments, extracting attributes) — that's where the hours go. The overview answers "is it healthy?" in a glance. Leading with charts would bury the work behind a vanity screen. This is an **ops console** (do work), not a **BI dashboard** (read charts).
**Confidence:** HIGH (the work IS the worklist; the overview is derived health).
**Resolution:** the **Inbox is the primary workspace** and gets the most design care — a **three-pane** pattern (queue list → detail/review pane → action), **inbox-zero** framing (clear the queue), keyboard-navigable. The verdict inbox's detail pane = the **recording player** (watch → Verify/Reject); the extraction inbox's detail = the per-user proof viewer (metadata-only). The **Board** is glance-and-go (money cards + solvency green/red + busyness counters that double as **inbox badges**). Resist chart-first design.
**What is fixed?** the inbox is the center; the three-pane pattern; the recording player; the board as glance-and-go.
**No longer allowed?** a chart-first BI aesthetic where the overview is the point.

### Ambiguity 4 (F-4) — How does role-separation work now vs later?
**Strongest counter:** build the role-scoped RBAC UI now (proper per-role views).
**Why it's premature:** the role-gate (`require_role` + `User.role`) isn't built; at solo scale the founder holds all roles, so role-scoping now would narrow nothing (they see all). Hardcoding "everyone sees everything" is also wrong (it won't scope later).
**Confidence:** HIGH.
**Resolution:** the sidebar is **role-scoped by reading the session user's role** — but today the role resolves to "all" (the flat gate / founder = all roles), so the founder sees all sections NOW; the scoping **activates** when `User.role` lands (first hire). Two gating layers: **section-gating** (which sidebar items) + **action-gating** (which buttons — a moderator sees the verdict queue but the faucet button is admin-only). The role map: admin → Money/Treasury + Staff; operator → Releases + Disputes + Task-edit; moderator → Verdicts + Extractions + Task-admission; everyone → the Board + their Inbox.
**What is fixed?** role-on-session drives the sidebar; ship-all-now / scope-later; section + action gating.
**No longer allowed?** blocking the founder by un-built role-gating; hardcoding all-visible.

### Ambiguity 5 (F-5) — The auth flow + design approach.
**Strongest counter:** these are build details, not meaning.
**Why they're in-scope:** the auth flow IS part of "how login/signup will look" (the user asked), and the design character IS "what kind of design makes sense" (the user asked).
**Confidence:** HIGH (they're the user's explicit asks).
**Resolution:** **Auth** = a Login screen (email+password — the built `/auth`) + an Accept-invite/set-password screen; the session carries the user (and later the role); **2FA** is a forward addition for a money tool (preserved flag). **Design** = dense, data-first, table-heavy, neutral/calm, fast-scan, keyboard-friendly — built on a **standard admin-shell component kit** (sidebar + topbar + tables + cards), inbox-zero for the worklists, status-colors for solvency. The **home** is role-dependent (operator/moderator → their Inbox; admin → the Board) — exact per-role landing is a preserved flag.
**What is fixed?** login + accept-invite; ops-dense on a standard kit; role-dependent home.
**Preserved flags:** 2FA now-vs-forward; the specific design-kit/framework (deferred to the build); the exact per-role home.

### SV4 — Clarified Understanding

The dashboard is a **staff-only ops console** (no public signup; login + admin-invite onboarding; founder-bootstrap), **one app** on a sidebar+topbar shell expressing the two faces as a glance-and-go **Board** and a work-in-it **Inbox** (the primary workspace: three-pane list→detail→act, the recording player, inbox-zero), with a **role-scoped sidebar** (section + action gating) that ships all-sections for the solo founder now and narrows per role when the role-gate lands. Design = ops-dense on a standard admin-shell kit. Five ambiguities resolved (4 HIGH, 1 HIGH); preserved flags: the member web-portal (separate future app), 2FA timing, the design-kit/framework, the exact per-role home, KYC-bytes in the extraction viewer.

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed:**
- Staff-only; no public signup; auth = login + accept-invite (set-password); founder-bootstrap.
- One app; the shell (sidebar + topbar + content); the two faces → a Board + an Inbox.
- The Inbox is the primary workspace (three-pane list→detail→act; recording player; inbox-zero); it's an ops console, not a BI dashboard.
- The sidebar is role-scoped (section + action gating), reading the session role; ship-all-now / scope-later (on the role-gate).
- Ops-dense design on a standard admin-shell kit; role-dependent home.
- The page inventory (Login/Accept-invite · Home · Inbox · Users · Tasks · Money/Treasury · Staff&Roles · Audit(fwd) · Settings).

**Eliminated:** public signup; member-facing pages on the staff dashboard; separate per-role apps; a chart-first BI overview as the centerpiece; role-gating that blocks the solo founder; a flashy marketing aesthetic.

**Viable (open flags):** the member web-portal (separate future app — in/out?); the design-kit/framework choice; 2FA now-vs-forward; the exact per-role home; KYC-bytes in the extraction viewer (the still-open PII-tier).

### SV5 — Constrained Understanding

The UI model is now a **staff ops console** with a fixed shape: SHELL (sidebar+topbar) → role-scoped sections → over the two faces (BOARD = glance-and-go health; INBOX = the primary three-pane workspace). Auth = login + invite-onboarding. Separation = role-on-session, ship-all-now/scope-later. Design = ops-dense on a standard kit. The open flags are isolated and gate nothing structural (they're build-time or future-product choices).

---

## Phase 5 — Conceptual Stabilization

Model fit: every perspective (technical, operator, security, strategic, frame-exit) reinforced the staff-only ops-console-with-an-inbox-center shape; no perspective forced a patch. The one genuine tension (the user said "signup") resolved cleanly into a *reframe* (signup = invite-completion), not a model break — and it's the honest answer to their question. No Accommodation trigger.

### SV6 — Stabilized Model

**The dashboard is a STAFF-ONLY web OPS CONSOLE — one role-scoped app, built around the worklist Inbox, not the overview.**

1. **Audience & auth (answers "login/signup").** Staff only (admin/operator/moderator); regular members use Telegram and never see this app. So there is **no public signup**. The auth surface is a **Login** screen (email+password, the built `/auth`) plus an **Accept-invite / set-password** screen — an admin invites a new staffer, who sets their password and is granted a role. The founder's existing account is the first admin (bootstrap). (2FA is a sensible forward addition for a money tool.) A future **member web-portal** would have public signup, but it's a *separate app*, not this dashboard.

2. **Shell & pages (answers "what pages / separation").** ONE app, the standard ops-dashboard **shell**: a left **sidebar** (sections) + a **top bar** (account / role / notifications / search) + the content area. Pages: **Login / Accept-invite** · **Home** (role-dependent landing) · **Inbox** (sub-tabs: Verdicts · Extractions · Releases · +Disputes) · **Users** (+ detail) · **Tasks** (+ detail) · **Money / Treasury** (admin) · **Staff & Roles** (admin) · **Audit** (forward) · **Settings**.

3. **The two faces (answers "what page contains what").** The meaning's two faces are the two primary regions:
   - the **Board** (Home/Overview) = glance-and-go health: money-position cards, the solvency indicator (green/red), busyness counters that double as **inbox badges**. Read, don't work.
   - the **Inbox** (Worklist) = the **primary workspace** where staff spend their time. A **three-pane** pattern: the queue list → a detail/review pane → an action. The verdict queue's detail pane is the **recording player** (watch the proof → Verify/Reject); the extraction queue's is the per-user proof viewer (metadata-only). Inbox-zero framing, keyboard-navigable. **This is an ops console (do work), not a BI/analytics dashboard (read charts)** — so the inbox, not the board, gets the design care.

4. **Role separation (answers "what separation makes sense").** The sidebar is **role-scoped** — you see your role's sections (admin → Money/Treasury + Staff; operator → Releases/Disputes/Task-edit; moderator → Verdicts/Extractions/Task-admission; everyone → the Board + their Inbox), with two gating layers: **section-gating** (sidebar items) + **action-gating** (buttons — e.g. the faucet is admin-only). It reads the session user's role. **Solo-founder now:** the founder holds all roles → sees all sections; the scoping **activates** when the role-gate (`require_role` + `User.role`) lands at the first hire. So the UI ships as one-surface-for-all-roles now and narrows later — no rework.

5. **Design (answers "what design makes sense").** Dense, data-first, table-heavy, neutral/calm, fast-scan, keyboard-friendly — a money/trust-ops aesthetic, not marketing-flashy. Lean on a **standard admin-shell component kit** (sidebar + topbar + tables + cards), inbox-zero for the worklists, status-colors for solvency. The **home is role-dependent** (operator/moderator → their Inbox; admin → the Board).

**Difference from SV1:** SV1 saw "a web app with pages + charts + a login + a signup." SV6 sees a **staff-only ops console** whose center is the **worklist Inbox** (not the overview), with **no public signup** (login + admin-invite), a **role-scoped sidebar** that ships all-sections-now and scopes-later, the two faces as a Board + an Inbox, and an ops-dense aesthetic.

**Preserved OPEN decisions (flags):** (1) the member web-portal (a separate future app — in or out of scope?); (2) the design-kit / framework choice (deferred to the build); (3) 2FA now vs forward; (4) the exact per-role home landing; (5) KYC bytes in the extraction viewer (the still-open PII-tier — metadata-only meanwhile).

**Saturation:** perspective-saturated (technical/operator/security/strategic/frame-exit converged on the staff-only inbox-centric console; no new anchor TYPES in the last two). Ambiguity-resolution ratio: 5/5 centered ambiguities resolved (all HIGH), 5 flags OPEN. SV1→SV6 delta: large (charts+signup → staff-only inbox-console, no signup). Anchor diversity: constraints (backend) + insights + structural points + principles + meaning-nodes from ≥5 perspectives.
