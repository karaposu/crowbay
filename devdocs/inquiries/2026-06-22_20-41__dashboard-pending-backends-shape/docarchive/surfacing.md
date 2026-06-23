# Surfacing — dashboard pending-backends shape

## User Input

```text
devdocs/inquiries/2026-06-22_20-41__dashboard-pending-backends-shape/_branch.md
TERRITORY NOTE: dual case (artifact = the built entities + the /admin read pattern + the
prior designs; possibility = the per-backend backend shapes). STRUCTURAL layer (the
backend/endpoint shapes + activation; NOT building). Surface, per the 4 pending backends
(Tasks · user-detail · Disputes · Staff&Roles), the facets needed to determine SHAPE +
ACTIVATION — each tagged with relevance + an early KIND/COST/TIMING sense. The prior designs
(dispute-meaning, structural-surface, role-authority) + the UI design are SETTLED inputs —
surface what each backend CONSOLIDATES/REUSES, do NOT re-open them. Center on the KINDS
distinction (read-view vs new-entity+action vs new-flow) — it's the organizing axis.
(Full territory note + the confirmed code facts + the item-regions R-KINDS … R-GAPS are in
the _branch.md + the skill invocation.)
```

---

## Mode + Entry Point

- **Territory-type-mode:** DUAL. Primarily **artifact** (the built entities + the `/admin` read pattern + the prior-design findings are concrete, present, citable) with **possibility** candidate-generation for the not-yet-existing shapes (the Dispute entity, the invite/grant endpoints — generated *from* the prior designs + the existing patterns, not from nothing).
- **Entry point:** `signal-first`. The purpose is specific and given (determine SHAPE + ACTIVATION per the 4 pending backends, organized by KIND).
- **Boundary-discovery sub-phase:** SKIPPED. Territory is `explicit-bounded` (the 4 named backends + the named priors + the built `/admin` surface).

## Reception echo

- **Purpose:** Draw into present attention, per the 4 pending dashboard backends, the facets needed to determine each one's **shape** (endpoint(s) + response schema + service + any new entity) and its **activation** (steps + deps + cost + when) — biased toward the **read-view / new-entity+action / new-flow KINDS** distinction as the organizing axis, and toward **what each backend reuses vs adds** (consolidate the priors, don't re-open them).
- **Territory:** the 4 pending backends {Tasks, user-detail, Disputes, Staff&Roles} × {shape facets, activation facets} ∪ the cross-cutting regions {KINDS taxonomy, activation/cost, reuse-vs-add, the plain-reading gaps} — grounded in: `src/services/admin.py` + `src/routers/admin.py` + `src/schemas/admin.py` (the built read pattern), `src/routers/auth.py` + `auth_service` (the token machinery), the `Task`/`Jump`/`Settlement`/`User`/`Payment`/`UserVerification`/`VerificationData` entities, and the three prior findings (dispute-meaning, structural-surface, role-authority).

---

## Traversal Trace

> Notation per surfaced item: **relevance** {core / sub / side / umbrella} · **confidence** {HIGH / MED / LOW} · **[KIND/COST/TIMING]** early sense-marker (a signal for downstream sensemaking, NOT an interpretive structural claim — the structuring is deferred per the surfacing NOT-list). Recency: artifact-anchored items have filesystem backing (all actively touched this session); possibility-mode candidates are `source: none`. Region-level recency is aggregated in the State Summary; it is descriptive only and never adjudicates a relevance tag.

### Region R-KINDS — the organizing taxonomy

