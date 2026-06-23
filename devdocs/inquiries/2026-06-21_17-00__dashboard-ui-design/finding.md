---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: Dashboard UI design (a separate web page)

## Question

Crowdjump is a Telegram marketplace where task-posters ("Launchers") pay verified humans ("Jumpers") in crypto or test-points for small digital tasks, each proven by a screen recording. The backend for the staff side of this — the admin dashboard, called "the Operator's Seat" — is already built and settled. This inquiry asks the **front-of-house** question the user posed: *how should the dashboard's user interface be?* Specifically — it is a **separate web page** (not the Telegram bot that regular members use); what **pages/sections** should it have; what **kind of design** makes sense; how should **login and signup** look; and what **separation** between different staff makes sense.

The goal is to fix the **design** (the information architecture: the pages, what each contains, the role-based separation, the auth flow, and the visual character) so that the eventual frontend build has a correct target. The actual frontend build — writing the components — is the **next layer and stays deferred**. (No *staff-dashboard* frontend exists yet; there **is** a separate member web client at `fe/` whose plain-JS plumbing the dashboard should reuse — see the Correction section below. The "no frontend / choose a framework" framing here was a wrong premise, corrected there.)

## Finding Summary

- **The dashboard is a STAFF-ONLY web ops console — not a public app and not a charts dashboard.** The people who use it are staff (the platform's operators/moderators/admins). Regular members (Launchers and Jumpers) live entirely in the Telegram bot and never touch this web page.

- **Therefore there is no public signup.** This directly answers the user's "how will login and signup look": **login** is a standard email + password screen; **"signup" is reframed as an invite** — an admin invites a staffer, who then sets their password. Staff do not self-register. The founder's existing account is the first admin (the bootstrap).

- **One app, organized as a standard admin shell:** a left **sidebar** (the sections) + a **top bar** (account, notifications) + the content area. Two primary regions express the settled "two faces" of the backend — a **Board** (glance-and-go health) and an **Inbox** (the worklist where staff actually do their work).

- **The Inbox, not the Board, is the center.** Staff spend their time *clearing a queue* (watch a proof recording and rule on it, release a payment, extract an attribute). So the design care goes to the Inbox — a three-pane "list → detail → act" workspace — and the product resists being a charts/metrics dashboard.

- **The single most important design decision is a small backend seam — the "capability payload" (nicknamed the shim).** Rather than the UI hardcoding "if the user's role is operator, show this button," the UI renders from a set of **capabilities** (can-release, can-verify, …) the server hands it. Today that set is computed from the one access list that actually exists; later it is computed from a real role model — and **the UI never changes** when that swap happens. This is what makes the "works for the solo founder now, scopes to a team later" promise real instead of imagined.

- **Three honesty corrections came out of testing the design against the real code** (detailed in Reasoning and Next Actions): (1) the unified Inbox must be a **view-only merge** over the existing typed backend endpoints, never a new merged backend endpoint; (2) the capability model is a cheap, correct UI commitment now, but its eventual "registry" source **does not exist yet** and must be named as a future dependency, not a present fact; (3) the existing `/auth/register` endpoint is **currently open to the public** — a security-relevant gap the staff-only model must flag and route back to the backend.

- **The build stays deferred and that is correct.** The user asked how the UI *should be*; this finding fixes that target. Building it waits for the frontend to be revived. Polish items (keyboard-driven batch review, two-factor auth, magic-link login) are deferred with explicit triggers. **(Correction — the project is *not* frontend-greenfield; see the next section.)**

## Correction (post-finding) — the project is NOT frontend-greenfield; `fe/` exists

This finding (and its surfacing step) assumed the project had **no frontend** ("greenfield"). That premise is **wrong** — there is an existing frontend at `fe/`. This section was added after the finding concluded, on inspecting the filesystem.

**What `fe/` is.** A **dev web client for MEMBERS** (Launchers/Jumpers) — a deliberately throwaway, **vanilla-JS, no-build** thin client (`fe/index.html` + `fe/app.js` ~30 KB, no framework, no `package.json`) that **mimics the Telegram bot** in a browser: chat bubbles, inline keyboards, the launch wizard, browse/jump, my-tasks/my-jumps, profile, the phone-OTP flow, and the clarifier card. It talks to the REST API at `localhost:8000`, stores a token pair in `localStorage`, and copies its wording from `src/bot/texts.py`. Its own devdocs (`fe/devdocs/webapp_page.md`) state the intent: *"Tests the API, not the bot … if it ever needs a framework, that's the signal it's becoming the real web app and deserves its own BOM."*

**The finding's CONCLUSION still holds — `fe/` confirms it.** This finding scoped the "member web-portal" OUT as *a separate app — different audience, public signup, different IA.* `fe/` **is exactly that**: the member side, a chat UI with public `/auth/register`, using `/users/me` + the `/tasks/*` member endpoints. It is **not** the staff dashboard and does not become it. So the staff/member split this finding drew is correct and already realized in the tree.

**What the correction changes — two things:**

1. **"Framework choice" is largely answered, not open.** The Refinement Trigger that left the kit/framework "to decide at build time" now has a **project precedent**: `fe/` is plain JS + a hand-rolled `api()` fetch wrapper, no build step, served static, with CORS already allowing localhost dev origins. The staff dashboard should follow the same posture (plain JS, no build) until it *proves* it needs a framework — exactly the bar `fe/`'s own devdocs set.

2. **The staff dashboard should be a SIBLING of `fe/`, reusing its plumbing.** Build it as e.g. `fe-admin/` (or `fe/admin/`), copying the audience-neutral conventions: the **`api(path, {method, body})` wrapper with the 401 → `/auth/refresh` → retry-once** trick, the **`localStorage` token-pair** pattern, the **error-as-toast** handling, and the **CORS / static-serve** setup. Then diverge on what is genuinely different (which is what keeps them separate apps):
   - **IA** — `fe/` is a single-column 480 px **chat** UI; the dashboard is the **ops console** (sidebar + topbar + Board + the three-pane Inbox).
   - **Auth** — `fe/` has **public register + login** and reads **`/users/me`**; the dashboard has **login + accept-invite, NO register**, and reads **`/auth/me`** for its capability set (the shim — which `fe/` does not use).
   - **API surface** — `fe/` calls `/tasks/*` + `/users/me` (member); the dashboard calls `/admin/*` worklists + the action POSTs (staff).

**Net:** "deferred" was right; "greenfield" was not. The dashboard frontend is still unbuilt, but it starts from `fe/`'s proven plain-JS plumbing, not from zero — and the framework decision is effectively pre-made.

## Finding

A short orientation first, so the conclusions below make sense. Crowdjump's "money loop" is: a Launcher funds a task, a Jumper does it and submits a screen recording, a staff member rules on the recording, and money is released. The **dashboard** is the staff tool for overseeing that loop — the prior `admin-dashboard-meaning` inquiry settled that it has **two faces**: a *State-of-the-World* (an at-a-glance situation board — how much money is in the system, is the platform solvent, how busy are the queues) and a *Worklist* (the queues of decisions waiting for a human). This inquiry designs the **web UI** that expresses those two faces.

### 1. Audience — staff only, which collapses "signup"

The load-bearing decision, because it shapes everything else: **the dashboard is for staff, not members.** Launchers and Jumpers are Telegram users; they interact through the bot and have no reason to open this web page. The dashboard's users are the platform's own operators, moderators, and admins.

This collapses the user's "signup" question. On a money-and-trust operations console, **public self-registration would be a security hole** — anyone could create an account and start probing sensitive endpoints. So there is no public signup. Access is **granted, not requested**:

- **Login** — a standard email + password screen (the backend already has the login endpoint).
- **Accept-invite** — the only "signup-like" screen: an admin invites a person by email, and that person sets their password. This is the honest answer to "how will signup look" — it is invite-completion, not open registration.
- **Bootstrap** — the founder's existing account is the first admin, so there is no chicken-and-egg problem.

There is a natural counterpart — a future *member* web portal where Launchers manage tasks in a browser instead of Telegram. That is a **separate application** (different audience, public signup, different security posture) and is explicitly **out of scope** for this staff dashboard.

### 2. Shell and pages — one app, a standard admin layout

The dashboard is **one application**, not three separate apps per role. It uses the conventional admin-console shell: a left **sidebar** for sections, a **top bar** for account/notifications, and the main content area. One app is simpler and matches reality — at solo scale one person wears all the hats and should not juggle three logins.

The page inventory:

- **Login / Accept-invite** — the auth screens above.
- **Home** — role-dependent landing (see §4).
- **Inbox** — the worklist, with lanes for Verdicts, Extractions, Releases (and, later, Disputes).
- **Users** — a list and per-user detail.
- **Tasks** — a list and per-task detail.
- **Money / Treasury** (admin) — totals, solvency, and the "faucet" that adds test money.
- **Staff & Roles** (admin) — sending invites and granting roles.
- **Audit** (a forward-looking section) and **Settings**.

### 2a. The Inbox is the primary workspace, not the Board

A plain reading of "dashboard" suggests leading with charts and metrics. That is wrong here. The staff's actual work is **clearing the worklist** — watching a proof recording and ruling on it, releasing a payment, extracting an attribute from a document. That is where the hours go. The overview Board answers "is everything healthy?" in a glance; it is not where work happens.

So the design treats the dashboard as an **operations console** (a place to *do work*), not a **business-intelligence dashboard** (a place to *read charts*). The Inbox gets the most design care:

- A **three-pane pattern**: the queue list on the left → a detail/review pane in the center → the action on the right.
- An **inbox-zero** mindset: the goal is to clear the queue.
- The **Verdict lane's detail pane is the one genuinely custom component** — a recording **player**. The moderator watches the proof and rules Verify or Reject. The design centers this "watch → rule → next" loop because it is the highest-frequency action in the whole product. (Keyboard-driven batch review — space to play, V to verify, auto-advance to the next — is a worthwhile *polish*, but it is deferred until verdict volume justifies it; see Next Actions.)

### 2b. The unified Inbox — one view, but the backend stays typed

The Inbox presents as **one place** ("what needs me?") with typed lanes you can filter — like an email inbox holding different kinds of messages. But there is a subtlety that a careless build would get wrong.

The three worklist queues are genuinely different shapes on the backend: a verdict row carries a recording, an extraction row carries document proofs, a release row carries an amount. A prior inquiry (`admin-dashboard-structural-surface`) deliberately **rejected** the idea of a single backend endpoint that merges them into one combined feed — that coupling is undesirable.

The resolution: **the merge is a view concern, not a backend concern.** The UI fetches the three existing typed endpoints separately and composes them into one **triage-only index** — a single scrollable list whose rows show only the common fields (type, subject, age, a one-line summary, and a link). The moment you open a row, you are in that lane's **typed** detail pane, with its own purpose-built review UI. So the UI unifies the *workspace*; the backend keeps its *typed endpoints*. The merged list must never become a new merged backend endpoint — that would resurrect the rejected coupling.

### 3. The Board — an alert surface, not a wall of charts

The Board (the Home/overview) leads with **what needs attention**, not vanity metrics. It has two bands:

- A calm **health strip** — the money-position cards, the solvency indicator (green/red), and the queue counts.
- An **exceptions band** that is **empty when healthy** — solvency at risk, an aging queue item, a stuck settlement, a dispute. Each alert is a **link into** the relevant Inbox item or entity; the Board never hosts the action itself, it only routes to it.

An empty Board is the *good* state (nothing is on fire). Charts and trend-graphs are deliberately out — they are noise for a platform running a few hundred tasks with a solo operator. Together with the Inbox, this gives the console two "zero" targets per session: **alert-zero** (nothing wrong) on the Board and **inbox-zero** (nothing queued) in the Inbox. The whole console reduces to two questions: *"anything wrong?"* and *"anything to do?"*

### 4. Role separation — visible grouping now, real gating later

The settled roles model (the prior `administrative-roles` inquiry) is a "diamond": **admin** governs the platform (money, solvency, adding funds), **operator** governs money decisions (release, dispute, edit-task), **moderator** governs the work (verify proofs, extract attributes, admit tasks), and **member** is the Telegram user — not staff at all.

The dashboard expresses this as a **role-scoped sidebar** with two gating layers: which **sections** you see, and which **action buttons** are live (a moderator sees the verdict queue but not the money faucet). The sidebar is **grouped by the diamond** (Platform / Money / Work headers) even today.

But here is the now-versus-later reality. There is currently no role system in the code — access is a **single flat list of operator user IDs**. At solo scale, the founder is on that list and does everything. So:

- **Now:** the founder sees *all* sections (the role separation is latent). The diamond grouping is cheap (just section headers) and self-documenting — it teaches the model and costs nothing.
- **Later (first hire):** when a real role field lands in the backend, the grouping simply *becomes* the gate — sections the new staffer is not in are hidden. No rework, because the grouping was built to be gated.

The mechanism that makes this seamless is the capability seam in §5.

### 5. The keystone — render the UI from capabilities, over a thin server-provided "shim"

This is the single most important structural decision, and it emerged from testing the design against the real code.

**The principle:** the UI should not check roles directly (`if role == operator, show the Release button`). It should check **capabilities** (`if can_release, show the Release button`), where the set of capabilities is handed to the UI by the server on the session (informally, the `/me` payload — nicknamed the **shim**).

**Why this matters:**

- **Today**, the shim computes capabilities from the one thing that actually exists — the flat operator list. Everyone on the list resolves to "can do everything." The indirection costs almost nothing and presupposes no un-built backend.
- **Later**, the shim's *source* swaps to a real role model — and **every UI gating call-site stays identical.** The promise "scopes to a team later with zero UI rework" becomes literally true.
- It **prevents drift.** If the UI hardcoded role checks, those scattered checks would inevitably fall out of sync with the backend's actual gate. With the shim, the UI and the gate read from one source.

This keystone is what holds the whole model together. It converts three otherwise-shaky claims — "the UI reads a role" (there is no role yet), "capabilities come from a registry" (no registry yet), "staff are invited" (no invite path yet) — into **one concrete, buildable thing**: a small server payload computed from today's flat list, re-sourced later. The one-line description of the finished design is therefore: **a capability-rendered ops console over a thin role-resolution shim, presenting two zero-surfaces, with login + accept-invite, built dense on a standard admin-shell kit.**

### 6. Design character

Dense, data-first, calm, fast to scan, keyboard-friendly — the aesthetic of a money/trust operations tool, not a marketing site. Lean on a standard admin-shell component kit (sidebar, top bar, tables, cards) so most of the UI is nearly free, and concentrate custom effort on the recording player and the worklist detail panes. Status colors carry the solvency signal. The specific component kit/framework is left open — it is a build-time decision, deliberately not fixed here.

## Inherited Commitments Re-test

This inquiry declared a Synthesis Trigger — it rests on prior findings and the built code, and must re-test each rather than silently absorbing it.

- **Commitment:** The dashboard has "two faces" — a State-of-the-World (situation board) and a Worklist — and exercises authority over the money loop, never god-mode (every money action is a new event, never an edit).
  - **Source:** `devdocs/inquiries/2026-06-20_23-09__admin-dashboard-meaning/finding.md`
  - **Re-test status:** RE-TESTED — commitment confirmed but frame revised.
  - **Evidence:** The UI expresses both faces (the Board and the Inbox). But testing *which* face is primary revealed the worklist is where staff actually work (the built worklist endpoints are the work surface), so the Inbox — not the Board — is the center, and the Board is sharpened into an *exception/alert* surface rather than a co-equal overview. The never-an-edit principle is preserved and reinforced by the Board's "alerts route, never host the action" boundary (§3).

- **Commitment:** The roles "diamond" (admin / operator / moderator / member) with role-scoped capabilities and two orthogonal axes (staff role ⟂ marketplace participation); members are Telegram users, not staff.
  - **Source:** `devdocs/inquiries/2026-06-21_10-40__administrative-roles/finding.md`
  - **Re-test status:** RE-TESTED — commitment confirmed.
  - **Evidence:** The diamond drives the sidebar grouping (§4) and the capability model (§5). The "member = Telegram, not staff" axis is exactly what makes the dashboard staff-only and collapses public signup (§1) — the staff-only resolution is structurally downstream of this commitment, so confirming the design confirms the commitment.

- **Commitment:** The gate-capability surface and the role-gate seam — including an action→role *registry* (called M1 in that finding) as the single source the gate reads — plus the typed worklist endpoints the UI binds to.
  - **Source:** `devdocs/inquiries/2026-06-21_11-49__admin-dashboard-structural-surface/finding.md`
  - **Re-test status:** RE-TESTED — commitment confirmed but frame revised (with a feedback refinement).
  - **Evidence:** The role-gate seam is confirmed as designed-not-built. But grepping the code showed the gate today reads a **flat list** (`OPERATOR_USER_IDS` in `src/config.py`, checked by `require_operator` in `src/services/admin.py`) — there is **no registry, no role field**. So "the registry the gate already reads" is not true in the present tense; the registry is a *deferred source*. This inquiry adds the concrete near-term read-surface — the capability shim (§5) — that the registry will later feed. The refinement should propagate back to that finding (the shim is the registry's now-form, not a competitor).

- **Commitment:** The built API and auth code are the UI's bindings (the `/admin` overview, users, and worklist endpoints; the recording stream; the login/register auth).
  - **Source:** the codebase (`src/routers/admin.py`, `src/routers/auth.py`, the worklist services).
  - **Re-test status:** RE-TESTED — commitment confirmed for the `/admin` bindings; one auth gap surfaced.
  - **Evidence:** The typed `/admin` worklist endpoints and the recording stream are confirmed as the Inbox's data sources (§2b). The auth re-test surfaced a gap: `/auth/register` (`src/routers/auth.py`) is **currently open public registration** (no auth dependency). The staff-only model is a UI-surface commitment (no signup screen), but it must **flag** that the existing open endpoint cannot be the staff-onboarding path — see Next Actions.

## Next Actions

### MUST

- **What:** Route the open-registration finding back to a backend/auth review — `/auth/register` is currently public; decide whether it is scoped to its intended (member/platform) audience or closed, and confirm staff provisioning will use a separate invite path, not this endpoint.
  - **Who:** a backend/auth inquiry or the founder (backend decision, surfaced by this UI design).
  - **Gate:** before any staff-facing authentication is wired to the dashboard (condition-bound).
  - **Why:** prevents the dashboard from inheriting open public registration on a money/operations console — a security-relevant exposure the staff-only model otherwise glosses.

### COULD

- **What:** Propagate the capability-shim refinement back into the `admin-dashboard-structural-surface` finding — record that the action→role registry's near-term read-surface is the `/me` capability payload (the registry is the later source of the same capability set).
  - **Who:** a short documentation reconciliation pass.
  - **Gate:** when next editing that finding, or before the role-authority backend is built (observable).
  - **Why:** keeps the two findings aligned so the eventual build sees one coherent capability story.

- **What:** Write the consolidated UI build-spec (the single target the frontend build follows), led by the capability shim as the keystone.
  - **Who:** a design-to-build hand-off pass.
  - **Gate:** when the frontend build is greenlit (condition-bound).
  - **Why:** a build needs one coherent spec, not nine scattered decisions.
  - **Depends-on:** MUST item "open-registration review." This COULD is GATED for the auth portion only — the auth-screen spec should not finalize until the registration decision resolves; the rest of the spec is independent.

### DEFERRED

- **What:** Build the staff-dashboard frontend as a **sibling of `fe/`** (e.g. `fe-admin/`), reusing `fe/`'s plain-JS `api()` + `/auth/refresh` + `localStorage`-token plumbing — **not greenfield, no framework decision** — then the components, wiring to the built `/admin` API + `/auth/me`, building the inbox framework once (so the per-lane panes plug in rather than becoming separate bespoke screens).
  - **Gate:** when the frontend is built out — real money in play or first real staff use (condition-bound).
  - **Why (if revived):** this finding fixes the design target so the build is correct the first time; reusing `fe/`'s plumbing means it starts from working auth/API conventions, not zero.

- **What:** Build the real role-authority backend (a role field + role-aware gate + the action→role registry) and swap the shim's source to it.
  - **Gate:** first staff hire / when role separation is actually needed (condition-bound).
  - **Why (if revived):** activates real role-scoping with zero UI rework, because the UI already renders from capabilities.

- **What:** Add the auth graduations — two-factor auth on money actions, and optionally magic-link login.
  - **Gate:** when the settlement flag flips from test-points to real crypto (condition-bound).
  - **Why (if revived):** real money warrants stronger auth; at test-points scale it is premature.

- **What:** Decide the extraction viewer's proof-byte policy (whether/how a moderator ever views encrypted KYC document bytes, under what authority and audit).
  - **Gate:** when proof-byte viewing is actually required (condition-bound); metadata-only is the safe default until then.
  - **Why (if revived):** resolves the open PII-tier question the extraction pane leaves as a seam.

## Reasoning

The design model survived testing; three claims were refined toward honesty, and several tempting alternatives were killed. The full field of what was considered:

**Killed during sensemaking and innovation:**

- **A public signup screen** — killed. The dashboard is staff-only; public self-registration on a money console is a security hole. "Signup" is reframed as admin-invite (§1).
- **Separate apps per role** — killed. At solo scale one person holds all roles; three apps means three logins. One role-scoped app is simpler and matches reality (§2).
- **A charts-first business-intelligence dashboard as the home** — killed (tested explicitly and rejected). The work is in the inbox, not in charts; trend-graphs are noise for a few-hundred-task platform. This rejection is what most sharply confirms the "operations console, not BI dashboard" framing (§2a).
- **The member web-portal inside this app** — killed. Different audience, auth, and security posture → a separate application (§1).
- **A new merged-queue backend endpoint** — killed. The prior structural finding rejected it; the UI unifies at the view layer instead (§2b).

**Refined during critique (grounded in the real code):**

- **The unified Inbox (SURVIVE, refined).** Sound, but the refinement makes the boundary explicit: the merge is a triage-only *view* over the three typed endpoints, and you act in the typed detail pane, never from the merged list. A build that ignored this would either make nine bespoke screens or build the rejected merged endpoint.
- **Capability-rendered UI (REFINE — the sharpest correction).** The original claim said capabilities come "from the action→role registry the gate already reads." The code says otherwise — the gate reads a flat list; there is no registry. So the claim was split: the **design** commitment (gate on capabilities, not role-strings) is cheap and correct to make now; the **registry** is a deferred backend source, named as a dependency rather than a present fact. Today the capabilities resolve from the flat list via the shim (§5).
- **Ship-all-now / scope-later (REFINE).** "The UI reads a role that is currently 'all'" overstated the present — there is no role to read. The fix: a thin server-side resolution shim maps the flat operator list to a capability set now, and "role-on-session" is that shim's output, not an existing field (§5). The diamond grouping survived as cheap insurance because the diamond *is* the settled target the eventual role field will match (§4).
- **Staff-only / no public signup (REFINE — security flag).** The UI surface commitment (no signup screen) is right, but the existing `/auth/register` is open; the design must flag this and route it back rather than asserting "no signup" as already settled (§1, Next Actions MUST).

**Survived cleanly:** the two-faces-as-Board-plus-Inbox structure; the inbox-as-primary-workspace; the Board-as-alert-surface (with alerts routing, never hosting actions); the recording-player review loop as the core custom component; the right-sizedness of doing the *design* now while deferring the *build*.

**The assembly insight:** the three refinements collapse to one keystone — the capability shim. That is why §5 is the load-bearing section: it is the single small backend addition that makes the rest of the model real and buildable.

## Open Questions

### Monitoring

- Verdict volume — when it exceeds roughly 20 reviews per day, revive the keyboard-driven batch-review polish for the recording player (until then the basic player suffices).
- The settlement flag — when it flips from test-points to real crypto, revive the auth graduations (two-factor, magic-link).

### Blocked

- The *staff-dashboard* frontend build is blocked until real money or first real staff use. The design is ready; the build is the next layer — and it starts from `fe/`'s plain-JS plumbing, not greenfield (see the Correction).
- Real role-scoping is blocked until a role field exists in the backend (first hire). The UI is built to absorb it via the shim with no rework.

### Refinement Triggers

- **Member web-portal** — **already exists** as `fe/` (the member dev web client). It is the separate app this finding scoped out — Launchers/Jumpers, public signup, a chat IA — and it does not re-open this staff dashboard. (The "greenfield" premise was wrong; see the Correction.)
- **The component kit / framework choice** — effectively answered by precedent: `fe/` is plain JS, no build step. The staff dashboard should follow suit until it proves it needs a framework (see the Correction). No longer "open."
- **The exact per-role home landing** — operator/moderator land on their Inbox, admin on the Board; the precise mapping is a build-time refinement.
- **The KYC proof-byte PII-tier** — metadata-only now; re-opens when proof-byte viewing is genuinely needed.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
okay now lets discuss how UI for dashboard should be , it is not gonna be in tg, it is a
speerate page ofc. and what sections pages it should have, what kind of design makes sense,
how login and signup will look like , how it will look in terms of what page contains what
and what kind of seperation makes sense etc
```

</details>
