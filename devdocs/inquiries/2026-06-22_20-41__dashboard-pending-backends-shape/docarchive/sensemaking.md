# Sensemaking — dashboard pending-backends shape

## User Input

```text
devdocs/inquiries/2026-06-22_20-41__dashboard-pending-backends-shape/_branch.md
CONSUME (same folder): surfacing.md (50 facets + frontier F-1…F-5) + articulate_simple.md.
STRUCTURAL layer — build the stable conceptual structure (anchors + relational claims) over
the surfaced facets: the per-backend SHAPE + ACTIVATION map for the 4 pending dashboard
backends, organized by read-view / new-entity+action / new-flow KINDS. NOT building, NOT
re-opening the priors. Job: (1) anchors (the KINDS spine + per-backend shape/activation),
(2) relational claims (KIND⇒COST⇒TIMING, the within-backend splits, the staged order, the
reuse-ratio), (3) resolve F-1…F-5, (4) the Inherited Commitments re-test (Synthesis Trigger).
(Full confirmed code facts + settled-priors list are in the skill invocation + _branch.md.)
```

---

## SV1 — Baseline Understanding

Four dashboard sections have no backend. The naive read: "four endpoints to build, deferred for now." The slightly-less-naive read (from the prebuild inquiry): they're not equal — two are cheap read-views, one is a designed-but-heavy dispute system, one is a staff-invite flow. The task is to pin down each one's concrete shape (endpoints/schema/service/entity) and what it takes to turn each on, organized so the cheapness/heaviness and the now/later are legible — without building anything or re-litigating the dispute/role/UI designs already settled.

---

## Phase 1 — Cognitive Anchor Extraction

### Constraints (limits, requirements, boundaries)
- **C1** — Determine SHAPE + ACTIVATION only; do NOT build. (the deliverable boundary)
- **C2** — Do NOT re-open the settled priors (dispute-meaning, structural-surface, role-authority, UI design); consolidate/re-test only.
- **C3** — The read pattern is FIXED: `list_users(db,page,size)→(rows,total)` + per-row subquery aggregates + a `*Row` schema + `require_operator` gate. Any read-view must mirror it.
- **C4** — KYC data-minimization: `UserDetail`'s verification block serves names + queryable attributes only; the encrypted bytes stay withheld (the `ProofRow` "metadata only" precedent).
- **C5** — The money path is exactly-once + double-entry; any REVERSE event must ride the existing `_SIGN`/system-User ledger, not a parallel one.
- **C6** — The capability layer is the single UI gate; any new action (resolve-dispute) needs a `Capability` enum value + a `ROLE_CAPABILITIES` assignment, or the UI can't gate it.