| # | Item (facet) | Rel · Conf · Sense |
|---|---|---|
| 1 | **The three KINDS are the load-bearing axis** — READ-VIEW (Tasks, user-detail) / NEW-ENTITY+ACTION (Disputes) / NEW-FLOW (Staff&Roles). The KIND is not cosmetic: it *determines* shape (a read-view adds only endpoint+schema+service; a new-entity adds a table+migration+ledger types; a new-flow adds a token+two endpoints) AND cost AND timing. | **core** · HIGH · [taxonomy / —] |
| 2 | **KIND ⇒ COST ⇒ TIMING is a near-monotone chain** — read-view = no new state = cheap = now; new-flow = new token+endpoints on a *built* seam = moderate = first-hire; new-entity on the money path = new table+ledger types+a 3-outcome fault rule = expensive = deferred-to-real-money. Surfaced as a candidate ordering for sensemaking, not asserted as the structure. | **core** · HIGH · [taxonomy / spans all] |
| 3 | **The 4 split 2 / 1 / 1 across the KINDS** — two read-views, one new-entity, one new-flow. The cheap subset (the two read-views) is half the list and is the de-placeholder-now candidate. | **core** · HIGH · [read-view×2 / cheap / NOW] |
| 4 | **A within-backend KIND split exists for Disputes** (forward-reference to R-GAPS-b) — Disputes is not monolithically "new-entity": its DEFLECT half is a read-view-grade re-verdict (no new entity), only its REVERSE half is the new-entity+ledger work. So the KIND axis cuts *within* a backend, not only between backends. | **sub** · HIGH · [mixed / split-cost / —] |

### Region R-TASKS-SHAPE — the Tasks read-view

| # | Item (facet) | Rel · Conf · Sense |
|---|---|---|
| 5 | **`GET /admin/tasks` (paginated list)** — mirrors the confirmed `list_users(db, page, size) → (rows, total)` pattern exactly: a `list_tasks` service returning `(rows, total)`, a `TaskRow` response schema, `require_operator`-gated, registered in `routers/admin.py`. | **core** · HIGH · [read-view / cheap / NOW] |
| 6 | **`TaskRow` schema** (the list row) — drawn from the rich `Task` model: id, desc, status (`TaskStatus`), total_budget, you_earn, num_jumpers, slots-filled (a derived `func.count(Jump.id)` aggregate, mirroring `UserRow.tasks_done`), category, creation_date, owner (id/handle). | **core** · HIGH · [read-view / cheap / NOW] |
| 7 | **`GET /admin/tasks/{id}` (detail)** + **`TaskDetail` schema** — the task's full fields + its jumps (each: status, jumper id/handle, you_earn) + its settlements (the money rows). A per-task aggregate over the `Task.jumps` relationship + the `Settlement` rows. No new entity — a join-and-shape over existing data. | **core** · HIGH · [read-view / cheap / NOW] |
| 8 | **The service is a near-copy of `list_users`** — same `(rows, total)` return, same subquery-aggregate idiom (`func.count`), same pagination. The activation cost is "write the analog of an existing function." | **core** · HIGH · [read-view / cheap / NOW] |
| 9 | **`TaskStatus.DISPUTED` is visible here but vestigial** (forward-ref to R-GAPS-e) — the Tasks list will surface a `disputed` status that the real Dispute entity supersedes; surfaced so sensemaking notes the Tasks read-view should not be built to *depend* on `TaskStatus.DISPUTED` as the dispute source of truth. | **side** · MED · [read-view / cheap / NOW · with-a-caveat] |

### Region R-USERDETAIL-SHAPE — the user-detail read-view

| # | Item (facet) | Rel · Conf · Sense |
|---|---|---|
| 10 | **`GET /admin/users/{id}` (the missing detail)** — the LIST (`/admin/users` → `UserRow`) exists; only the per-user drill-down is absent. A `user_detail(db, user_id) → UserDetail` service, `require_operator`-gated. | **core** · HIGH · [read-view / cheap / NOW] |
| 11 | **`UserDetail` schema** — the `UserRow` fields (balance, earned, tasks_done, tasks_launched) + the depth a row can't carry: their jumps (as jumper), their launched tasks, their payments/ledger positions, their verifications (`UserVerification` granted names + `VerificationData` attributes — **metadata only**, the encrypted KYC bytes stay withheld per the settled data-minimization constraint). | **core** · HIGH · [read-view / cheap / NOW] |
| 12 | **It's the same per-user aggregate `list_users` already computes — for ONE user, deeper.** `list_users` builds `earned`/`tasks_done`/`tasks_launched` per row via subqueries; the detail runs the same aggregates for a single id and adds the child lists. Cost: "the per-row aggregate you already wrote, plus the child collections." | **core** · HIGH · [read-view / cheap / NOW] |
| 13 | **The dashboard already has an inline-peek placeholder** (from the prebuild decision: user-detail rendered from row data, no `/admin/users/{id}` page). So this backend *upgrades* an existing inline-peek to a real pane — it is de-placeholdering an already-softened gap, not filling a blank. | **sub** · MED · [read-view / cheap / NOW] |
| 14 | **The verifications block is the data-minimization boundary** — `UserDetail` is where a careless shape could leak KYC bytes. Surfaced so sensemaking/critique re-test that the schema serves verification *names + queryable attributes* only (mirroring the existing `ProofRow` "metadata only; encrypted bytes NOT served here" precedent in `schemas/admin.py`). | **sub** · HIGH · [read-view / cheap / NOW · privacy-gated] |

