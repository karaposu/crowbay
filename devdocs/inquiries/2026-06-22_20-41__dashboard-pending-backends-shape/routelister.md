# Routelister — dashboard pending-backends shape (onward route-field)

## User Input

```text
territory: devdocs/inquiries/2026-06-22_20-41__dashboard-pending-backends-shape/ (this inquiry's
artifacts — _branch.md + the 6 discipline outputs). goal: "turn the settled per-backend
shape+activation MAP into onward directions — the buildable read-views to do now, the trigger-
keyed deferred clusters, the consolidated Dispute design, and the build-card deliverable."
Concluded model: a KINDS-spined, referent-triggered, reuse-grounded map delivered as trigger-keyed
BUILD-CARDS; spine = COST⇐KIND ⊥ TIMING⇐referent-trigger (NOW / FIRST-HIRE / FIRST-REAL-DISPUTE);
assembly claim = "the one hard thing is REVERSE-resolve (well-precedented); everything else is a
read-view or a near-copy." (Full route-field + RELATES-TO are in the skill invocation.)
```

**Mode:** root / project-space (breadth) · **Entry:** fresh (no prior `_route.md` for this inquiry). **Goal made explicit:** enumerate the onward directions the settled map offers — the now-build, the trigger-deferred clusters, the consolidation — typed and guided, choosing none.

---

## Map Header
- **Identities enumerated:** 9
- **High-Priority (loud now):** 2 (R1 read-views · R5 build-card finding)
- **Essential-count (`core` routes):** 4 — R1 (core now) · R5 (core now) · R3 (core · @first-hire) · R4 (core · @real-money)

## Route Index

| # | Direction | engagement-type | Priority | Essentiality | ✓ |
|---|---|---|---|---|---|
| R1 | the read-view backends (Tasks + user-detail + role-display) | DEVELOP | HIGH | core | |
| R2 | the Disputes claim-ledger first-increment | DEVELOP | MED | supporting | |
| R3 | the Staff&Roles invite/grant new-flow | DEVELOP | LOW | core · @first-hire | |
| R4 | the Disputes resolve actions (DEFLECT → REVERSE) | DEVELOP | LOW | core · @real-money | |
| R5 | the trigger-keyed build-card finding | CONSOLIDATE | HIGH | core | |
| R6 | the fe-admin/ frontend-wiring tails | DEVELOP | MED | supporting | |
| R7 | the COST⊥TIMING / referent-trigger lens | CONSOLIDATE | LOW | peripheral | |
| R8 | the admin read-view pattern (name; factory later) | CONSOLIDATE | LOW | peripheral | |
| R9 | the deferred open-decisions set (O-1/O-2/O-3) | CONSOLIDATE | LOW | peripheral | |

---

## Per-Route Records

### R1 — the read-view backends (Tasks + user-detail + role-display)
- **Goal:** the dashboard's Entities sections de-placeholdered now · **engagement-type:** DEVELOP (teleological, project-space)
- **Move:** build the read-view endpoints mirroring `list_users` for Task and User-detail, adding `role` to the user rows.
- **Lands:** three dashboard sections (Tasks, user-detail, role-display) live over real endpoints; the founder triages in-browser instead of by-hand.
- **Touches:** `GET /admin/tasks`→`(rows,total)` `TaskRow` · `GET /admin/tasks/{id}`→`TaskDetail` (task + jumps + settlements) · `GET /admin/users/{id}`→`UserDetail` (+ `role` on `UserRow`; metadata-only verifications) · `services.admin` (the `list_users` mirror) · `require_operator`.
- **WHY:** builds the only backends with a live referent (daily triage) at near-zero cost (mirror a tested function), so the end goal gains its headline now-deliverable — the dashboard stops being mostly placeholders.
- **Priority:** HIGH **Confidence:** HIGH **Essentiality:** core
- **Guidance Mode:** compact
  · "copy `list_users`'s `(rows,total)`+subquery-aggregate idiom per entity" (bc the pattern is confirmed-built; build = write the analog)
  · "handle `role=null` → '—' for non-staff" (bc members have no role; the column read must not blank/error)
  · "verifications block = names + queryable attributes only" (bc the KYC bytes stay withheld — the `ProofRow` precedent)