### Key Insights (non-obvious implications)
- **KI1** — The 4 backends are not 4 points on one cost line; they are **3 KINDS** (read-view ×2, new-entity+action ×1, new-flow ×1), and the KIND — not the backend's name — predicts its shape, its cost, and *what* it reuses.
- **KI2** — **COST and TIMING are different axes that merely correlate.** COST is driven by KIND (read-view < new-flow < new-entity). TIMING is driven by **referent-existence** (build it when there's something for it to act on): read-views are needed NOW (the founder triages daily), Staff&Roles at the FIRST HIRE, Disputes at the FIRST REAL DISPUTE. The cheap things happen to be the needed-now things — correlation, not causation.
- **KI3** — **Disputes is not monolithic.** Its cost splits twice: by regime (DEFLECT reuses the built `release_jump`/`close_out`; REVERSE adds the entity-keyed counter-event + `DISPUTE_*` types) and by read-vs-action (the dispute *lane* is a cheap read-view over the new entity; the *resolve* action is the money-path work). The expensive part is narrowly the REVERSE-resolve.
- **KI4** — **The invite is the existing register→verify-token flow wearing a new label.** register already does "create the user → send a token → user activates"; accept-invite is "create the user (with role) → send an invite token → user sets password." Maximal reuse is not a stretch; it's the precedent.
- **KI5** — **Showing roles is a read-view concern; granting roles is the new-flow concern.** role-visibility (who-is-what) is a field on `UserRow`/`UserDetail`, NOT on `/auth/me`. This splits "Staff&Roles" cleanly: the *display* rides the cheap read-views; only the *invite/grant/MIGRATE* is the deferred new-flow.

### Structural Points (core components + relationships)
- **SP1** — The KINDS taxonomy is the SPINE; the four backends hang off it as {read-view: Tasks, user-detail}, {new-entity+action: Disputes}, {new-flow: Staff&Roles}.
- **SP2** — Per-backend, two anchors: a SHAPE anchor (endpoints + schema + service/entity) and an ACTIVATION anchor (steps + deps + cost + when).
- **SP3** — The reuse graph: read-views→`list_users` pattern; Disputes→`release_jump`/`close_out` (DEFLECT) + `_SIGN`/system-User ledger (REVERSE) + worklist `(rows,total)` (lane); Staff&Roles→`TokenPurpose`/`get_user_from_token`/`reset_password`/`emailer` (invite) + `User.role`/`capabilities_for` (grant).
- **SP4** — The activation roadmap is a 3-stage sequence keyed on referent-triggers: NOW (read-views) → FIRST-HIRE (invite/grant/MIGRATE) → FIRST-REAL-DISPUTE (Dispute entity/lane → DEFLECT-resolve → REVERSE-resolve).

### Foundational Principles (assumptions, axioms)
- **FP1** — Cheapest-correct-resolution: where a backend mirrors a built pattern, "build it" means "write the analog," not "design a subsystem." (grounds the read-view + invite cost estimates)
- **FP2** — Referent-gated deferral: don't build what has nothing to act on yet (no staff → no invite; no disputes → no Dispute entity). Deferral is honest scoping, not debt.
- **FP3** — The seam was pre-built on purpose: the capability-shim + role EXPAND mean the deferred new-flow is a bolt-on (zero UI rework — the UI gates on caps that re-source under role).

### Meaning-Nodes (central concepts)
- **MN1** — KIND (read-view / new-entity+action / new-flow) — the organizing category.
- **MN2** — referent-trigger (now / first-hire / first-real-dispute) — the timing driver.
- **MN3** — reuse-vs-add — the per-backend ledger of what's already built vs net-new.
- **MN4** — the within-Disputes 2×2 ({DEFLECT,REVERSE}×{lane,action}) — the cost-staging structure.

### SV2 — Anchor-Informed Understanding
The deliverable is not "4 endpoint specs." It's a **KINDS-spined map** where each backend's shape and cost fall out of its KIND, and its *timing* falls out of a separate referent-trigger axis. The read-views are cheap-and-now because the founder needs them and they mirror `list_users`; Staff&Roles and Disputes are deferred not (merely) because they're costly but because their referents (staff, disputes) don't exist yet — and both decompose into cheaper sub-parts (role-display rides the read-views; the dispute-lane is a read-view over the new entity; DEFLECT-resolve reuses built code). The heavy, genuinely-expensive nucleus shrinks to one thing: the REVERSE-resolve money event.

*Meta-Inspection (post-SV2): H4 (concept names) — "read-view/new-entity/new-flow" and "referent-trigger" are loop-coined; tested in Phase 3 (AC-6). H5 (motivating examples) — the KINDS are induced from these 4 specific backends; the specific-vs-pattern cue is tested in Phase 3 (AC-7).*

---

## Phase 2 — Perspective Checking

**Technical / Logical.** The read-views are mechanically a near-copy of `list_users` (confirmed: `(rows,total)` + `func.count` subquery aggregates). The invite is mechanically `register` (create user + token) + `reset_password` (token + set password). The dispute REVERSE is mechanically a new `PaymentType` pair fired through the existing `_SIGN`/system-User ledger, keyed by `dispute_id`. → New anchor **A-tech**: every one of the 4 has a *named existing function it mirrors* — none is greenfield architecture.

**Human / User (the founder, sole operator).** Daily reality: the founder reviews tasks/users to triage. The read-views serve that NOW. The founder is the only admin (the `OPERATOR_USER_IDS`→admin backfill) — there is literally no second person to invite or to grant a role to, and no counter-party raising disputes at points-scale. → New anchor **A-need**: timing is set by *who/what exists in the founder's world today*, confirming KI2 (referent-gated timing).

**Strategic / Long-term.** The pre-built capability+EXPAND seam means the deferred clusters activate without rework. The strategic move is to spend NOW only on what mirrors built patterns (read-views), and pre-name the triggers (first-hire, first-dispute) so the deferred work is *scheduled*, not forgotten. → New anchor **A-strat**: the map should emit named triggers, not vague "later."

**Risk / Failure.** Where could the cheap story be wrong? (a) The invite "shell user" could collide with open-register or appear as a ghost in `/admin/users`. (b) The Disputes "DEFLECT needs no entity" claim could mislead into shipping a dispute lane with nothing to read. (c) `TaskStatus.DISPUTED` (vestigial) could get wired as the dispute source of truth. (d) `UserDetail` could leak KYC bytes if shaped carelessly. → New anchors **A-risk-a..d** (each becomes an ambiguity-collapse or a fixed constraint).

**Resource / Feasibility.** Solo founder, finite hours. The read-views are an afternoon each (mirror an existing function). The invite cluster is a few endpoints on a ready seam. The Dispute entity+REVERSE is the only multi-day item — and it has no referent yet, so its cost lands when there's revenue to justify it. → confirms FP1+FP2.

**Ethical / Systemic.** KYC minimization (C4) is the one ethical edge — `UserDetail` must not become a KYC-byte leak. The existing `ProofRow` "metadata only" precedent is the guardrail. → fixes C4 as non-negotiable.

**Definitional / Internal Consistency.** Does "read-view" hold for the Disputes *lane*? The lane reads the new `Dispute` table — so it is a read-view *over a not-yet-existing entity*. That's consistent (it's cheap *conditional on* the entity existing) but it means the lane is NOT shippable in the read-view-now stage; it's gated on the entity. The taxonomy holds if we say: the Disputes *backend* is new-entity+action KIND; the lane is a read-view *sub-part* that inherits the entity's timing. No contradiction, but a needed precision.

