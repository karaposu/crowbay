# Routelister — Admin Dashboard structural surface — onward route-field

## User Input

> territory: this inquiry's artifacts (_branch.md + the six discipline outputs). goal: turn the settled structural-surface model (the gate-capability) into onward BUILD directions — what to build NOW vs DEFER, the decisions to confirm, the cross-finding reconciliation. Concluded model (post-critique): the Operator's Seat surface = a CAPABILITY (one SERVICE-level role-gate + a declarative action→role REGISTRY + a stored User.role shipped as a SEAM over OPERATOR_USER_IDS via role_of() / M4; the /admin READ-FACE re-homed by gate-swap; the ACTIONS staying in domain routers). Unbuilt authorities = 4-tuples (release/dispute/moderator-admission). HARDENING (highest value): M2 _SIGN-totality invariant; M3-refined dispute = reuse the engine's PATTERNS + balanced DISPUTE pair (global conservation) + own dispute_id key, NOT settle_jump's per-task-HOLD draw; the system-User is the required DEBIT counterparty. NOW-spine = gate seam+registry + re-home reads + _SIGN assert. DEFERRED = dispute/admission/release builds. FORWARD = audit-face, per-task maker-checker. [Full open-leaves + relations in the invocation.] Save routelister.md + the persistent _route.md (fresh).

- **Mode:** root / project-space (breadth) · **Entry point:** fresh (no prior `_route.md`).
- **Goal (received):** turn the concluded structural model into onward BUILD directions — the NOW-spine first, the deferred 4-tuples, the decisions to confirm, the reconciliation.

---

## Map Header

- **Identities enumerated:** 10 · **High-priority:** 4 (R1, R2, R3, R7)
- **Field shape:** 8 teleological (advance toward the built surface) · 2 epistemic (confirm/reconcile). The NOW-spine cluster (R1+R2+R3) is unblocked + near-zero-migration; the action-build cluster (R4/R5/R6) is deferred; R7 (confirm leaves) gates the deferred builds; R8 reconciles the prior structural finding; R9/R10 are forward seams.

## Route Index

| # | Direction | grain | kind | engage | Prio |
|---|---|---|---|---|---|
| R1 | Build the GATE SEAM + action→role REGISTRY (M1+M4) | project | teleological | DEVELOP | HIGH |
| R2 | Ship the `_SIGN` TOTALITY invariant (M2) | project | teleological | DEVELOP | HIGH |
| R3 | Re-home the 6 BUILT READS to roles (P2/M5) | project | teleological | DEVELOP | HIGH |
| R4 | Build the DISPUTE 4-tuple (M3-refined) | project | teleological | DEVELOP | MED |
| R5 | Build the MODERATOR-ADMISSION 4-tuple | project | teleological | DEVELOP | MED |
| R6 | Build the RELEASE 4-tuple (G1 auto_release) | project | teleological | DEVELOP | MED |
| R7 | Confirm the OPEN policy-leaves with the user | project | epistemic | TEST | HIGH |
| R8 | Reconcile with the prior structural finding (02-11) | project | epistemic | CONSOLIDATE | MED |
| R9 | The AUDIT-FACE seam (GET /admin/audit) | project | teleological | DEVELOP | LOW |
| R10 | Per-task maker-checker enforcement (verified_by) | project | teleological | PURSUE-SEED | LOW |

---

## Per-route records