- **Depth-link:** none (decomposition P1a/P1b is the shape).

### R2 — the Disputes claim-ledger first-increment
- **Goal:** the Disputes tab de-placeholdered at the cheapest safe increment · **engagement-type:** DEVELOP (teleological, project-space)
- **Move:** build the `Dispute` entity + migration + a create(intake) + the worklist lane — a record-and-view tool with ZERO resolve money-mechanics.
- **Lands:** the operator records a dispute and sees the lane; no money path is touched; resolution is by-hand (held → release/refund) or recorded-and-absorbed (paid).
- **Touches:** the `Dispute` model (dispute_id/jump_id/opener/claim/regime/outcome/status) · the migration · `GET /admin/worklist/disputes` (the lane, a read-view over the new entity).
- **WHY:** gives the dispute UI a real backing at near-read-view cost without the expensive resolve mechanics, so the end goal gains a fourth de-placeholdered section while the genuinely-hard money event stays correctly deferred.
- **Priority:** MED **Confidence:** HIGH **Essentiality:** supporting
- **Guidance Mode:** compact
  · "money-safety is ASYMMETRIC — held → manual release/refund; paid → record-and-absorb until REVERSE" (bc `Settlement.jump_id UNIQUE` blocks re-settling a paid jump — safe at points-scale, the system-User absorbs)
  · "the lane is gated on the entity — not shippable in the read-view-NOW stage" (bc it reads a table that doesn't exist yet)
- **Depth-link:** none (the resolve half is R4).

### R3 — the Staff&Roles invite/grant new-flow
- **Goal:** multi-staff onboarding, activated at the first hire · **engagement-type:** DEVELOP (teleological, project-space)
- **Move:** build the invite (shell user + a new token-purpose) + accept-invite (≈`reset_password`) + role-grant (writes built `User.role`) + the MIGRATE.
- **Lands:** an admin can invite a teammate, who activates + gets a role; the per-action gates read capability (not the operator-id list).
- **Touches:** `POST /admin/invite {email,role}` · `POST /auth/accept-invite {token,password}` · `POST /admin/users/{id}/role` · `TokenPurpose.INVITE` · the role-authority MIGRATE (cut `OPERATOR_USER_IDS` gates → `require_capability`).
- **WHY:** there is no second person to invite until a hire exists (no referent now), but when one does the end goal gains real multi-staff operation — and the pre-built capability+role seam makes it a bolt-on (zero UI rework).
- **Priority:** LOW **Confidence:** HIGH **Essentiality:** core · @first-hire
- **Guidance Mode:** compact
  · "invite = its OWN endpoint reusing the token/email machinery — because `register()` assigns no role + sends a member verify-email an invite shouldn't (NOT a wallet side-effect; balances are ledger-derived)" (bc the critique corrected the justification)
  · "the role-authority MIGRATE is the named backend dependency" (bc per-action gating is its deferred Phase-2)
- **Depth-link:** the role-authority finding (the invite seam + the MIGRATE).

### R4 — the Disputes resolve actions (DEFLECT → REVERSE)
- **Goal:** in-app dispute resolution, activated at the first real dispute · **engagement-type:** DEVELOP (teleological, project-space)
- **Move:** build DEFLECT-resolve (reuse `release_jump`/`close_out`) then REVERSE-resolve (add `DISPUTE_*` PaymentTypes + the `dispute_id`-keyed `_SIGN`/system-User counter-event + the `resolve_dispute` capability).
- **Lands:** the operator resolves disputes in-app; held jumps re-rule via built code; paid jumps reverse via a balanced compensating pair on the existing ledger.
- **Touches:** the resolve endpoint (`POST …/resolve {outcome}`) · the `DISPUTE_*` `PaymentType` additions · the compensating counter-event · the `resolve_dispute` `Capability` + `ROLE_CAPABILITIES`(operator) + `ACTION_CAPABILITY` entries.
- **WHY:** REVERSE is the ONE genuinely-new money event — and even it rides the `COMMISSION_CREDIT` balanced-pair template + the already-schema'd system-User (the absorb-counterparty), so when real money + a real dispute arrive the end goal gains automated resolution that is the hard part but not from-scratch.
- **Priority:** LOW **Confidence:** MED **Essentiality:** core · @real-money
- **Guidance Mode:** compact
  · "DEFLECT-resolve lands cheap + opportunistically (reuses built release/close)" (bc held disputes need no new ledger)
  · "REVERSE is the deferred nucleus — enumerate `DISPUTE_*` at build-time" (bc the types aren't in the enum yet — IC-2 caveat)
  · "the regime is a runtime determination — read the jump's money-state at resolve-time" (bc held vs paid picks DEFLECT vs REVERSE)
- **Depth-link:** the dispute-meaning + structural-surface findings (the REVERSE mechanics).

### R5 — the trigger-keyed build-card finding
- **Goal:** the inquiry's determine-the-shape deliverable, consolidated · **engagement-type:** CONSOLIDATE (epistemic, project-space)
- **Move:** consolidate the map into 4 trigger-keyed build-cards {KIND · shape · reuse→add · trigger · verification}, folding in the 4 critique corrections.
- **Lands:** a single finding answering "their shape + what's needed to make them active" per backend, crisply, with the corrections applied.
- **Touches:** the CONCLUDE `finding.md` · the 4 corrections (asymmetric money-safety line on the Disputes card; invite-justification fix on the Staff card; assembly sharpening; crisp build-card presentation).
- **WHY:** the loop's whole output is the build-card set; consolidating it is what makes the end goal land as a usable artifact rather than 6 scattered discipline files.
- **Priority:** HIGH **Confidence:** HIGH **Essentiality:** core
- **Guidance Mode:** compact
  · "present as build-cards, not a re-narration of the 7 disciplines" (bc the critique's output-leanness caveat)
  · "fold the 4 critique corrections in" (bc they change two cards + the assembly claim)
- **Depth-link:** this is the CONCLUDE step (next in the loop).

### R6 — the fe-admin/ frontend-wiring tails
- **Goal:** each built endpoint visible as a live dashboard pane · **engagement-type:** DEVELOP (teleological, project-space)
- **Move:** per backend, flip the `fe-admin/` placeholder to a live pane once its endpoint lands.
- **Lands:** the dashboard section renders real data instead of the "backend pending" stub.
- **Touches:** the `fe-admin/` NAV pending-markers · each section's render over its `(rows,total)`/detail endpoint · the existing `api()` plumbing.
- **WHY:** a built endpoint isn't "active" in the dashboard until its pane is wired, so the end goal's user-visible activation gains its last mile — but the endpoint is the hard part; this tail is mechanical.
- **Priority:** MED **Confidence:** HIGH **Essentiality:** supporting
- **Guidance Mode:** compact
  · "rides each build route (R1/R2/R3/R4) as its tail" (bc the pane consumes that route's endpoint)
- **Depth-link:** the dashboard-ui-design finding + the `fe-admin/` shell.

### R7 — the COST⊥TIMING / referent-trigger lens
- **Goal:** a reusable prioritization model · **engagement-type:** CONSOLIDATE (epistemic, project-space)
- **Move:** name the two-axis model (COST⇐KIND ⊥ TIMING⇐referent-existence) as a reusable lens for "what's needed before X" questions.
- **Lands:** a named pattern — essentiality is referent-and-cost relative, build needed-things-first.
- **WHY:** the model organized this inquiry well and could organize future readiness questions, so the end goal gains a reusable tool — but it's single-instance, so the line of sight is indirect (a later nice-to-have).
- **Priority:** LOW **Confidence:** MED **Essentiality:** peripheral
- **Guidance Mode:** none
- **Depth-link:** none (single-instance; deferred-meta).

### R8 — the admin read-view pattern (name; factory later)
- **Goal:** a legible, non-over-abstracted read-view shape · **engagement-type:** CONSOLIDATE (epistemic, project-space)
- **Move:** name "the admin read-view pattern" (`(rows,total)`+subquery+`*Row`+`require_operator`) so the read-views are obviously-the-same; defer the list-factory.
- **Lands:** a named shape that makes the read-views cheaper to build/review; a graduation flag for a factory.
- **WHY:** naming buys legibility at zero abstraction cost, so the end goal gains cheaper read-view builds — but the factory itself is a future graduation (>~5 lists), so coreness is low now.
- **Priority:** LOW **Confidence:** HIGH **Essentiality:** peripheral
- **Guidance Mode:** compact
  · "DON'T build the factory at 3-4 instances — copy-pastes beat a premature framework (FP1)" (bc the factory over-abstracts until the list-count grows)
- **Depth-link:** none.

### R9 — the deferred open-decisions set (O-1/O-2/O-3)
- **Goal:** the un-settled decisions tracked, not lost · **engagement-type:** CONSOLIDATE (epistemic, project-space)
- **Move:** record the three deferred decisions as a tracked set — O-1 dispute claim-intake (operator-only vs party-initiated at real-money scale), O-2 exact schema field grain (build-time), O-3 read-views one-stage vs Tasks-then-user-detail.
- **Lands:** a small deferred-decision set surfaced for when its phase arrives, not silently dropped.
- **WHY:** these are genuinely-open but non-blocking now; tracking them means the end goal's later phases gain a ready decision list — but none gates the now-build, so coreness is low.
- **Priority:** LOW **Confidence:** HIGH **Essentiality:** peripheral
- **Guidance Mode:** compact
  · "O-1 revisits at real-money scale; O-2 is build-time; O-3 is trivial (both stage-1, parallel)" (bc each open flag's trigger differs)
- **Depth-link:** none.

---

## Excluded (candidate-concepts considered + rejected, with reasons)

- **Re-open the dispute MEANING / role-authority / UI design** — NOT a route: these are settled priors this inquiry *consolidates*, not directions to take (the negative spec; re-opening advances nothing toward the goal).
- **Build all 4 backends now** — NOT a route: a *disposition* tested-and-rejected in innovation (M6a) — P3/P4 have no referent; building REVERSE money-code with nothing to exercise it is rework-bait. (Rejected disposition, not a concept-direction.)
- **Trigger-instrumentation (a self-serve "request access" / "dispute this" UI)** — excluded as a now-route: rejected in innovation (M5) as over-engineered for a solo founder; a RESEARCH-FRONTIER if self-serve intake is ever wanted, not an onward direction now.
- **Don't build the read-views (Board+Inbox suffices)** — NOT a route: tested-and-rejected in innovation (M6b); the founder triages daily + the read-views are cheap with a live referent.

---

## Telemetry
- **Mode:** root / project-space (breadth) · **Entry:** fresh
- **Identities enumerated:** 9 · **Routes by kind:** teleological 4 (R1/R2/R3/R4 + R6 = 5 with the wiring tail) / epistemic 4 (R5/R7/R8/R9). (R6 teleological → teleological 5, epistemic 4.)
- **High-Priority:** 2 (R1, R5) · **Essential-count:** 4 core (R1, R5 now; R3 @first-hire, R4 @real-money) · supporting 2 (R2, R6) · peripheral 3 (R7, R8, R9).
- **Individuations made:** 9 · **Uncertain individuations:** 0 (the claim-ledger R2 vs the resolve-actions R4 split is goal-clear — different increments/triggers; lean-to-split honored). **Stale entries:** 0 (fresh).
- **Convergence:** reached (territory swept at identity resolution; no new identities on re-sweep; uncertain identities included).
- **Frontier flags:** none (the territory is one concluded inquiry; no sub-territory needs drilling).
- **Type-misassignment guard:** the deferred routes (R3/R4) typed **DEVELOP** (designed concepts to build), NOT "INVESTIGATE-FRONTIER" — their deferral is carried by `Priority LOW` + `Essentiality core · @phase` (a disposition + a goal-phase fact), per §2.2's rule that "defer" is not an engagement-type.
- **Failure modes checked:** Over-merge (none — leaned-to-split on R2/R4); Under-coverage (none — all 9 onward directions swept); Wrong-grain (none — identities, not manifestations); Goal-loss (none — every route climbs to the build/deferred/consolidate goal); Type-misassignment (guarded — see above); Selection-creep [L2] (none — attributive Priority/Essentiality only, no winner picked); Process-coupling [L2] (none — no loop/control-flow moves; `_route.md` holds only the concept-map).

**Self-assessment: PROCEED** — the onward field is enumerated at identity resolution, typed and guided, with the now-build (R1, R5), the trigger-deferred clusters (R2/R3/R4), and the meta/decision routes (R7/R8/R9) all surfaced and none chosen. Ready for CONCLUDE.
