# Decomposition — Dashboard UI design (separate web page)

## User Input

Consume sensemaking.md + surfacing.md. STRUCTURAL layer — decompose the conceptual structure of the stabilized UI model (the staff-only ops console; NOT the frontend build). Candidate pieces P1–P8; surface the hidden coupling (P1 shell+auth+role-on-session = spine; P4 inbox-framework reused by every queue; P5 recording-player = the custom component; P2 ↔ the un-built role-gate; P3 counters = inbox badges; P7 invite ↔ auth + un-built role-grant; P8 cross-cutting); distinguish SETTLED vs OPEN flags; order foundational→derived. [Full guidance in the invocation.]

---

## 1. Coupling Map

**Elements:** the app shell · the auth/login + accept-invite · the session+role-on-session · the role-scoped sidebar · the Board · the Inbox framework · the per-queue detail panes (incl. the recording player) · the entity pages (Users/Tasks) · the admin sections (Money/Treasury, Staff&Roles) · the design system · (external) the built API + the un-built role-gate/role-grant.

```
            ┌─────────────────────────────────────────────────────────────┐
            │  P1  SHELL + AUTH-GATE (the spine)                           │
            │  layout (sidebar+topbar+content) · Login + Accept-invite ·   │
            │  the authenticated SESSION + the ROLE-ON-SESSION             │
            └───────┬───────────────────┬───────────────────┬─────────────┘
   role-on-session  │                   │ renders-inside    │ role-on-session
                    ▼                   ▼                   ▼ (action-gating)
            ┌───────────────┐   ┌───────────────────┐   ┌──────────────────┐
            │ P2 ROLE-SCOPED│   │ P4 INBOX FRAMEWORK │   │ P7 ADMIN sections│
            │ NAV (sidebar) │   │ 3-pane list→detail │   │ Money/Treasury · │
            │ section+action│   │ →act + inbox-zero  │   │ Staff&Roles      │
            │ gating        │   └───────┬────────────┘   │ (invite ↔ P1     │
            └──────┬────────┘    plug-in │ (one-to-many)  │  auth + role-    │
   ↕ (un-built     │                    ▼                 │  grant backend)  │
   role-gate:      │           ┌──────────────────────────┴──┐              │
   ship-all-now)   │           │ P5 per-queue DETAIL panes    │              │
                   │           │ verdict→RECORDING PLAYER(*)  │              │
   ┌───────────────▼──┐        │ extraction→proof-viewer ·   │   ┌──────────▼──┐
   │ P3 BOARD (Home)  │        │ release→amount · dispute→    │   │ P6 ENTITY   │
   │ money cards +    │◄──soft─│ 3-outcome resolve            │   │ pages       │
   │ solvency + count-│ (counts│ (*) the one custom component │   │ Users/Tasks │
   │ ers = inbox-badge│ =badges)└─────────────────────────────┘   │ +detail     │
   └──────────────────┘                                           └─────────────┘

   P8 DESIGN SYSTEM (ops-dense kit: tables/cards/status-colors) ── CROSS-CUTTING over P1–P7
```