**Definitional / Frame-exit Completeness.** *Gating: FIRES* — the inquiry's committed structures inherit multi-value terms from priors: DEFLECT/REVERSE (2 distinct regimes, distinct propositions), the read-view/new-entity/new-flow KINDS (3 distinct values), the MIGRATE (from role-authority). Applying the four meta-categories:
  1. **Existence Enumeration.** What does "the dashboard backend" / "activation" refer to project-wide that this frame might exclude? (i) Other pending sections? — the NAV's Money/Treasury binds to *built* endpoints; Board/Inbox built. So the 4 IS the complete pending set. (ii) "Disputes" has a **member-facing referent** (a party opening a claim) the operator-only frame excludes. (iii) "Activation" has a **frontend-wiring referent** (de-placeholdering the `fe-admin/` section) beyond the backend endpoint.
  2. **Role Assessment.** The party-initiated claim-intake: role = who opens a dispute. Is the dispute-lane's coherence preserved if party-initiated is ignored? YES — the operator files on a party's behalf at launch. → Re-locate party-initiated to a deferred member-flow; the dashboard operates on the **operator-intake slice**. The frontend-wiring: role = turning the placeholder into a live pane. Coherence of "make it active" preserved if ignored? NO — a backend with no wired UI isn't "active" in the dashboard. → Re-locate: each backend's activation carries a thin **frontend-wiring tail** (placeholder→pane) that this backend-shape frame brackets but must flag, not drop.
  3. **Verdict Rigor.** The "operator-only intake is fine at launch" verdict — strongest counter: a jumper cheated and the launcher needs to raise it themselves without emailing the founder. Structural test: at points-scale (test currency, founder-mediated), there's no volume that overwhelms founder-mediated intake; the member-facing intake is a scale feature, not a correctness one. Counter fails on scale grounds → verdict HOLDS (operator-intake at launch), but tagged: revisit at real-money scale.
  4. **Residual.** Any frame-exit concern not captured? The `resolve_dispute` capability is an in-frame ADD (caught, F-5), not a frame-exit. The role-on-/me question is in-frame (F-3). No further residual; terminate.