### Region R-DISPUTES-ENTITY — the new Dispute entity

| # | Item (facet) | Rel · Conf · Sense |
|---|---|---|
| 15 | **A new `Dispute` table/model** — consolidating the structural-surface design: `dispute_id` (PK), `jump_id` (FK — the dispute is jump-attached), `opener` (who raised it), `claim` (the asserted failure), `regime` (deflect / reverse — derived from the jump's money-state at open-time), `outcome` (reject / system-absorbs / claw-capped), `status`, `created_at`. | **core** · HIGH · [new-entity / expensive / DEFERRED] |
| 16 | **The `dispute_id` is also the idempotency/pairing key for the REVERSE ledger event** — from the structural-surface finding: the compensating counter-event is `dispute_id`-keyed (the balanced pair). So the entity's PK does double duty as the money-event correlation key. A real shape coupling to surface. | **core** · HIGH · [new-entity / money-path / DEFERRED] |
| 17 | **A migration adds the table** — mirrors the role-authority migration pattern (`f6a7b8c9d0e1`-style: one `down_revision`, the single head). Cost item under activation. | **sub** · HIGH · [new-entity / migration / DEFERRED] |
| 18 | **`PaymentType` needs `DISPUTE_*` additions** (forward-ref to R-DISPUTES-ACTION) — the REVERSE counter-event needs ledger types that don't exist yet (the territory note: "PaymentType has NO DISPUTE_* yet"). The entity shape is incomplete without the matching ledger vocabulary. | **core** · HIGH · [new-entity / ledger / DEFERRED] |
| 19 | **The entity supersedes `TaskStatus.DISPUTED`** — the vestigial enum value becomes a derived/legacy mirror of "this task has an open Dispute," not the source of truth. Surfaced as a consolidation note, not a migration mandate. | **side** · MED · [new-entity / cleanup / DEFERRED] |

### Region R-DISPUTES-ACTION — the resolve action (money-path)

| # | Item (facet) | Rel · Conf · Sense |
|---|---|---|
| 20 | **The resolve action ROUTES by money-state into two regimes** — consolidating the dispute-meaning finding: **DEFLECT** (funds still held → re-verdict, *reusing the built `release_jump`/`close_out` code paths*, NO Dispute object strictly required) vs **REVERSE** (funds already paid → a compensating `dispute_id`-keyed counter-event + the system-User + the `DISPUTE_*` ledger types). | **core** · HIGH · [new-action / money-path / DEFERRED] |
| 21 | **The three-outcome fault model** — reject the claim / system-absorbs the loss / claw-back from the jumper (capped). The resolve endpoint's body carries the chosen outcome; the outcome selects which ledger events fire. | **core** · HIGH · [new-action / money-path / DEFERRED] |
| 22 | **DEFLECT is the cheap half — it reuses built code** (forward-ref to R-GAPS-b, R-REUSE) — re-ruling a still-held jump is `release_jump`/`close_out` again, already-built, already-tested. Only REVERSE needs the new ledger machinery. So the *action* has a cheap regime and an expensive regime. | **core** · HIGH · [mixed / split-cost / DEFERRED] |
| 23 | **`POST /admin/disputes/{id}/resolve` (or `…/worklist/disputes/{id}/resolve`)** — the action endpoint shape, body = {outcome, optional notes}, gated on a `resolve_dispute` capability (not yet in the `Capability` enum — an add). Mirrors the existing verdict/release action-POST shape. | **core** · HIGH · [new-action / DEFERRED] |
| 24 | **The REVERSE event reuses the ledger's `_SIGN` + system-account machinery** — from the structural-surface finding: the balanced pair uses the existing double-entry `_SIGN` convention + the reserved system-User. So even the expensive half *reuses* the ledger spine; it adds types + a counter-event, not a new ledger. | **sub** · HIGH · [new-action / reuse-ledger / DEFERRED] |

### Region R-DISPUTES-WORKLIST — the dispute lane (read side)

| # | Item (facet) | Rel · Conf · Sense |
|---|---|---|
| 25 | **`GET /admin/worklist/disputes`** — the lane the dashboard's Disputes Inbox tab shows; mirrors the existing `verdict_worklist`/`release_worklist` `(rows, total)` shape over the new `Dispute` table. This is a **read-view over the new entity** — cheap *once the entity exists*. | **core** · HIGH · [read-view-over-new-entity / cheap-after-entity / DEFERRED] |
| 26 | **The READ side de-placeholders the dashboard independently of the ACTION** (forward-ref to R-GAPS-d) — showing the dispute lane needs only the entity + the worklist read; the resolve action is separately gated. So "de-placeholder the Disputes tab" and "ship the resolve action" are separable activation steps. | **core** · HIGH · [read / separable / DEFERRED] |
| 27 | **Claim-intake: who opens a dispute** — operator-only at launch (the operator files the claim on a party's behalf) vs party-initiated (a member endpoint). An OPEN shape decision; the launch-now lean is operator-only (no member-facing surface needed first). | **sub** · MED · [intake / scope-choice / DEFERRED] |

### Region R-INVITE-FLOW — the staff invite (new-flow)

| # | Item (facet) | Rel · Conf · Sense |
|---|---|---|
| 28 | **The invite token REUSES the built token machinery** — CONFIRMED in `auth_service`: `create_email_verify_token` / `create_pw_reset_token` / `get_user_from_token(db, token, TokenPurpose.X)` with a `TokenPurpose` enum. An invite = a new `TokenPurpose.INVITE` + a `create_invite_token` + the same `get_user_from_token(..., INVITE)` verify path. NOT a from-scratch token system. | **core** · HIGH · [new-flow / moderate / FIRST-HIRE] |
| 29 | **`POST /auth/accept-invite` mirrors the built `reset_password`** — `reset_password(token, new_password)` already takes a token + sets a password (`get_user_from_token(..., PW_RESET)` → set password). Accept-invite = the same shape + assign the role. A near-copy of an existing endpoint. | **core** · HIGH · [new-flow / moderate / FIRST-HIRE] |
| 30 | **FRONTIER: the token-subject mismatch** — the existing tokens encode an *existing* `user.id` (`create_X_token(user.id)`). An invite is for someone with no account yet. Two candidate shapes surface: (a) the admin pre-creates a shell `User` row (email only, no password, role pre-set) and the invite token encodes *that* user_id (accept-invite just sets the password) — maximal reuse; (b) a token that encodes an email+role payload with no user row until accept. Shape (a) reuses the most. FLAGGED for sensemaking. | **core** · HIGH · [new-flow / shape-OPEN / FIRST-HIRE] |
| 31 | **`POST /admin/invite` (admin creates the invite)** — admin-gated endpoint: takes {email, role}, creates the invite (pre-creates the shell user under shape-a), sends the email via the existing `emailer` (which already sends verify/reset emails — another reuse). | **sub** · HIGH · [new-flow / moderate / FIRST-HIRE] |

### Region R-ROLEGRANT — role grant/revoke + the MIGRATE (new-flow tail)

| # | Item (facet) | Rel · Conf · Sense |
|---|---|---|
| 32 | **`POST /admin/users/{id}/role` (grant/revoke)** — admin sets `User.role` (the EXPAND'd nullable enum admin/operator/moderator, already built). A thin write endpoint over a built column; `capabilities_for` already re-sources from role, so the grant takes effect with zero capability-layer change. | **core** · HIGH · [new-flow / thin / FIRST-HIRE] |
| 33 | **The MIGRATE — cut the `OPERATOR_USER_IDS` inline gates to `require_capability`** — the role-authority finding's deferred Phase-2: replace the break-glass operator-id checks at the action sites with capability checks. Surfaced as the *coupling* that makes multi-staff real (so a moderator gets exactly their caps, not all-or-nothing). | **core** · HIGH · [MIGRATE / moderate / FIRST-HIRE] |
| 34 | **role-on-`/auth/me`** — `MeRead` currently returns capabilities but NO role field (deliberately — the UI gates on caps). For *others'* management (the Staff section listing who-is-what), the dashboard needs role visible somewhere — either on a `/admin/users` row or added to `/me` for self. Surfaced as the "is role-on-/me actually needed now?" question (the founder's own sidebar derives from caps; role-for-others is a read on the user list, not on /me). | **sub** · MED · [new-flow / optional-now / FIRST-HIRE] |
| 35 | **The whole R-ROLEGRANT + R-INVITE cluster activates at ONE trigger: the first staff hire** — before the first hire there is no referent (the founder is the sole admin via the `OPERATOR_USER_IDS`→admin backfill). The deferral is one event, not N scattered laters. | **core** · HIGH · [new-flow / one-trigger / FIRST-HIRE] |

### Region R-ACTIVATION-COST — the per-backend cost/deps/when

| # | Item (facet) | Rel · Conf · Sense |
|---|---|---|
| 36 | **Tasks + user-detail: cheap, no deps, NOW** — each = {one list/detail service mirroring `list_users`, one-two schemas, endpoint registration, `require_operator` gate}. Zero new state, zero new migration, zero new capability. The de-placeholder-now subset. | **core** · HIGH · [read-view / cheap / NOW] |
| 37 | **Disputes: expensive, deps = {new table + migration + `PaymentType.DISPUTE_*` + a `resolve_dispute` capability + the system-User already exists}, WHEN = real-money / first-actual-dispute** — but with a cheap DEFLECT half and a cheap read-lane half that can land earlier. The activation is *staged*, not monolithic. | **core** · HIGH · [new-entity / staged / DEFERRED] |
| 38 | **Staff&Roles: moderate, deps = {the token machinery (built) + the EXPAND'd `User.role` (built) + the MIGRATE (deferred)}, WHEN = first hire** — the *backend it couples to* (role-authority) is built at the column+registry level; only the invite/grant/MIGRATE endpoints are missing. So "moderate" = a few endpoints on a ready seam, not a new subsystem. | **core** · HIGH · [new-flow / moderate / FIRST-HIRE] |
| 39 | **A candidate activation ORDER surfaces** (for sensemaking to structure, not asserted here): read-views now → (at first hire) invite+grant+MIGRATE → (at real money) Disputes-entity+REVERSE, with the Disputes read-lane + DEFLECT landable opportunistically. | **sub** · MED · [roadmap / — / spans] |

### Region R-REUSE — what each backend REUSES vs ADDS

| # | Item (facet) | Rel · Conf · Sense |
|---|---|---|
| 40 | **Read-views: REUSE the `list_users` pattern + the existing entities; ADD only endpoints+schemas.** The purest reuse — no new anything but the response shape. | **core** · HIGH · [reuse-pattern / cheap / NOW] |
| 41 | **Disputes: REUSE `release_jump`/`close_out` (DEFLECT) + the ledger `_SIGN`/system-account (REVERSE) + the worklist `(rows,total)` shape (the lane); ADD the `Dispute` entity + `DISPUTE_*` types + the `resolve_dispute` cap.** High reuse on the mechanics, the ADD is the entity+vocabulary. | **core** · HIGH · [reuse-heavy / entity-add / DEFERRED] |
| 42 | **Staff&Roles: REUSE the auth token machinery + `emailer` + the EXPAND'd `User.role` + `capabilities_for` re-sourcing; ADD the invite/accept/grant endpoints + the MIGRATE.** The seam was built precisely so this is a bolt-on (zero UI rework — the dashboard gates on caps which re-source under role). | **core** · HIGH · [bolt-on / endpoints-add / FIRST-HIRE] |
| 43 | **The reuse-ratio tracks the KIND** — read-views are ~all-reuse, the new-flow is mostly-reuse+thin-add, the new-entity is reuse-mechanics+real-add. So "how much is already built" is itself a function of the KIND axis. A consolidation observation. | **sub** · MED · [reuse / — / spans] |

### Region R-GAPS — what a plain reading misses

| # | Item (facet) | Rel · Conf · Sense |
|---|---|---|
| 44 | **(a) The read-views are SHIPPABLE NOW** — they mirror an existing, tested pattern with no new state; this is the cheap subset to de-placeholder first. A plain "4 pending backends" reading treats all 4 as equally-blocked; two are not blocked at all. | **core** · HIGH · [gap / cheap-now-subset] |
| 45 | **(b) Disputes' DEFLECT regime needs NO Dispute object** — re-ruling a still-held jump reuses built code; only the paid-out REVERSE regime needs the entity+ledger. So "Disputes is expensive" is half-true: it has a cheap half. The plain reading over-rates the whole backend's cost. | **core** · HIGH · [gap / split-cost] |
| 46 | **(c) Invite REUSES the auth token machinery** — CONFIRMED (`TokenPurpose`/`get_user_from_token`/`reset_password` precedent). The plain reading imagines a from-scratch invite-token subsystem; it's a new enum value + two near-copies of existing endpoints. | **core** · HIGH · [gap / reuse-not-rebuild] |
| 47 | **(d) The dashboard only needs the READ side to de-placeholder disputes/staff** — showing the dispute lane = the entity + a worklist read; showing the staff section = a role-bearing user list. The resolve/grant ACTIONS are separately gated. So de-placeholdering the *UI* and shipping the *actions* are separable. | **core** · HIGH · [gap / read-vs-action separable] |
| 48 | **(e) `TaskStatus.DISPUTED` is vestigial** — the Dispute entity supersedes it; the read-views must not treat it as the dispute source of truth. A plain reading might wire the Tasks/dispute UI to the enum. | **sub** · MED · [gap / vestigial-enum] |
| 49 | **(f, emergent) A `resolve_dispute` capability is an unstated ADD** — the `Capability` enum (6 values) has no dispute capability; Disputes' action gating needs one. Surfaced because the capability-layer is "built" yet still needs this one extension for Disputes. | **sub** · HIGH · [gap / capability-add] |
| 50 | **(g, emergent) The invite token-subject mismatch is a real shape fork** (= item 30) — surfaced again here as a gap because the "reuse the tokens" cheap-story has one genuine wrinkle (tokens encode an existing user_id; invitees have no account). Not a blocker, but a decision the plain "just reuse tokens" reading skips. | **sub** · HIGH · [gap / shape-fork] |

---

## State Summary

### Territory + Purpose echo
- **Territory:** the 4 pending dashboard backends × {shape, activation} ∪ {KINDS, cost, reuse, gaps}, grounded in the built `/admin` read surface + the auth token machinery + the entities + the three prior findings.
- **Purpose:** determine per-backend SHAPE + ACTIVATION, organized by the read-view / new-entity+action / new-flow KINDS, consolidating (not re-opening) the priors.

### Coverage map (per region)

| Region | Coverage | Aggregate relevance |
|---|---|---|
| R-KINDS | confirmed | core (the organizing axis) |
| R-TASKS-SHAPE | confirmed (grounded in `list_users`/`Task`) | core |
| R-USERDETAIL-SHAPE | confirmed (grounded in `list_users`/`UserRow`) | core |
| R-DISPUTES-ENTITY | confirmed (consolidates structural-surface) | core |
| R-DISPUTES-ACTION | confirmed (consolidates dispute-meaning) | core |
| R-DISPUTES-WORKLIST | confirmed | core |
| R-INVITE-FLOW | confirmed (grounded in `auth_service` tokens) | core · 1 frontier |
| R-ROLEGRANT | confirmed (grounded in EXPAND'd `User.role`) | core |
| R-ACTIVATION-COST | confirmed | core |
| R-REUSE | confirmed | core |
| R-GAPS | confirmed (5 noted + 2 emergent) | core |

### Confirmed-absent regions
None. Every item-region in the territory note yielded relevant items. No sub-region traversed-and-empty. (Two *emergent* items surfaced beyond the note's regions — the `resolve_dispute` capability ADD [49] and the re-flagged token-subject fork [50] — consistent with the asymmetric-failure lean-to-inclusion.)

### Concept-names list

| Name | Type | Provenance | Gloss |
|---|---|---|---|
| read-view / new-entity+action / new-flow | coined-term (taxonomy) | 1,2 | the three KINDS that determine shape+cost+timing |
| `list_users` pattern | structural-reference | 5,8,12,40 | `(rows,total)` + subquery-aggregates — what the read-views mirror |
| `TaskRow` / `TaskDetail` | coined-term | 6,7 | the Tasks read-view schemas |
| `UserDetail` | coined-term | 10,11 | the user-detail schema (metadata-only verifications) |
| `Dispute` entity | structural-reference (prior design) | 15,16 | dispute_id/jump_id/opener/claim/regime/outcome/status |
| DEFLECT / REVERSE regimes | vocabulary (prior design) | 20,22,45 | money-state-routed resolve; DEFLECT reuses built code, REVERSE adds ledger |
| three-outcome fault | vocabulary (prior design) | 21 | reject / system-absorbs / claw-capped |
| `PaymentType.DISPUTE_*` | structural-reference | 18,37,41 | the missing ledger vocabulary REVERSE needs |
| `TokenPurpose.INVITE` | coined-term | 28,30 | the new enum value reusing the built token path |
| accept-invite ≈ reset_password | structural-reference | 29 | the endpoint near-copy |
| token-subject mismatch | coined-term (frontier) | 30,50 | tokens encode existing user_id; invitees have none |
| the MIGRATE | structural-reference (prior design) | 33 | cut OPERATOR_USER_IDS gates → require_capability |
| `resolve_dispute` capability | coined-term (emergent) | 49 | the unstated Capability-enum ADD for Disputes |
| first-hire trigger | vocabulary | 35,38 | the one event activating the whole Staff&Roles cluster |
| `TaskStatus.DISPUTED` vestigial | structural-reference | 9,19,48 | superseded by the Dispute entity |

### Recency distribution (descriptive only — never adjudicates relevance)
- **Artifact-anchored items** (filesystem-backed; all actively touched this session): R-TASKS/USERDETAIL grounded in `src/services/admin.py` + `src/schemas/admin.py`; R-INVITE grounded in `src/routers/auth.py`; R-ROLEGRANT grounded in `src/db/models/user.py` (the EXPAND). Newest ≈ this session; no item older than the project.
- **Possibility-mode candidates** (`source: none`): all the not-yet-existing shapes — the `Dispute` entity (15-19), the resolve action (20-24), the invite/accept/grant endpoints (28-34), the `DISPUTE_*` types (18). These are candidate-generated from the priors + existing patterns; no mtime by construction.
- `items_with_mtime`: the items citing concrete files (~regions R-TASKS/USERDETAIL/INVITE/ROLEGRANT/REUSE). `items_without_mtime`: the candidate-shape items (R-DISPUTES-ENTITY/ACTION, R-INVITE endpoints). Counts reported as signal only.

### Frontier flags

- **F-1 (R-INVITE, items 30/50): the invite token-subject shape fork** — does the admin pre-create a shell `User` row (token encodes that user_id, maximal reuse of the built token+reset_password path) OR does the token carry an email+role payload with no user until accept? Sensemaking should resolve toward the maximal-reuse shape unless a reason surfaces. → suggested refined-sub-purpose: *"the invite-token subject scheme: shell-user-vs-payload, leaning maximal reuse of the built token machinery."*
- **F-2 (R-DISPUTES, items 22/45/26): the within-Disputes cheap/expensive + read/action split** — Disputes is not one cost. Sensemaking should structure it as {DEFLECT-cheap-reuses-built · REVERSE-expensive-adds-entity+ledger} × {read-lane-de-placeholders-UI · resolve-action-separately-gated}, not as a monolithic "expensive deferred backend." → suggested refined-sub-purpose: *"the Disputes staging: which sub-parts land when (read-lane, DEFLECT, REVERSE)."*
- **F-3 (R-ROLEGRANT, item 34): is role-on-/me actually needed now** — the founder's own sidebar derives from caps; role-for-others is a read on the user list. Sensemaking should test whether role-on-/me is in the first-hire cluster or genuinely optional. → suggested refined-sub-purpose: *"role visibility: /me-self vs /admin/users-row-for-others."*
- **F-4 (R-KINDS/R-ACTIVATION, items 2/39): the KIND⇒COST⇒TIMING monotonicity + the activation order** — surfaced as a candidate; sensemaking owns whether it's the actual structure and whether the staging (read-views now / invite at hire / disputes at money) is the right spine for the finding.
- **F-5 (R-GAPS, item 49): the `resolve_dispute` capability ADD** — the "built capability layer" still needs one extension for Disputes; sensemaking should fold this into the Disputes activation cost so it isn't missed.

### Workspace-populated status
`{populated: true, populated-at: 2026-06-22_20-48, extent: all 11 item-regions traversed; 50 facets surfaced across the 4 backends + the 4 cross-cutting regions; two reuse claims (read-view pattern, invite-token machinery) grounded in confirmed code; 5 frontier flags raised}`

---

## Telemetry

- **Mode:** dual (artifact-primary + possibility candidate-gen) · **Entry point:** signal-first
- **Cycles run:** 11 (one per item-region) · **Items enumerated:** 50 facets
- **Tags:** core = 33 · sub = 13 · side = 4 · umbrella = 0
- **Confidence:** HIGH = 41 · MED = 9 · LOW = 0
- **Boundary-discovery sub-phase fired:** no (explicit-bounded)
- **Convergence:** met — all 11 regions traversed at the shape+activation resolution; no item filtered at uncertain-relevance; 2 emergent items included (lean-to-inclusion); 5 frontier flags emitted for the genuinely-open shapes (not silently dropped).
- **Workspace-overload trigger:** not fired.
- **Failure modes checked:** Missed-relevance (mitigated — 2 emergent items added: the `resolve_dispute` cap + the token-subject fork); Surfaced-irrelevance (low — all items bear on shape/activation); Over-coverage (acceptable — 50 facets across 4 backends + 4 cross-cutting is right-grained, not noise); Territory-mis-binding (none — stayed within the 4 backends + priors, did NOT re-open the dispute-meaning / role-authority / UI design per the SETTLED constraint); Interpretive-overstep [LAYER 2] (guarded — KIND/COST/TIMING emitted as per-item *sense-markers* + candidate orderings flagged for sensemaking, NOT asserted as cross-item structure; the structuring is explicitly deferred); Purpose-loss [LAYER 2] (none — every item tagged against the shape+activation purpose).
- **items_with_mtime / items_without_mtime:** roughly the artifact-anchored read-view/invite/role items vs the possibility-mode dispute/endpoint candidates (signal only).

## Self-assessment verdict

**FLAG** — output complete and convergence met; flagged because **5 frontier flags (F-1…F-5)** mark genuinely-open shape decisions that Sensemaking must resolve (the invite token-subject fork, the within-Disputes staging split, role-on-/me necessity, the KIND⇒COST⇒TIMING monotonicity + activation order, the `resolve_dispute` capability ADD). These are depth signals, not defects — the per-backend shapes are well-grounded in confirmed code + the priors; the frontier tells Sensemaking exactly where the structuring work is. Downstream should consume the workspace + resolve F-1…F-5.