**Coupling gradient read:**
- **P1 (shell + auth + role-on-session) is the SPINE (load-bearing).** Everything renders inside the shell; the **role-on-session** it establishes drives P2 (which sidebar sections) AND the action-gating in P5/P7. No upstream dependency (it binds to the built `/auth`) → **foundational**. Drop P1 → nothing scopes or renders.
- **P4 (the inbox framework) is a one-to-many hub.** Every queue's detail pane (P5) PLUGS INTO the same 3-pane shape — so P4 is built ONCE and P5 is N pane-contents. Building P5 panes without P4 = N bespoke screens (the failure mode). Strong P4→P5 coupling.
- **P5's recording PLAYER is the one custom component** (binds to the `/recording` stream); the rest of P5 is forms over the action POSTs (verify/release/resolve). P5 couples OUT to the built action APIs.
- **P2 (role-scoped nav) couples to P1's role-on-session AND to the UN-BUILT role-gate** (`require_role` + `User.role`) — a coupling to the DEFERRED backend. It must READ a role that's currently "all" (founder = all roles), NOT hardcode all-visible — so the scoping activates when `User.role` lands. Strong-to-P1, deferred-to-backend.
- **P3 (Board) couples to `/overview`; its busyness COUNTERS double as P2/P4's inbox BADGES** (a soft coupling — the same counts surface in two places).
- **P7 (admin) — the Staff&Roles INVITE flow couples to P1's auth (the Accept-invite screen) AND to the un-built role-grant backend** — so the invite UI is partly DEFERRED (needs `User.role` + an invite endpoint). Money/Treasury binds to `/overview` (admin slice) + the faucet POST.
- **P6 (entity pages) are weakly coupled** — read views over `/admin/users` + task data, plugged into the shell.
- **P8 (design system) is CROSS-CUTTING** — a consistency constraint over P1–P7's visuals, not a sequential dependency.

**Boundaries (cut at low coupling):** P1 | P2 | P3 | P4 | P6 | P7 are clean cuts; P5 is a cluster of pane-contents that all depend on P4 (cut P5 from P4 only at the plug-in interface). P8 is cross-cutting. The one "don't cut" is P4↔P5's plug-in contract (build the framework before/with the panes).

---

## 2. Question Tree (pieces as UI-design questions + verification criteria)

### P1 — SHELL + AUTH-GATE (foundational): *What is the app frame, and how do staff get in + carry a role?*
- [ ] layout = a left sidebar + a top bar (account / role / notifications / search) + a content area (the standard ops-shell).
- [ ] auth screens = **Login** (email+password → the built `/auth`) + **Accept-invite / set-password** (NO public register).
- [ ] the authenticated **session** carries the user; the **role-on-session** is read (today = "all", the founder; later = `User.role`).
- [ ] verification: an unauthenticated visitor sees only Login; an authenticated staffer sees the shell with their role available to downstream pieces.

### P2 — ROLE-SCOPED NAV: *Which sidebar sections + actions does a given role see?*
- [ ] the sidebar renders sections by the session role (admin → Money/Treasury + Staff; operator → Releases/Disputes/Task-edit; moderator → Verdicts/Extractions/Task-admission; everyone → Board + their Inbox).
- [ ] two gating layers: **section-gating** (sidebar items) + **action-gating** (buttons — e.g. the faucet is admin-only).
- [ ] **ship-all-now / scope-later:** reads a role that's currently "all" (founder); does NOT hardcode all-visible — the scoping activates when `User.role` lands.
- [ ] verification: with role="all" the founder sees every section; with a single role assigned, only that role's sections + actions show.

### P3 — BOARD (Home/Overview): *What does the glance-and-go situation board show?*
- [ ] money-position cards (per coin) + the solvency indicator (green/red) + busyness counters, over `GET /admin/overview`.
- [ ] the busyness counters double as the **inbox badges** (the same counts).
- [ ] read-only (glance-and-go) — NOT the primary workspace; no chart-first BI framing.
- [ ] verification: the board answers "is it healthy + how much work is queued" in one glance; clicking a counter jumps to that Inbox queue.

### P4 — INBOX FRAMEWORK: *What is the reusable shape every worklist queue uses?*
- [ ] a **3-pane** pattern: queue **list** (left) → **detail/review** pane (center) → **action** (right/inline).
- [ ] inbox-zero framing (clear the queue) + keyboard navigation.
- [ ] a plug-in **contract**: a queue supplies its list-row shape + its detail-pane component + its action(s).
- [ ] verification: the framework renders any queue given (list-rows, detail-component, actions); built ONCE, reused by all of P5.