**Phase / Calibration-State.** *Required (the inquiry's timing rules are phase-dependent) and FIRES:* the "now vs first-hire vs first-real-dispute" timing depends on the project's phase (solo + points-scale). Does the read-view-now rule depend on calibration the project has? It depends only on "the founder triages today" — true now. Do the deferrals depend on a phase not yet reached? YES by design — first-hire and first-real-dispute are future phases. The early-stage default is correct: build the now-referent reads, schedule the rest on named phase-triggers. No calibration the project lacks is assumed. → confirms the roadmap is phase-honest.

### SV3 — Multi-Perspective Understanding
The map sharpens into **two orthogonal axes + a reuse ledger**: COST⇐KIND (build-effort) and TIMING⇐referent-existence (the trigger), with every backend mirroring a *named built function* (A-tech) so "build" means "write the analog." Three precisions arrived: (1) the Disputes *lane* is a read-view sub-part gated on the entity (not shippable in the now-stage); (2) role-*display* relocates to the read-views, leaving only invite/grant/MIGRATE as the deferred new-flow; (3) activation carries a bracketed-but-flagged frontend-wiring tail, and the dispute member-intake relocates to a deferred member-flow. The risk perspective seeded four checks (shell-user collision, lane-without-entity, vestigial DISPUTED, KYC leak) now entering ambiguity collapse.

*Meta-Inspection (post-SV3): H1 (candidate set) — are the 4 backends really distinct, or do any collapse? Tasks vs user-detail are distinct entities (Task vs User aggregates) — distinct. H2 (frame scope) — handled by Frame-exit above. H3 (question framing) — "make them active" correctly includes the frontend-wiring tail (caught above), not just endpoints. H7 — handled by Phase/Calibration above.*

---

## Phase 3 — Ambiguity Collapse

### AC-1 (F-1) — The invite token-subject fork
**Ambiguity:** Does the invite token encode a pre-created shell `User` row's id (max reuse), or carry an email+role payload with no user until accept?
**Strongest counter-interpretation:** The payload-token (no shell user) avoids a half-account that could (a) collide with open-register on the same email, (b) appear as a passwordless ghost in `/admin/users`, (c) be a login target with no password.
**Why the counter fails (structural grounds):** The codebase's *existing* activation flow already creates the user first, then sends a token: `register` → create `User` → `send_verification_email(create_email_verify_token(user.id))`. A freshly-created user with no password hash is *already* the system's natural pre-activation state (can't log in until set). The invite is structurally identical to register-then-verify, except the token grants role and the email is operator-initiated. The shell-user "risks" are already-solved states: ghost-in-list → filter by an `invited`/`is_active` flag (or the absent password hash); open-register collision → the admin controls invite issuance and register can reject an already-invited email. The payload-token, by contrast, would *diverge* from the built `get_user_from_token(db, token, TokenPurpose.X)→User` machinery (which resolves a token to an existing user), forcing new no-user-yet token-handling code. The counter optimizes away a problem the existing flow already handles, at the cost of abandoning the reuse.
**Confidence:** HIGH (the register→verify precedent is structural evidence, not just precedent-citation).
**Resolution:** **Shell-user shape.** `POST /admin/invite {email, role}` creates a `User` (role set, no password) + sends `create_invite_token(user.id)` (a new `TokenPurpose.INVITE`) via the existing `emailer`. `POST /auth/accept-invite {token, password}` = `reset_password` + the role already on the row.
**What is now fixed?** The invite token reuses `TokenPurpose`/`get_user_from_token`; accept-invite mirrors `reset_password`; the role is assigned at invite-creation (on the shell row), not at accept.
**What is no longer allowed?** A from-scratch invite-token subsystem; a no-user-until-accept payload token.
**What now depends on this?** The Staff&Roles activation cost (drops to "two near-copies of existing endpoints + one enum value"); the first-hire trigger's bolt-on claim.
**What changed in the model?** Staff&Roles' invite half is confirmed *maximal-reuse*, hardening FP3 (bolt-on seam).

### AC-2 (F-2) — The within-Disputes staging
**Ambiguity:** How does Disputes decompose into shippable stages — and is the surfacing claim "DEFLECT needs NO Dispute object" right?
**Strongest counter-interpretation:** Disputes is one indivisible new-entity+action backend; you build it whole when disputes become real.
**Why the counter fails (structural grounds):** The dispute-meaning + structural-surface designs already separate the regimes by money-state: DEFLECT (funds held) re-rules via the built `release_jump`/`close_out`; REVERSE (funds paid) needs the `dispute_id`-keyed counter-event + `DISPUTE_*` types. These are mechanically different code paths with different costs — so "indivisible" contradicts the settled design. **But the surfacing claim is also imprecise and must be refined:** "DEFLECT needs no Dispute object" is true for the *money mechanics* (re-ruling a held jump touches no new table) but FALSE for the *dashboard*, which needs a persisted claim record to show a lane and to attribute an outcome. So the entity is needed as soon as you want a dispute *lane at all*; the cost split lives in the **resolve action**, not the entity.
**Confidence:** HIGH (grounded in the settled regime split + the dashboard's read requirement).
**Resolution:** Structure Disputes as a **dependency-ordered 2×2**: (foundation) the `Dispute` entity + migration + `GET /admin/worklist/disputes` lane [read-view over the new entity] → (cheap action) DEFLECT-resolve [reuses `release_jump`/`close_out`, writes outcome to the entity] → (expensive action) REVERSE-resolve [adds `DISPUTE_*` `PaymentType`s + the `dispute_id`-keyed `_SIGN`/system-User counter-event] → all gated by a new `resolve_dispute` capability.
**What is now fixed?** The Dispute entity is the foundation for *any* dispute UI; the lane reads it; DEFLECT-resolve is the cheap half; REVERSE-resolve is the genuinely-expensive nucleus.
**What is no longer allowed?** Treating Disputes as one undifferentiated cost; shipping a dispute lane with no entity; claiming DEFLECT needs no persistence (it needs the claim record, just not new *money* mechanics).
**What now depends on this?** The activation roadmap's Disputes stage; the cost honesty (the "expensive" label narrows to REVERSE-resolve).
**What changed in the model?** KI3 sharpened — the entity is shared foundation; the cost split is in the action, refining the surfacing gap.

### AC-3 (F-3) — Is role-on-/me needed now?
**Ambiguity:** Does the dashboard need `role` added to `/auth/me`, or is capability-derivation enough?
**Strongest counter-interpretation:** The Staff section must show who-holds-what role, so role must be exposed — add it to `/me`.
**Why the counter fails (structural grounds):** Two distinct needs conflate here. (1) The founder's *own* console gates on capabilities (`app.js`'s `can(cap)` — confirmed); the `rolechip` is cosmetic, derived from caps. So `/me`-role is not needed for self. (2) Showing *others'* roles (the Staff section) is a read over the user list — a `role` field on `UserRow`/`UserDetail`, NOT on `/me`. The counter routes an others-display need through the wrong endpoint (`/me` is self-only). Role-display is a read-view concern; `/me` is unaffected.
**Confidence:** HIGH.
**Resolution:** **role-on-/me is optional-now (cosmetic).** Add `role` to `UserRow`/`UserDetail` (read-view extension) so the Staff section + user-detail can show who-is-what. Defer/skip role-on-`/me` (the rolechip stays cap-derived until there's a reason).
**What is now fixed?** role-*display* rides the read-views (UserRow/UserDetail gain a `role` field); role-on-/me is not in the critical path.
**What is no longer allowed?** Blocking the Staff section on a `/me` change; treating role-display as part of the deferred new-flow.
**What now depends on this?** Staff&Roles' new-flow shrinks to invite+grant+MIGRATE (display already covered by the read-views); the first-hire cluster's contents.
**What changed in the model?** KI5 confirmed — display/grant split; the read-views quietly absorb role-visibility.

### AC-4 (F-4) — KIND⇒COST⇒TIMING: one chain or two axes?
**Ambiguity:** Is "read-view=cheap=now, new-flow=moderate=first-hire, new-entity=expensive=real-money" a single monotone chain (the surfacing framing)?
**Strongest counter-interpretation:** It IS one clean chain — cost and timing move together, so cost predicts when to build.
**Why the counter fails (structural grounds — Clean Resolution Trap guard):** Counter-examples from within the set break the monotonicity: the Disputes *lane* is a read-view (cheap) yet timed LATE (gated on the entity/real-money); a hypothetical urgent dispute at points-scale would force the expensive entity EARLY despite its cost. So timing is not a function of cost. The actual timing driver is **referent-existence** (build when there's something to act on): read-views→the founder triages now; invite→a hire exists; Dispute entity→a dispute exists. Cost and timing *correlate* (the needed-now things happen to be the cheap things) but are caused by different variables (KIND vs referent). Collapsing them hides that you build read-views because they're *needed*, not because they're *cheap* — and you'd build an expensive thing early if its referent appeared.
**Confidence:** HIGH (internal counter-examples are structural disproof of the single-chain reading).
**Resolution:** **Two orthogonal-but-correlated axes:** COST⇐KIND (build-effort) and TIMING⇐referent-trigger (now / first-hire / first-real-dispute). The roadmap orders by the TIMING axis; the COST axis annotates each item's effort.
**What is now fixed?** The finding's spine = COST⊥TIMING (correlated, not identical); the roadmap sequences on referent-triggers, not on cost.
**What is no longer allowed?** "Build it because it's cheap" / "defer it because it's expensive" reasoning; the single monotone chain.
**What now depends on this?** The whole activation roadmap's justification (now=needed, later=no-referent-yet).
**What changed in the model?** The naive surfacing chain refined into KI2 — a genuine SV-delta.

### AC-5 (F-5) — The resolve_dispute capability ADD
**Ambiguity:** Is the capability layer "done," or does Disputes need a capability extension?
**Strongest counter-interpretation:** The capability layer is built (6 values); no change needed.
**Why the counter fails (structural grounds):** The 6 values (verify_proof, extract_attribute, release_payment, resolve_clarifier_draft, add_funds, view_dashboard) contain no dispute capability. The UI gates every action on a capability (C6); a resolve-dispute action with no capability cannot be gated → either ungated (wrong) or unreachable. So the layer is *built but not complete for Disputes*.
**Confidence:** HIGH (mechanical — the enum is enumerable and lacks the value).
**Resolution:** Fold a `resolve_dispute` `Capability` value + its `ROLE_CAPABILITIES` assignment (admin via `_ALL`; operator) into the Disputes activation cost.
**What is now fixed?** Disputes' activation includes a capability-enum ADD + `ACTION_CAPABILITY` mapping for the resolve action.
**What is no longer allowed?** Calling the capability layer "untouched" by Disputes.
**What now depends on this?** The Disputes activation checklist (entity + migration + DISPUTE_* types + resolve_dispute cap + lane + resolve action).
**What changed in the model?** The reuse-vs-add ledger for Disputes gains one ADD line.

### AC-6 (load-bearing concept test) — "read-view / new-entity+action / new-flow" + "referent-trigger"
**Ambiguity:** Are these loop-coined neologisms, or do they name real structural distinctions in the project's vocabulary?
**Strongest counter-interpretation:** They're invented labels imposed on 4 backends that could be described plainly ("two list pages, a dispute system, a staff feature").
**Why the counter fails (structural grounds):** Each KIND maps to a *distinct code consequence*: read-view = no new table/migration/type (mirror `list_users`); new-entity+action = a new model + migration + `PaymentType` additions + a capability; new-flow = new endpoints + token-purpose on a built column, no new entity. These are not stylistic labels — they predict exactly which artifacts get touched. "referent-trigger" similarly names a real thing (the founder has no staff/disputes today). The labels earn their place by being *predictive*, not decorative. (User-language note: the user's own words were "their shape and what's needed to make them active" — KIND→shape, referent-trigger→when-active; aligned.)
**Confidence:** HIGH.
**Resolution:** Keep the KINDS + referent-trigger as the finding's organizing vocabulary; they are structural, not cosmetic.

### AC-7 (specific-vs-pattern cue) — Are these 4 the whole problem, or a sample?
**Ambiguity:** Is the KINDS taxonomy a generalization claim about "all admin backends," or scoped to these 4?
**Strongest counter-interpretation:** The 4 are just examples; the finding should generalize the taxonomy to all future endpoints.
**Why the counter fails (structural grounds):** The `_branch.md` Scope Check already settled this: "address THESE 4 specific backends… not a general 'all possible admin endpoints' pattern. The KINDS taxonomy that emerges is a tool for the 4, not a generalization mandate." The 4 are the dashboard's complete pending set (Frame-exit Existence Enumeration confirmed). Generalizing would over-reach the ask.
**Confidence:** HIGH.
**Resolution:** Scope the map to the 4; note the KINDS as a *reusable lens* (a side-observation), not a generalization deliverable.

### SV4 — Clarified Understanding
All five frontier flags resolved HIGH-confidence. The map is now: **a KINDS-spined, referent-triggered, reuse-grounded per-backend shape+activation map** where (1) the invite is maximal-reuse shell-user; (2) Disputes is a dependency-ordered 2×2 with the entity as shared foundation and REVERSE-resolve as the only expensive nucleus; (3) role-display rides the read-views, leaving invite/grant/MIGRATE as the deferred new-flow; (4) COST⊥TIMING (correlated); (5) Disputes' cost includes a `resolve_dispute` cap. No longer viable: the single cost-chain, the from-scratch invite, the indivisible-Disputes, role-on-/me as critical, "capability layer untouched."

---

## Phase 4 — Degrees-of-Freedom Reduction

**Now fixed:**
- The read pattern (`list_users` mirror) for Tasks + user-detail; their schemas (`TaskRow`/`TaskDetail`, `UserDetail` with role + metadata-only verifications).
- The invite shape (shell-user + `TokenPurpose.INVITE` + accept-invite≈`reset_password`).
- The Disputes dependency order (entity → lane → DEFLECT-resolve → REVERSE-resolve) + its full ADD list.
- The timing axis = referent-triggers (now / first-hire / first-real-dispute).
- role-display on the read-views; role-grant over built `User.role`.

**Eliminated:**
- Single monotone cost=timing chain; from-scratch invite token system; indivisible Disputes; role-on-/me as a blocker; "build because cheap."

**Remaining viable (genuinely open, flagged — not collapsed):**
- **O-1** — Dispute claim-intake at real-money scale: operator-only (held now) vs adding party-initiated (a member-flow). Held operator-only at launch; revisit at scale. (deferred decision, not a now-blocker)
- **O-2** — The `_branch.md` notes the deliverable depth could be buildable-spec vs shape-sketch. Resolved toward **buildable-sketch depth-matched to KIND** (light for read-views, consolidated-spec for Disputes/invite) — but the exact field-by-field schema is left for build-time, not frozen here.
- **O-3** — Whether the read-views ship as ONE stage or Tasks-then-user-detail. Trivial ordering; left to build-time (both are now-stage).

These are deferred *decisions* and *build-time grain*, not unresolved ambiguity in the map.

### SV5 — Constrained Understanding
The solution space is reduced to a single coherent map with three activation stages keyed on referent-triggers, each backend's shape pinned to a named built pattern, and the only genuinely-open items being a real-money-scale intake decision (O-1) and build-time schema grain (O-2/O-3). The map is buildable-ready without being over-frozen.

---

## Phase 5 — Conceptual Stabilization

### Inherited Commitments Re-test (Synthesis Trigger — required)

**IC-1 — dispute-meaning's DEFLECT/REVERSE + three-outcome fault.** *Re-tested.* The consolidated `Dispute` entity carries `regime ∈ {deflect, reverse}` (the money-state routing) and `outcome ∈ {reject, system-absorbs, claw-capped}` (the three-outcome fault); the resolve action routes on `regime`. The fields map 1:1 to the finding's model. **Realizes it ✓** — evidence: the regime field encodes the held-vs-paid routing the finding defines; the outcome enum is the finding's exact three-way fault.

**IC-2 — structural-surface's REVERSE mechanics (dispute_id key, balanced pair, _SIGN, system-User).** *Re-tested against real code.* The ledger `_SIGN`/double-entry convention + the reserved system-User EXIST (the money loop — confirmed via `schemas/admin.py`'s `platform_reserve`/system-account references + the settlement design). The REVERSE counter-event is `dispute_id`-keyed (the entity's PK doubles as the money-event correlation key) and fires as a balanced pair on the existing ledger, adding only `DISPUTE_*` `PaymentType`s. **Realizable on the built ledger ✓** — evidence: system-User + `_SIGN` confirmed present; the counter-event reuses them, ADDs only the types. *Caveat flagged:* the exact `DISPUTE_*` type set (e.g., `DISPUTE_CLAWBACK`, `DISPUTE_ABSORB`) is consolidated-from-design but not yet enumerated in code — a build-time ADD, correctly deferred.

**IC-3 — role-authority's invite seam + EXPAND'd User.role.** *Re-tested against real code.* accept-invite assigns `User.role` (built nullable enum); role-grant writes `User.role`; `capabilities_for` already re-sources from role (built EXPAND). The invite reuses `TokenPurpose`/`get_user_from_token`/`reset_password` (all confirmed present). **Lands on the built seam ✓** — evidence: `User.role` + `capabilities_for` re-sourcing + the token machinery all grep-confirmed this session. The MIGRATE (cut `OPERATOR_USER_IDS` gates → `require_capability`) is correctly inherited as the deferred Phase-2 tail.

**IC-4 — the read-views mirror the BUILT list_users pattern.** *Re-tested against real code.* `list_users(db,page,size)→(rows,total)` with per-row `func.count` subquery aggregates + the `UserRow` schema (confirmed via `services/admin.py` + `schemas/admin.py` this session). `TaskRow`/`TaskDetail`/`UserDetail` mirror the `(rows,total)`+subquery-aggregate idiom exactly. **Mirrors it ✓** — evidence: the `list_users` signature + the `UserRow` field set + the worklist services' shared `(rows,total)` shape were read directly.

All four inherited commitments **re-tested with cited evidence; none inherited-without-re-test.** One build-time caveat flagged (IC-2's `DISPUTE_*` type enumeration).

### SV6 — Stabilized Model

**The per-backend shape + activation map = a KINDS-spined, referent-triggered, reuse-grounded structure:**

**The spine (two axes + a ledger):**
- **COST ⇐ KIND**: read-view (cheapest, mirror `list_users`) < new-flow (moderate, endpoints on a built seam) < new-entity+action (expensive, new table + ledger types).
- **TIMING ⇐ referent-trigger** (orthogonal to cost, correlated): NOW (the founder triages) / FIRST-HIRE (staff exists) / FIRST-REAL-DISPUTE (a claim exists).
- **REUSE-vs-ADD ledger** per backend: how much is already built (tracks the KIND).

**The four backends:**

| Backend | KIND | Shape (grounded) | Reuse → Add | Cost · Trigger |
|---|---|---|---|---|
| **Tasks** | read-view | `GET /admin/tasks`→`(rows,total)` `TaskRow`; `GET /admin/tasks/{id}`→`TaskDetail` (task + jumps + settlements) | REUSE `list_users` pattern + `Task`/`Jump`/`Settlement` → ADD endpoints+schemas | cheap · NOW |
| **user-detail** | read-view | `GET /admin/users/{id}`→`UserDetail` (UserRow fields + role + jumps + payments + metadata-only verifications) | REUSE the per-user aggregate `list_users` computes → ADD detail endpoint+schema (+`role` on UserRow) | cheap · NOW |
| **Disputes** | new-entity+action | `Dispute` entity (dispute_id/jump_id/opener/claim/regime/outcome/status) + migration; `GET /admin/worklist/disputes` lane; `POST …/resolve` (DEFLECT reuses `release_jump`/`close_out`; REVERSE adds `DISPUTE_*` + `dispute_id`-keyed `_SIGN`/system-User counter-event) | REUSE release/close + ledger `_SIGN`/system-User + worklist shape → ADD entity + `DISPUTE_*` types + `resolve_dispute` cap | expensive (nucleus = REVERSE-resolve) · FIRST-REAL-DISPUTE |
| **Staff & Roles** | new-flow | `POST /admin/invite {email,role}` (shell user + `TokenPurpose.INVITE`); `POST /auth/accept-invite {token,password}` (≈`reset_password`); `POST /admin/users/{id}/role` (writes built `User.role`); + the MIGRATE | REUSE token machinery + `emailer` + `User.role`/`capabilities_for` → ADD invite/accept/grant endpoints + the MIGRATE | moderate · FIRST-HIRE |

**The staged activation roadmap (ordered by TIMING):**
1. **NOW** — the two read-views (Tasks, user-detail). Each ≈ "write the `list_users` analog + a schema." De-placeholders the dashboard's Entities sections. Role-display rides here (add `role` to UserRow/UserDetail).
2. **FIRST HIRE** — Staff&Roles new-flow: invite (shell-user, max-reuse) + accept-invite + role-grant + the MIGRATE. One trigger flips the whole cluster; bolt-on (zero UI rework — caps re-source under role).
3. **FIRST REAL DISPUTE** — Disputes, dependency-ordered: entity+migration+lane → DEFLECT-resolve (cheap, reuses built) → REVERSE-resolve (the expensive nucleus: `DISPUTE_*` + counter-event) + `resolve_dispute` cap. The lane/DEFLECT can land opportunistically ahead of REVERSE.

*Bracketed-but-flagged tails:* each backend's activation has a thin **frontend-wiring** step (placeholder→live pane in `fe-admin/`); Disputes' **member-facing claim-intake** is deferred (operator-only at launch). Build-time grain (exact schema fields, `DISPUTE_*` enumeration) is intentionally not frozen.

**How SV6 differs from SV1:** SV1 saw "4 endpoints, deferred." SV6 sees **3 KINDS on 2 axes**: cost is set by KIND and timing by referent-existence (not by cost); each backend mirrors a *named built function* so "build" = "write the analog"; the heavy work shrinks from "a dispute system + a staff system" to a single expensive nucleus (REVERSE-resolve) plus a few near-copies; and role-display/dispute-lane quietly relocate to cheap read-views, leaving the genuinely-deferred work small and trigger-named. The inherited dispute/role designs are re-tested against live code and confirmed realizable, with one build-time type-enumeration caveat.

---

## Saturation Telemetry
- **Perspective saturation:** reached — the last perspectives (Phase/Calibration, Frame-exit) confirmed/relocated rather than producing new anchor *types*; risk + technical produced the substantive new anchors.
- **Ambiguity resolution ratio:** 7/7 collapsed HIGH (F-1…F-5 + 2 concept tests); 3 items left explicitly OPEN as deferred-decisions/build-grain (O-1 intake-at-scale, O-2 schema grain, O-3 read-view sub-order) — flagged, not dropped.
- **SV delta (SV1→SV6):** large — from "4 deferred endpoints" to a 2-axis KINDS map with the cost-chain refuted, the invite/Disputes/role shapes pinned, and the heavy work localized.
- **Anchor diversity:** constraints (6) + insights (5) + structural points (4) + principles (3) + meaning-nodes (4), from 9 perspectives. Multi-type, multi-perspective.
- **Failure modes checked:** Status-quo bias (none — re-tested priors against live code, didn't just inherit); Premature stabilization (guarded — 7 counter-interpretations stated + structurally defeated); Anchor dominance (the KINDS spine is balanced by the orthogonal TIMING axis — removing KIND doesn't collapse timing); Perspective blindness (the uncomfortable perspective — Risk — was checked, seeding 4 anchors); Clean resolution trap (AC-4 explicitly refuted the clean single-chain with internal counter-examples); Self-reference (n/a — domain is code, not a discipline).

**Verdict: PROCEED** — SV6 is a stable, low-ambiguity model; all frontier flags resolved with structural grounds; all inherited commitments re-tested against live code with one build-time caveat; open items are honestly-deferred decisions, not model instability. Ready for Decomposition.
