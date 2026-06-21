# Sensemaking — Admin Dashboard structural surface

## User Input

Consume `surfacing.md` (8 regions + F-1…F-5). STRUCTURAL layer (the surface the seat exposes; RBAC BUILD = next/excluded; dashboard + role MEANING = settled). Build the stable structural-surface model SV1→SV6, grounded in the real code + prior findings, preserving genuine decisions as flags. Resolve F-1 (place-vs-capability) · F-2 (role-gate attach-point + per-task maker-checker) · F-3 (built-reads re-homing) · F-4 (unbuilt-action surfaces) · F-5 (the small homes). [Full SHOULD-BE / SHOULDN'T-BE / PRESERVE guidance in the invocation.]

---

## SV1 — Baseline Understanding

The admin dashboard's structural surface is "the `/admin` router plus a scatter of operator-gated actions elsewhere." To design it we list the endpoints, add the missing ones (release/dispute/admission), and bolt roles onto the gate. The task feels like "enumerate the endpoints + schemas the seat needs."

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints (grounded in code):**
- C1 — The operator ACTIONS are *domain operations* that already live in their domain routers with the right transaction discipline: verdict mutates Jump+Settlement (`/tasks`, via `services.verdict`), faucet mutates the ledger (`/wallet`), extract writes VerificationData (`/verification`), draft-resolution mutates clarifier drafts (`/tasks/drafts`). The request boundary (`db.deps.get_db`) owns commit per domain.
- C2 — The READ surface (`/admin`, 6 endpoints) is *cross-entity projection* (money-positions, solvency, busyness, user aggregates, worklist queues) — it belongs to no single domain; it's genuinely admin-domain.
- C3 — The GATE is flat `OPERATOR_USER_IDS`, DUPLICATED in ≥3 inline forms (`admin.require_operator`; `not in OPERATOR_USER_IDS` in tasks.py:326 + clarifier_drafts.py:201; verification.py). Some gate sites are SERVICE-level (clarifier_drafts), not just route-level.
- C4 — `User` has NO `role` column ("role is per-action"); the roles diamond has no schema home.
- C5 — The prior structural finding's deltas are designed-NOT-built: `Task.auto_release`, `Dispute`, `DISPUTE_DEBIT/DISPUTE_CREDIT` + `Payment.dispute_id`, the system User. `PaymentType` = 6 values; `ledger._SIGN` maps each (adding DISPUTE types REQUIRES a `_SIGN` update — the intrinsic-sign landmine).
- C6 — `Task` has `accept_jumpers_manually` + `launcher_review` (the LAUNCHER's controls) + `commission_rate`, but NO admin flag/approve-admission field.
- C7 — `services.audit.record` already emits on operator actions; there is NO exposed audit endpoint.
- C8 — KYC proof bytes are encrypted + data-minimized; the still-open PII-tier decision says keep the extraction surface metadata-only.

**Key Insights:**
- K1 — What makes an endpoint "part of the dashboard" is NOT its URL prefix but the fact that it passes through the operator GATE. The unifying structure of the seat is the gate, not a router.
- K2 — Re-homing the built reads to roles is a GATE swap (`require_operator` → `require_role(action)`), not a rewrite of the projections.
- K3 — Each unbuilt authority is a 4-tuple: schema-home + endpoint + view-row + role-gate. The prior structural finding delivered only the SCHEMA leg for the money-mutation ones (and nothing for moderator-admission).
- K4 — Some gate callers are NOT HTTP routes (the clarifier fan-out; the expiry sweep; the bot). A route-only gate (decorator) would miss them → the gate must be a SERVICE-level function.

**Structural Points:**
- S1 — Two structural halves: the READ face (`/admin`, cross-entity projections) and the ACTION set (domain operations in domain routers). The gate spans both.
- S2 — The role→authority classification (money→operator / work→moderator / platform→admin) is the function that gives each action its required role.
- S3 — `User.role` (stored) ⟂ participation (per-action) — the two-axes from the roles finding, with `User.role` as the new column.

**Foundational Principles:**
- P1 — Least-disruption: the model must extend the built code, not relocate it (the domain homes + transaction discipline are correct).
- P2 — Anti-god-mode preserved: every money action stays a ledger event; the surface never edits ledger rows.
- P3 — Maker-checker realized structurally by the operator/moderator split (the roles finding) — the gate enforces it per-role; per-task enforcement is a deferred seam.

**Meaning-Nodes:** the SEAT-AS-CAPABILITY · the ROLE-GATE-SEAM · RE-HOMING · the ACTION-4-TUPLE · the NOW/FORWARD split.

### SV2 — Anchor-Informed Understanding

The surface is not "a router + scattered actions to be tidied." It is two structurally different halves bound by ONE thing — the gate. The read face is admin-domain projection; the actions are domain operations that are admin only because the gate says so. So "designing what the seat exposes" is really: (1) make the gate role-aware and single (the seam), (2) re-home the built reads through it, (3) give each unbuilt authority its 4-tuple. The endpoints are downstream of the gate, not the other way around.

*Meta-inspection (H4/H5): "capability", "role-gate seam", "re-homing", "action-4-tuple" — are these real structural distinctions or coined gloss? Tested below in Ambiguity Collapse. H5: the model is built from the WHOLE grounded surface (6 reads + 5 action sites + the gate), not a few examples — low specific-vs-pattern risk.*

---

## Phase 2 — Perspective Checking

- **Technical:** A FastAPI dependency (`Depends(require_role(ACTION))`) gates routes; but service-level callers (sweep, clarifier fan-out, bot) need a plain `require_role(user, action)` function. So the gate must be a service function, optionally wrapped as a dependency for routes. The action→role map is a dict/enum. `User.role` = a nullable enum column (null = member).
- **Human/Operator:** the operator wants ONE place to SEE the world and DO the queued work. The read/worklist face (`/admin`) gives the "see + queued work" place; the actions firing against domain routers is invisible to the operator (the dashboard UI calls them). So "one place" is satisfied at the FACE + GATE level, not by relocating action URLs.
- **Strategic/Long-term:** team-later, roles multiply; a single service-level gate + an action→role map is the extensible seam (add an action → classify it → done). A façade that re-exposes every action under `/admin` would have to grow a new route per action forever.
- **Risk/Failure:** the intrinsic-sign landmine (C5) — adding `DISPUTE_*` to `PaymentType` WITHOUT `ledger._SIGN` silently breaks every balance/solvency read. The dispute surface MUST be specified as schema + `_SIGN` + the balanced pair together. Second risk: a route-only gate misses the non-route callers (K4) → privilege hole.
- **Resource/Feasibility:** re-homing is cheap (swap the gate call in ~10 sites); the unbuilt-action 4-tuples are the real work, and they're already half-designed (the prior structural finding has the schema). Moderator-admission is the only authority with NO prior design.
- **Definitional/Internal-consistency:** does "capability not place" contradict the meaning finding's "Operator's Seat = one coherent role / one seat"? No — the meaning finding's "one seat" is the ROLE coherence (one human, one authority-set), not "one router." The capability model REALIZES the one-seat meaning: the gate is the seat's boundary; the face is where the operator sits. Consistent.
- **Frame-exit completeness (gating fires — inherited multi-value terms):** the inquiry inherits "operator" (now split admin/operator/moderator across the gate), "authority" (money/work/platform), "worklist" (verdict/extraction/release/dispute rows). Existence-enumeration of "the dashboard surface" project-wide: (TYPE) read-face vs action-set vs gate; (LAYER) HTTP-route vs service-function; (AGENT) operator/moderator/admin vs the bot vs the sweep (non-human callers of gated services). Role-assessment: the non-human callers (sweep, bot, clarifier fan-out) are load-bearing — they invoke gated/operator services → they FORCE the gate to be service-level (re-locate the gate from "route concern" to "service concern"). Verdict rigor: the clean-boundary verdict "the surface = the /admin router" FAILS — the action-set and the non-route callers exist outside it; the boundary that actually holds is the GATE (every operator-invoked op passes it), not the router.

### SV3 — Multi-Perspective Understanding

The model sharpens: the seat's structural surface = **a gate-capability + a read-face + a set of role-gated domain actions**. The gate is a SERVICE-level `require_role(user, action)` (because non-route callers exist), fed by an action→role map, backed by a stored `User.role`. `/admin` is the read/worklist face (admin-domain projections). The actions stay in their domain routers; they become "dashboard" by passing the gate. The unbuilt authorities are 4-tuples; the dispute one carries the `_SIGN` landmine. Major reframe from SV1: we are NOT relocating endpoints under `/admin`; we are unifying the GATE and extending the FACE.

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 (F-1, CENTER) — Is the seat's surface a PLACE (the `/admin` router) or a CAPABILITY (gate + face + gated actions)?
**Strongest counter-interpretation:** a dashboard is conventionally one app/router; consolidating all operator actions under `/admin` (a façade re-exposing verdict/faucet/extract) gives one discoverable surface, one place to gate, and a clean "this is the admin API" boundary.
**Why the counter fails (structural grounds):** the operator actions are *domain mutations* — verdict drives `services.verdict.rule_jump` (Jump+Settlement+notifications), faucet drives `services.wallet.grant_points` (ledger), extract drives `services.verification.verify_user` (VerificationData). A `/admin` façade cannot MOVE that logic (it lives in domain services with their own transaction boundary + tests); it can only RE-CALL it — adding a parallel thin route per action that duplicates wiring and doubles the gate surface. The façade buys "discoverability" at the cost of duplication, and it STILL needs the same gate. Meanwhile the property that actually unifies the seat — "passes the operator gate" — is present whether the action sits in `/admin` or `/tasks`. So the unifying structure is the gate, demonstrably, not the URL. The non-route callers (sweep, bot, clarifier fan-out) clinch it: they invoke gated operations with no route at all, so "the surface = a router" cannot even express them.
**Confidence:** HIGH (the duplication + the non-route callers are structural, not stylistic).
**Resolution:** the surface is a **CAPABILITY** = (a) a single role-GATE (service-level) + (b) the `/admin` READ/worklist FACE + (c) the role-gated domain ACTIONS in their domain routers. `/admin` is the read-face, not the relocation target.
**What is now fixed?** actions stay in domain routers; `/admin` grows reads/worklists + (newly) the dispute/release worklist views; the gate is the unifying structure.
**What is no longer allowed?** a `/admin` façade that re-exposes domain mutations; treating "the surface" as "the router."
**What now depends on this choice?** F-3 (re-homing = gate-swap at each domain site), F-4 (new action endpoints live in their domain router or `/admin` per domain-fit, but ALWAYS through the gate), the gate's service-level shape (F-2).
**What changed in the model?** the center moved from "router" to "gate-capability"; `/admin` demoted from "the dashboard" to "the read-face of the dashboard."
**PRESERVED flag:** if the user WANTS a `/admin` façade for UI convenience (one OpenAPI tag), that's a thin presentation choice layerable later — it does not change the model (the façade would still delegate to domain services through the one gate).

### Ambiguity 2 (F-2a) — Is the role-gate a per-ROUTE dependency or a per-ACTION service function?
**Strongest counter-interpretation:** FastAPI idiom is a route dependency (`Depends(require_role(...))`) — clean, declarative, per-endpoint.
**Why the counter fails (structural grounds):** at least three gated operations have NON-route callers — the expiry sweep (`sweep_expired_tasks`), the clarifier operator fan-out (`clarifier_drafts.py:224`), and (future) the bot calling services directly. A route-only dependency cannot protect a service called outside a request. The existing code already gates at the SERVICE level in `clarifier_drafts.py:201` — so service-level is the established, necessary shape.
**Confidence:** HIGH.
**Resolution:** the gate is a **service-level `require_role(user, action)`** (raises 403), OPTIONALLY wrapped as a route dependency for HTTP ergonomics. The action→role map (`money→operator / work→moderator / platform→admin`) is the classifier the gate consults.
**What is now fixed?** one `require_role` function replaces the ≥3 duplicated flat checks; the action→role map is the single source of the classification.
**What is no longer allowed?** inline `id not in OPERATOR_USER_IDS`; a route-only gate.
**What now depends?** every action site calls `require_role`; the map enumerates the actions.
**Model change:** the gate becomes a first-class named structure (the seam), not scattered conditionals.

### Ambiguity 3 (F-2b) — Maker-checker: per-ROLE split (now) vs per-TASK runtime separation (stored)?
**Strongest counter-interpretation:** real separation-of-duties requires the SAME person can't both verify and release the SAME task — a stored per-task check, or the control is theater.
**Why the counter fails — for NOW (structural grounds):** at solo scale the founder holds ALL roles, so a per-task check would block the founder from operating at all (they ARE both verifier and releaser); the roles finding explicitly deferred ENFORCEMENT to first-hire. The per-role split (moderator verifies / operator releases) is the structural realization NOW (the gate distinguishes the roles); the per-task stored constraint is a real future control, not a now one.
**Confidence:** HIGH (that per-role-now is right) / the per-task design itself is LOW-and-deferred.
**Resolution:** per-ROLE split is the structural NOW (the gate + the action→role map realize maker-checker); per-TASK runtime separation is a documented FORWARD seam (enforced at first-hire — a stored "who verified this task" check the release action consults).
**What is fixed?** maker-checker = the gate's role distinction now.
**What is no longer allowed?** claiming the surface ENFORCES per-task separation today.
**Depends:** the FORWARD seam needs a "verified_by" stamp on the jump/settlement to later block the same releaser — noted, not built.

### Ambiguity 4 (F-5a) — Moderator task-admission schema home: a `Task` column or a separate table?
**Strongest counter-interpretation:** reuse the launcher's existing `accept_jumpers_manually` / `launcher_review`.
**Why the counter fails (structural grounds):** those are the LAUNCHER's controls over THEIR task (a participation control); moderator admission is a PLATFORM control (flag/approve a task for policy) — different agent, different axis (the two-axes from the roles finding). Overloading the launcher fields would conflate the axes and let a launcher's setting collide with a moderator's verdict.
**Confidence:** MED (that they must be distinct is HIGH; column-vs-table is the open part).
**Resolution:** a DISTINCT admin-owned home. Lean: a `Task.admin_state` enum column (`active | flagged | suspended`) + an optional `flagged_reason` — minimal, queryable for a `/admin/worklist/flagged` view. PRESERVED flag: a separate `TaskFlag` table if multiple flags / flag-history are needed (graduation).
**What is fixed?** moderator admission ≠ launcher controls; it's a platform/admin-owned field.
**No longer allowed?** overloading `accept_jumpers_manually`/`launcher_review` for moderation.
**Depends:** the moderator flag/approve actions + a `/admin` flagged-task worklist read.

### Ambiguity 5 (F-5b) — Read-tiering: response-shaping by role vs endpoint-splitting by role?
**Strongest counter-interpretation:** split endpoints (admin-only routes for money) — simplest gate.
**Why the counter partially holds:** the truly admin-only data (total platform money, the system account, the audit face) is cleanly a SEPARATE concern → admin-gated endpoints. But a worklist that every role sees scoped to itself is better as ONE endpoint role-shaped, not N endpoints.
**Confidence:** MED.
**Resolution (hybrid):** admin-only DATA → admin-gated endpoints (overview money/solvency, system-account, audit); ROLE-SCOPED worklists → shared endpoints whose gate + query are role-shaped (the moderator sees verdict/extraction queues; the operator sees release/dispute). PRESERVED flag: exact tiering of `/admin/overview` (does the operator see money totals, or only their own queues?) — a policy leaf.
**What is fixed?** total-money/system-account/audit = admin-tier; worklists = role-scoped.
**Depends:** the gate's per-read action codes.

### Ambiguity 6 (F-5c) — Audit-face: graduate NOW (GET /admin/audit) or stay FORWARD?
**Strongest counter-interpretation:** the meaning finding deferred the audit-face to "second operator / real money."
**Why the counter is weakened NOW:** `audit.record` already EMITS on operator actions (the data exists), and the dispute action (F-4) NEEDS the audit trail as its evidence substrate. So a minimal read-only `GET /admin/audit` (admin-tier) is cheap and already-backed.
**Confidence:** MED.
**Resolution:** a minimal admin-tier `GET /admin/audit` read graduates to the NOW surface (the data exists; disputes need it); the FULL accountability face (immutable export, per-operator scoping) stays FORWARD. PRESERVED flag: now-vs-forward is the user's call; lean now-minimal.
**What is fixed?** the audit stream gets a read-face seam in the surface model.

### Ambiguity 7 (F-5d) — System User (G3): a real reserved row NOW, or stay a derived aggregate?
**Strongest counter-interpretation:** for points-scale reads a derived aggregate suffices (the built solvency already derives the reserve).
**Why the counter fails once disputes exist:** the dispute action's loss-bearer can be `system` (G2) — "the platform absorbs the loss" must DEBIT a real account, or there's no row to debit and solvency can't see it. The built solvency reads (R1) already compute a reserve; a real system User makes "system absorbs" a real ledger position those reads pick up.
**Confidence:** MED (HIGH that the dispute action needs it; the reads can stay derived until then).
**Resolution:** the surface model RESERVES a real system User as the dispute action's counterparty (built WITH the dispute 4-tuple, F-4); the BUILT reads need no change until disputes exist (derived aggregate is fine now). PRESERVED flag: introduce the row now vs with-disputes — lean with-disputes (no need before).

### SV4 — Clarified Understanding

The surface is a **gate-capability + read-face + gated domain actions**. Seven ambiguities resolved: capability-not-place (HIGH); service-level gate (HIGH); per-role-now / per-task-forward maker-checker (HIGH/deferred); moderator-admission = a distinct admin-owned `Task.admin_state` (MED); read-tiering = hybrid (admin-only data split, worklists role-shaped) (MED); audit-face = minimal-now (MED); system-User = with-disputes (MED). Open policy leaves preserved as flags (façade-or-not, admin_state column-vs-table, overview money-tiering, audit now-vs-forward, system-User now-vs-with-disputes).

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed:**
- The surface = gate-capability + `/admin` read-face + role-gated domain actions (NOT a router-relocation).
- The gate = one service-level `require_role(user, action)` + an action→role map; `User.role` = a stored nullable enum (null=member).
- Re-homing the 6 built reads = a gate-swap (`require_operator`→`require_role`), not a rewrite.
- Each unbuilt authority = schema-home + endpoint + view-row + role-gate.
- Dispute schema = `Dispute` + `DISPUTE_DEBIT/DISPUTE_CREDIT` + `Payment.dispute_id` + **`ledger._SIGN` updated in the same change** (the landmine is now a fixed constraint).
- Moderator admission ≠ launcher controls (a distinct `Task.admin_state`).
- KYC bytes stay metadata-only in the surface (PII-tier still open).

**Eliminated:** the `/admin` façade as the model; a route-only gate; overloading launcher fields for moderation; adding DISPUTE types without `_SIGN`; exposing KYC bytes.

**Viable (open leaves):** façade-as-thin-presentation (later); `admin_state` column vs `TaskFlag` table; `/admin/overview` money-tiering exactness; audit-face now-vs-forward; system-User now-vs-with-disputes; per-task maker-checker enforcement (first-hire).

### SV5 — Constrained Understanding

The structural model is now a **NOW/FORWARD layered delta over the built code**:
- **NOW (unblocked):** (1) add `User.role` + the `require_role`/action→role gate, replacing the ≥3 flat checks; (2) re-home the 6 built reads through the gate; (3) the gate seam is the spine the rest hangs on.
- **NOW (designed, buildable):** the three action 4-tuples — release (`auto_release` + `/admin/worklist/releases` + release action, operator), dispute (`Dispute`+`DISPUTE_*`+`dispute_id`+`_SIGN` + resolve action with loss-bearer×beneficiary, operator), moderator-admission (`Task.admin_state` + flag/approve actions + a flagged worklist, moderator).
- **FORWARD (seams):** `GET /admin/audit` (minimal now / full later), per-task maker-checker enforcement, read-tiering hardening, system-User row (with disputes).

---

## Phase 5 — Conceptual Stabilization

Model fit: the model did not require patching across perspectives — each perspective (technical, operator, strategic, risk, frame-exit) reinforced the gate-as-spine + face/action split. No Accommodation trigger. The one genuine tension (façade convenience) resolved cleanly to "thin presentation layer, not the model."

### SV6 — Stabilized Model

**The structural surface of the Operator's Seat is a CAPABILITY, not a place — three parts bound by one gate:**

1. **The GATE (the spine).** A single service-level `require_role(user, action)` that replaces the ≥3 duplicated flat `OPERATOR_USER_IDS` checks, backed by a stored `User.role` (nullable enum; null = member) and an **action→role map** (the generative rule: money→operator · work→moderator · platform→admin). Service-level because non-route callers (sweep, bot, clarifier fan-out) invoke gated operations. This is what makes any endpoint "part of the dashboard."

2. **The READ-FACE (`/admin`).** The admin-domain projections + worklists (already built: overview+solvency, users, verdict/extraction queues; to add: release + dispute + flagged worklists). Re-homed to roles by a gate-SWAP, not a rewrite. Read-tiering: admin-only DATA (total money, system account, audit) on admin-gated routes; role-scoped WORKLISTS as role-shaped shared endpoints.

3. **The ACTIONS (role-gated domain operations, in their domain routers).** verdict (`/tasks`, moderator) · extract (`/verification`, moderator) · faucet (`/wallet`, admin) · draft-resolution (`/tasks/drafts`, operator/moderator) · cancel/sweep (`/tasks`) — each passing the one gate. The UNBUILT authorities each = schema-home + endpoint + view-row + role-gate: **release** (operator), **dispute** (operator; carries the `_SIGN` landmine — schema + `_SIGN` + balanced pair specified together), **moderator task-admission** (moderator; a distinct `Task.admin_state`, NOT the launcher's controls).

**Organizing axis = NOW/FORWARD:** NOW = the gate seam + `User.role` + re-homing the built reads (the unblocked spine) and the three designed 4-tuples; FORWARD = the audit-face graduation, per-task maker-checker enforcement, read-tiering hardening, the system-User row.

**Difference from SV1:** SV1 saw "a router + scattered actions to tidy + roles bolted on the gate." SV6 sees the GATE as the seat's defining structure (the actions are domain ops that are admin only because they pass it), `/admin` as merely the read-FACE, re-homing as a cheap gate-swap, and each new authority as a 4-tuple with the dispute one carrying a named correctness landmine. The deliverable is a layered delta over the built code, not a greenfield endpoint list.

**Preserved OPEN decisions (policy leaves, not blockers):** (1) a thin `/admin` façade for UI discoverability — later, optional; (2) `Task.admin_state` column vs a `TaskFlag` table; (3) `/admin/overview` money-tiering exactness (does the operator see totals?); (4) audit-face now-minimal vs forward-full; (5) system-User row now vs with-disputes; (6) per-task maker-checker enforcement timing (first-hire); (7) the KYC-extract PII-tier (still open from the roles finding — keep metadata-only meanwhile).

**Saturation:** perspective-saturated (technical/operator/strategic/risk/frame-exit converged on the gate-spine; no new anchor TYPES in the last two). Ambiguity-resolution ratio: 7/7 centered ambiguities resolved (4 HIGH, 3 MED), 7 policy leaves explicitly OPEN. SV1→SV6 delta: large (router→gate-capability). Anchor diversity: constraints (code) + insights + structural points + principles + meaning-nodes, from ≥5 perspectives.