### P5 — per-queue DETAIL panes (the highest custom effort): *What does each queue's review-and-act look like?*
- [ ] **verdict** → the **recording PLAYER** (stream `/recording`) → Verify / Reject. *(the one load-bearing custom component)*
- [ ] **extraction** → the per-user proof viewer (metadata-only; KYC bytes withheld — PII-tier flag) → enter attributes / reject.
- [ ] **release** → amount + confirm → Release (operator).
- [ ] **disputes** (forward) → the **three-outcome resolve pane** (reject / system-absorbs / claw — per the dispute finding).
- [ ] verification: each pane plugs into P4's contract; the recording player streams + the action POSTs fire; the dispute pane leaves room for the three-outcome decision.

### P6 — ENTITY pages: *What do the Users / Tasks pages show?*
- [ ] Users list (+ user detail: their jumps/payments/aggregates) over `/admin/users` (+ drill-down).
- [ ] Tasks list (+ task detail: its jumps/settlements) — task-edit is operator-gated.
- [ ] verification: read views plug into the shell; the user/task detail links from the Inbox + Board.

### P7 — ADMIN sections: *What do Money/Treasury + Staff & Roles contain?*
- [ ] Money/Treasury (admin): totals + solvency + the system-account/reserve + the **faucet** (add money) — over `/overview` (admin slice) + the faucet POST.
- [ ] Staff & Roles (admin): the **invite** flow (send invite → P1's Accept-invite) + role-grant — DEFERRED (needs `User.role` + an invite endpoint).
- [ ] verification: Money/Treasury is admin-gated; the invite flow couples to P1's auth + waits on the role-grant backend.

### P8 — DESIGN SYSTEM / character (cross-cutting): *What is the consistent visual language?*
- [ ] ops-dense, data-first, table-heavy, neutral/calm, fast-scan, keyboard-friendly; status-colors for solvency.
- [ ] a standard admin-shell component kit (sidebar/topbar/tables/cards) — the specific kit/framework is an OPEN flag.
- [ ] verification: every piece (P1–P7) uses the same kit + conventions (inbox-zero, status-colors).

---

## 3. Interface Map

| Source → Target | What flows | Direction | Strength |
|---|---|---|---|
| P1 → P2 | the role-on-session (which sections) | one-way | strong |
| P1 → P5/P7 | the role-on-session (action-gating: which buttons) | one-way | strong |
| P1 → all | the authenticated shell (everything renders inside) | one-way | strong |
| P4 → P5 | the plug-in contract (list-row + detail-component + actions) | one-way | **strong (don't cut apart)** |
| P5 → built action APIs | verify/release/resolve POSTs; the `/recording` stream | one-way (to backend) | moderate |
| P2 → un-built role-gate | reads `User.role` (today "all") | one-way (to deferred backend) | strong (deferred) |
| P3 → P2/P4 | busyness counts = inbox badges | one-way | soft |
| P7 invite → P1 auth | the Accept-invite screen completes the invite | one-way | moderate |
| P7 invite → un-built role-grant | needs `User.role` + an invite endpoint | one-way (to deferred backend) | strong (deferred) |
| P8 ↔ P1–P7 | the visual kit + conventions | cross-cutting | constraint |

**Assumptions-not-data check (hidden coupling):**
- P2 ASSUMES a role-on-session it can read — TRUE only if P1 establishes it. Today the role is "all" (founder); P2 must read it, not hardcode all-visible, or the scope-later won't work.
- P5 ASSUMES P4's framework exists — building a pane without the framework yields a bespoke screen (the failure mode). The recording player is a pane CONTENT, not a standalone page.
- P7's invite ASSUMES a role-grant backend — which is un-built. So Staff&Roles is partly DEFERRED (the invite UI can't fully work until `User.role` + an invite endpoint exist).

---

## 4. Dependency Order

```
FOUNDATION:  P1 (shell + auth + role-on-session)        ← the spine; binds to built /auth; no upstream dep
                │
   ┌────────────┼───────────────┬──────────────┬───────────────┐
   ▼            ▼               ▼              ▼               ▼
P2 (nav)     P4 (inbox       P3 (board)     P6 (entities)   P7 (admin)
role-scoped  framework)      glance-and-go  Users/Tasks     Money/Treasury (now)
ship-all-now BUILD ONCE                                     Staff&Roles (DEFERRED:
/scope-later     │                                          needs role-grant backend)
(deferred-gate)  ▼
            P5 (detail panes) ── plug into P4
            verdict→RECORDING PLAYER (the custom effort) · extraction · release · +disputes(fwd)

CROSS-CUTTING: P8 (design system) — over P1–P7.

OPEN flags sit INSIDE their piece, gate nothing structural:
  member-portal (a SEPARATE app, not this dashboard) · design-kit/framework (in P8) ·
  2FA now-vs-forward (in P1 auth) · exact per-role home (in P2/P3) · KYC-bytes (in P5 extraction pane).
```

- **P1 strictly first** (the spine; P2/P4/P5/P7's gating all consume its role-on-session).
- **P4 before P5** (the framework before the panes — the one "don't cut" interface).
- **P3/P6 are independent derived pieces** (read views into the shell).
- **The recording PLAYER (in P5) is the highest custom-effort piece** — everything else leans on standard kit + the built API.
- **P7's Staff&Roles is partly DEFERRED** (the invite/grant needs the un-built role backend); Money/Treasury is buildable now.
- **The member web-portal is OUT** (a separate app, not a piece of this dashboard).

---

## 5. Self-Evaluation

| Dimension | Check | Verdict |
|---|---|---|
| **Independence** | Each piece answerable without reading siblings, except via interfaces? | **PASS** — P1/P2/P3/P6 independent; P5 deliberately depends on P4's contract (captured, not hidden). |
| **Completeness** | Do pieces cover the whole UI model? | **PASS** — shell/auth (P1) + nav (P2) + the two faces (P3 board + P4/P5 inbox) + entities (P6) + admin (P7) + design (P8) cover SV6 + the 5 flags. |
| **Reassembly** | Pieces + interfaces = the staff ops console? | **PASS** — staff log in (P1) → see role-scoped sections (P2) → a glance Board (P3) + a work Inbox (P4 framework + P5 panes) over entities (P6) + admin (P7), in one ops-dense kit (P8). |
| **Tractability** | Each piece a single focused pass? | **PASS** with a flag — P5 is the heaviest (4 pane-contents incl. the custom recording player); it's a cluster, but each pane is its own focused pass once P4 exists. |
| **Interface clarity** | All cross-piece flows explicit, no hidden deps? | **PASS** — the assumptions-not-data check pinned the 3 hidden assumptions (role-on-session, framework-before-panes, invite-needs-role-backend). |
| **Balance** | Complexity roughly proportional? | **FLAG** — P4+P5 (the Inbox + its panes) is the bulk of the UI effort (the inbox IS the workspace); P3/P6 are light read-views. The imbalance is INHERENT + intended (the design care goes to the inbox, per the model) — flagged so the build budgets it there, not on the board. |
| **Confidence** | Top-down + bottom-up agree on boundaries? | **PASS** — the atoms (login screen, sidebar, a card, the 3-pane shell, the recording player, a table) group into P1–P8 the same both directions; the only "don't cut" (P4↔P5) is explicit. |

**Determination-mechanism check:** the load-bearing runtime determination is "what does this role see?" — P1's role-on-session + P2's section/action gating ARE the determination mechanism (not presupposed): P1 establishes the role, P2 reads it. PASS.

**Headline for downstream (innovation/critique):** P1 (shell + auth + role-on-session) is the spine; **P4 (the inbox framework) built ONCE is what stops P5 becoming N bespoke screens** — the key reuse. The **recording player** is the one custom component. The settled structure is the shell + two-faces + inbox-framework + role-scoped-nav + staff-only-auth; the 5 flags sit inside their pieces and gate nothing structural (the member-portal is OUT — a separate app).