### R1 — Build the GATE SEAM + the action→role REGISTRY (M1 + M4)
- grain: project · kind: teleological · engage: **DEVELOP** · Priority: **HIGH** · Confidence: **HIGH**
- **Movement:** a service-level `require_role(user, action)` + a declarative `ACTIONS` registry (action→role: money→operator / work→moderator / platform→admin) + a `role_of(user)` indirection that, NOW, returns all-roles for `OPERATOR_USER_IDS` members (founder) — replacing the ≥3 duplicated flat checks. The `User.role` migration is the deferred swap of `role_of`'s body.
- **WHY:** the FOUNDATIONAL spine (decomposition P1) — every read/action attaches here; it's near-zero-migration and dissolves the existing duplicated-gate debt.
- **Guidance (full):** service-level is REQUIRED (the non-route callers — `sweep_expired_tasks`, `clarifier_drafts.py:224` fan-out — can't use a route `Depends`). · the registry is a dict keyed by an `AdminAction` enum, NOT a framework. · ship as SEAM-present / role-distinction-deferred (label it honestly: founder=all-roles until `User.role` exists). · adding any future action REQUIRES a registry row (this is the structural cure for "forgot to gate it").
  - Meaning-gaps: role-distinction-now — mid — the interim can't distinguish moderator≠operator≠admin until the store exists; fine at solo scale but don't oversell. · `role_of` shape — low — a small function; trivially swappable.

### R2 — Ship the `_SIGN` TOTALITY invariant (M2)
- grain: project · kind: teleological · engage: **DEVELOP** · Priority: **HIGH** · Confidence: **HIGH**
- **Movement:** a test (and/or a module-load assert) that iterates `PaymentType` and asserts every member is a key in `ledger._SIGN` — turning the silent intrinsic-sign landmine into a loud CI failure.
- **WHY:** the single highest value/cost ratio in the inquiry — the built R1 reads (`_money_positions`, `ledger.balance`) literally sum via `_SIGN`; a missing entry silently corrupts them. The settlement-engine finding NAMED this; this enforces it. Ship NOW even though disputes are deferred (it guards the EXISTING reads).
- **Guidance (compact):** a 3-line test today; optionally promote to an enum-carries-its-own-sign refactor later (so omission is structurally impossible). (bc it's the guard that makes R4 safe to add later.)

### R3 — Re-home the 6 BUILT READS to roles (P2 / M5)
- grain: project · kind: teleological · engage: **DEVELOP** · Priority: **HIGH** · Confidence: **HIGH**
- **Movement:** swap `admin.require_operator` → `require_role(READ_X)` on the 6 `/admin` endpoints (overview/users/worklists/recording/extraction-detail) + response-shape read-tiering (admin sees money/solvency; moderator the verdict/extraction queues; role-shaped body, not split endpoints — except the genuinely admin-only data, which gets its own admin route).
- **WHY:** the cheapest derived piece (a gate-swap, no query change) — turns the flat-gated built surface role-aware once R1 exists.
- **Guidance (compact):** keep extraction metadata-only (KYC PII-tier still open). · don't smuggle a schema change into the re-home (response-shaping only). (bc the value is a swap, not a rewrite.)

### R4 — Build the DISPUTE 4-tuple (M3-REFINED) — the highest-care build
- grain: project · kind: teleological · engage: **DEVELOP** · Priority: **MED** (deferred) · Confidence: **MED**
- **Movement:** the dispute surface = `Dispute` entity (loss-bearer ∈ {system,jumper,launcher} × beneficiary ∈ {jumper,launcher}) + `DISPUTE_DEBIT/DISPUTE_CREDIT` PaymentType + `Payment.dispute_id` + a reserved system-User + an operator-gated resolve action + a `/admin/worklist/disputes` view.
- **WHY:** "give back the money on dispute" has no surface today; it's the genuinely hard money-mutation (decomposition's 40%-of-risk piece). Deferred — no disputes at points-scale yet.
- **Guidance (full — the M3-refined correction, load-bearing):** REUSE the settlement engine's PATTERNS — an exactly-once UNIQUE key on `dispute_id` (mirroring `Settlement(jump_id)`); the row-lock; append-only compensating rows (never an edit — anti-god-mode). · GLOBAL conservation via the BALANCED `DISPUTE_DEBIT`+`DISPUTE_CREDIT` pair (nets zero). · do NOT route through `settle_jump`'s per-task-HOLD draw or its `already+share>hold` check — a `system→jumper` dispute has NO task hold (esp. on already-settled money). · the system-User is REQUIRED as the DEBIT counterparty (so "system absorbs" is a real ledger row the solvency reads see). · ship R2 (`_SIGN` assert) BEFORE adding the DISPUTE types.
  - Meaning-gaps: hold-vs-no-hold — **high** — the plain build gets this wrong (forces settle_jump, or drops the balanced pair → breaks conservation); the refined two-level reuse is the fix. · Dispute↔Settlement reference — mid — does resolving a dispute on an already-paid jump cite the original `settlement_id`? (build-time). · lifecycle — mid — who opens a dispute, in what window, against held vs paid money (interlocks with the dashboard inquiry's G2).

### R5 — Build the MODERATOR-ADMISSION 4-tuple
- grain: project · kind: teleological · engage: **DEVELOP** · Priority: **MED** (deferred) · Confidence: **MED**
- **Movement:** a `Task.admin_state` enum (`active|flagged|suspended`) (+ optional `flagged_reason`) — DISTINCT from the launcher's `accept_jumpers_manually`/`launcher_review` — + moderator-gated flag/approve actions + a `/admin/worklist/flagged` view; the launch/jump/clarifier guards consult `admin_state`.
- **WHY:** the moderator's flag/approve-task authority has no schema home today; deferred until a moderator hire / a task-policy need.
- **Guidance (compact):** column vs a `TaskFlag` table is an open leaf (lean column; table if flag-history needed). · don't overload the launcher fields (different agent/axis). (bc the admin axis ≠ the participation axis.)

### R6 — Build the RELEASE 4-tuple (G1 `auto_release`)
- grain: project · kind: teleological · engage: **DEVELOP** · Priority: **MED** · Confidence: **MED**
- **Movement:** `Task.auto_release` (auto-settle on verdict vs hold) + an operator-gated release action + a `/admin/worklist/releases` view of held-but-unreleased tasks.
- **WHY:** the dashboard meaning-inquiry's payment-release queue waits on this (G1); the verdict trigger consults `auto_release`. **Interlocks** with the dashboard-structural inquiry's release build — sequence them together.
- **Guidance (compact):** the engine is unchanged — only the verdict TRIGGER branches on `auto_release`. (bc release is a trigger-config, not an engine change.)

### R7 — Confirm the OPEN policy-leaves with the user
- grain: project · kind: epistemic · engage: **TEST** · Priority: **HIGH** · Confidence: **HIGH**
- **Movement:** get the user's call on the 7 preserved leaves — façade-as-thin-presentation (later); `admin_state` column-vs-`TaskFlag`-table; `/admin/overview` money-tiering exactness; audit now-minimal-vs-forward; system-User now-vs-with-disputes; per-task maker-checker timing (first-hire); the KYC-extract PII-tier (still-open from the roles finding).
- **WHY:** none BLOCK the NOW-spine (R1–R3), but they shape the deferred builds (R4/R5) + the audit seam (R9); confirm before those harden.
- **Guidance (compact):** each leaf has a clean default (the finding states leans); present them as a confirmation surface, not open questions. · the KYC PII-tier is the roles finding's, not invented here. (bc R4/R5/R9 consume them.)

### R8 — Reconcile with the prior structural finding (2026-06-21_02-11)
- grain: project · kind: epistemic · engage: **CONSOLIDATE** · Priority: **MED** · Confidence: **HIGH**
- **Movement:** stamp that this inquiry SUBSUMES + CORRECTS the prior structural finding's 4 money-mutation deltas — the dispute delta now carries the M3-refined treatment (reuse-patterns + balanced pair + own key, NOT a hold-draw); the `_SIGN` assert is added; `auto_release`/system-User unchanged. Update the prior finding's pointers.
- **WHY:** the critique flagged the reconciliation — the prior finding's "dispute = a settlement" framing is exactly the oversimplification corrected here; the prior finding should point forward to this one.
- **Guidance (compact):** an addendum on the prior finding (like the meaning-finding update), not a rewrite. (bc the schema deltas hold; only the dispute's reuse-semantics + the _SIGN enforcement sharpen.)

### R9 — The AUDIT-FACE seam (GET /admin/audit)
- grain: project · kind: teleological · engage: **DEVELOP** · Priority: **LOW** · Confidence: **MED**
- **Movement:** a minimal admin-tier read over the existing `audit.record` stream; the full accountability face (immutable export / per-operator scoping) stays forward.
- **WHY:** the data already exists (audit emits on operator actions); disputes (R4) lean on it as evidence — so a minimal read graduates cheaply. now-vs-forward is an R7 leaf.

### R10 — Per-task maker-checker enforcement (verified_by stamp)
- grain: project · kind: teleological · engage: **PURSUE-SEED** · Priority: **LOW** · Confidence: **LOW**
- **Movement:** a `verified_by` stamp on the jump/settlement now (cheap data) + a release-time block (same user can't verify AND release one task) activated at first-hire.
- **WHY:** the roles finding deferred ENFORCEMENT to first-hire (founder=all-roles now); the stamp is cheap to add early, the block activates later. DEFERRED.

---

## Excluded (candidates considered, not routed — with reasons)

- **"Do the full RBAC build (User.role migration + per-route decorators) NOW."** Excluded as a NOW route — M4 deliberately ships the seam over `OPERATOR_USER_IDS` and DEFERS the `User.role` store to first-hire (founder=all-roles); building the store now is premature. It's the deferred sub-part of R1, not its own route.
- **"Re-open the capability model / the dashboard or role MEANING."** Excluded — settled (the critique confirmed the capability model on code-fact; the meanings are prior findings). Engaging advances nothing.
- **"The /admin FAÇADE as the surface."** Excluded — DEAD (innovation + critique rejected it: breaks domain transaction-homes; can't express non-route callers). Survives only as an optional thin presentation layer — an R7 leaf, not a route.
- **"The settlement-engine / money-loop internals."** Excluded — out of territory: built + done. This inquiry only REUSES the engine's patterns (R4's M3-refined guidance); it doesn't modify the engine.
- **"The dashboard's own meaning-layer next steps (the two faces, the worklist build order)."** Excluded — that's the dashboard meaning/structural inquiry's route-field; this structural-SURFACE inquiry interlocks with it (R6 notes the interlock) but doesn't own those routes.

---

## Telemetry

- Mode: root / project-space (breadth) · entry: fresh.
- Identities enumerated: 10 · teleological: 8 · epistemic: 2 (R7 TEST, R8 CONSOLIDATE) · high-priority: 4 (R1/R2/R3/R7).
- Individuations: the NOW-spine kept as THREE routes (R1 gate / R2 _SIGN / R3 re-home) not merged — different engagement targets (the gate vs the invariant vs the read-swap); lean-to-split. The 3 deferred 4-tuples kept as THREE routes (R4/R5/R6) — different schema-homes + roles; over-merging would hide the dispute's M3-refined care. R8 (reconcile) split from R1 (build) — a cross-finding consolidation.
- Uncertain individuations: R6 (release) could be seen as the dashboard-inquiry's route (cross-inquiry); kept here as this surface's release 4-tuple, flagged as interlocking.
- Stale entries: none (fresh index).
- Convergence: swept at identity resolution; a second sweep yielded no new identities.
- Frontier flags: none (the BUILD layer is routed as R1–R6; the forward seams as R9/R10 — not dumped).
- Failure modes checked: Over-merge (avoided — NOW-spine + deferred-tuples split); Wrong-grain (identities, not manifestations); Goal-loss (every route biased to "turn the model into a BUILD direction"); Selection-creep (NO winner chosen — R1/R2/R3/R7 HIGH as salience, not "the decision"; NOW-vs-DEFER is reported as the model's own split, not a routelister pick); Process-coupling (routes are concept-directions; no control-flow).
- **Self-assessment: PROCEED** — the onward BUILD field is enumerated + typed: the NOW-spine (R1/R2/R3) cleanly separated from the deferred action-builds (R4/R5/R6), the confirm/reconcile epistemic routes (R7/R8) isolated, the forward seams (R9/R10) named + deferred — with the M3-refined dispute care + the _SIGN landmine carried as the load-bearing guidance.
