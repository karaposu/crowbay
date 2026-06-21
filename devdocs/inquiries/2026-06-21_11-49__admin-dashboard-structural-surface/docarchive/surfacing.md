# Surfacing — Admin Dashboard structural surface (what the seat exposes)

## User Input

territory: this inquiry's `_branch.md` + the Crowdjump codebase (the admin-seat surface). STRUCTURAL layer — what the Operator's Seat EXPOSES (schema / endpoints / views / the role-gate attach-point); the dashboard MEANING + role MEANING are SETTLED (not re-opened); the RBAC BUILD is the next layer (excluded). Dual case (artifact: the built/scattered code; possibility: the structural-surface design space + the meaning gaps). Center on: WHAT-IS-the-surface (place vs capability) · the role-gate-attach-point · built-reads-vs-roles re-homing · the unbuilt-action-surfaces (release/dispute/admission) · the 6 meaning-gaps.

**Mode:** artifact + possibility (dual) · **Entry point:** signal-first. **Workspace:** populated (read the real files: routers/admin.py, services/admin.py, schemas/admin.py, db/models/{user,task,payment,proof,verification}.py, services/{ledger,audit}.py, schemas/common.py, the gate sites in tasks.py/clarifier_drafts.py/verification.py/clarifier.py — confirmed against _branch.md's grounded map).

---

## Traversal Trace

| # | Region | Item identifier(s) — NOT content | Relevance | Conf | Note |
|---|---|---|---|---|---|
| 1 | R-BUILT (read surface) | `routers/admin.py` — 6 endpoints (overview/users/worklist·verdicts/recording/extractions/extraction-detail), all `admin.require_operator` | core | HIGH | the seat's CURRENT exposed surface = a router |
| 2 | R-BUILT | `services/admin.py` — system_overview, _money_positions, _solvency, list_users, verdict_worklist, recording_for, extraction_worklist, extraction_proofs | core | HIGH | derived projections; no new stored state |
| 3 | R-BUILT | `schemas/admin.py` — CoinPosition+Solvency, Busyness, SystemOverview, UserRow, VerdictQueueRow(+proof), ExtractionQueueRow, ProofRow | core | HIGH | the VIEW shapes already shipped |
| 4 | R-VIEW | `schemas/common.py:Page[T]` (items/total/page/size) | sub | HIGH | the pagination view-shape all worklists use |
| 5 | R-SCATTER (actions) | `routers/tasks.py:rule_jump_verdict` @ POST /tasks/{id}/jumps/{jid}/verdict; inline gate `:326` | core | HIGH | the VERDICT action lives in /tasks, NOT /admin |
| 6 | R-SCATTER | `routers/tasks.py` — cancel, sweep-expired (operator-gated) | sub | HIGH | refund-trigger actions, also in /tasks |
| 7 | R-SCATTER | `routers/wallet.py` — faucet (add-money), balance | core | HIGH | the ADD-MONEY (admin) action lives in /wallet |
| 8 | R-SCATTER | `routers/verification.py` — operator_verify/operator_reject @ /verification/{user_id}/verify\|reject | core | HIGH | the EXTRACT action lives in /verification |
| 9 | R-SCATTER | `routers/clarifier.py:144` draft-resolution @ /tasks/drafts; `services/clarifier_drafts.py` inline gate `:201`, fan-out `:224` | sub | MED | a 5th operator touchpoint (clarifier/ToS) — easily missed |
| 10 | R-GATE | `config.OPERATOR_USER_IDS` (flat id list) — the ONLY admin concept today | core | HIGH | the spine every exposed action passes through |
| 11 | R-GATE | the DUPLICATED gate: `admin.require_operator` (×6) + inline `not in OPERATOR_USER_IDS` (tasks:326, clarifier_drafts:201) + verification.py | core | HIGH | ≥3 forms of the SAME check — structural debt |
| 12 | R-GATE | the maker-checker SEAM the prior structural finding NAMED but did not build: `require_operator(op, action)` | core | HIGH | the role-gate ATTACH-POINT — the surface's heart |
| 13 | R-DELTA (designed, unbuilt) | `Task.auto_release` (G1 release config) — confirmed ABSENT | core | HIGH | gates a /admin/worklist/releases queue + a release action |
| 14 | R-DELTA | `Dispute` entity (G2) — confirmed ABSENT (no db/models/dispute.py) | core | HIGH | needs a schema home + a resolve-action surface |
| 15 | R-DELTA | `DISPUTE_DEBIT/DISPUTE_CREDIT` PaymentType + `Payment.dispute_id` (G2 transfer) — ABSENT; PaymentType = DEPOSIT/WITHDRAWAL/ESCROW_HOLD/PAYOUT/COMMISSION/REFUND | core | HIGH | the balanced transfer the dispute action emits |
| 16 | R-DELTA | reserved **system User** (G3) — ABSENT | sub | HIGH | a real account row vs a derived aggregate (affects the solvency reads) |
| 17 | R-NOHOME (missing homes) | `db/models/user.py` — NO `role` column ("role is per-action") | core | HIGH | the roles diamond has NO schema home → axis B confirmed |
| 18 | R-NOHOME | `Task` has accept_jumpers_manually + launcher_review + commission_rate but NO admin flag/approve-status field | core | HIGH | moderator's flag/approve-task admission has no home |
| 19 | R-NOHOME | `services/audit.py:record` — the audit stream exists; NO exposed face (no GET /admin/audit) | sub | HIGH | the FORWARD audit-face seam — exists, unexposed |
| 20 | R-GAPS | meaning-gap (a): PLACE-vs-CAPABILITY — is the surface the /admin router, or a cross-cutting capability (gate + views/actions wherever they live)? | core | HIGH | THE central structural meaning-gap |
| 21 | R-GAPS | meaning-gap (b): GATE-GRANULARITY — per-route role vs per-action classification; AND does maker-checker need PER-TASK runtime separation (same user can't verify+release one task), not just per-role? | core | HIGH | two coupled sub-gaps inside the gate |
| 22 | R-GAPS | meaning-gap (c): moderator task-admission SCHEMA HOME — a Task status-enum extension? a separate flag table? a reused launcher_review? | core | MED | where the unbuilt moderator authority lives |
| 23 | R-GAPS | meaning-gap (d): READ-TIERING shape — response-shaping by role (one endpoint, role-filtered body) vs endpoint-splitting by role (admin-only routes) | core | MED | still-open from the roles finding |
| 24 | R-GAPS | meaning-gap (e): AUDIT stream → a structural face NOW (GET /admin/audit) or stays FORWARD? | sub | MED | grounded (audit.record emits already) |
| 25 | R-GAPS | meaning-gap (f): system User (G3) as a real row — does it change the money-positions/solvency reads (real account vs derived aggregate)? | sub | MED | couples the unbuilt G3 to the BUILT solvency reads |
| 26 | R-DESIGN | the role→authority map (money→operator / work→moderator / platform→admin) as the action→role classification feeding the gate | core | HIGH | the generative rule from the roles finding, applied structurally |
| 27 | R-DESIGN | the NOW(built)/FORWARD(designed) split as the surface's organizing axis (re-home built reads now; design unbuilt-action surfaces as seams) | sub | HIGH | inherits the meaning finding's split |
| 28 | R-DESIGN | worklist-row family consistency: VerdictQueueRow / ExtractionQueueRow / (future) ReleaseQueueRow / DisputeQueueRow — one shape? | side | MED | surface-consistency concern |
| 29 | R-SCATTER | `app.py` include_router registrations (the actual exposed API surface assembly) | side | MED | where "the surface" is physically composed |
| 30 | R-DELTA | `services/ledger.py:_SIGN` dict — the intrinsic-sign hardening the prior structural finding flagged (DISPUTE types must be added here) | sub | HIGH | the highest-risk coupling if dispute types are added |

---

## State Summary

- **Territory echo:** the Crowdjump admin-seat surface (built /admin + scattered operator actions + the gate + the designed-unbuilt deltas + the missing schema homes) and the structural-surface design space.
- **Purpose echo:** surface what the seat structurally EXPOSES + the meaning gaps in what-to-expose, role-aware + code-grounded, for the structural-design pipeline.

**Coverage map (per region):**
| Region | Coverage | Aggregate relevance |
|---|---|---|
| R-BUILT (the shipped /admin read surface) | confirmed | core |
| R-SCATTER (operator actions outside /admin) | confirmed | core |
| R-GATE (OPERATOR_USER_IDS + duplicated checks + the seam) | confirmed | core |
| R-DELTA (designed-not-built: auto_release/Dispute/DISPUTE/system User) | confirmed | core |
| R-NOHOME (User.role / Task admin-status / audit-face) | confirmed | core |
| R-GAPS (the 6 meaning-gaps) | confirmed | core |
| R-DESIGN (role→authority map, NOW/FORWARD, row-consistency) | confirmed | core/sub |
| R-VIEW (Page[T], row shapes) | scanned | sub |

**Confirmed-absent:** no `role` column on User; no `Dispute` model; no `DISPUTE_*` PaymentType; no `Task.auto_release`; no `Task` admin-status/flag field; no exposed audit-face endpoint; no reserved system User row. (All "designed-not-built" or "never-designed" — confirmed against the real files.)

**Concept-names list (provenance → trace#):**
- *place-vs-capability* (coined; #20) — is the surface a router or a cross-cutting capability?
- *role-gate attach-point* (`require_role(action)`; #12, #26) — the single seam replacing the duplicated flat gate.
- *action→role classification* (#26) — money→operator / work→moderator / platform→admin.
- *re-homing* (#1–9 vs roles) — re-assigning each built read + scattered action to a role.
- *per-task maker-checker* (#21) — runtime separation (verify≠release on one task), beyond per-role.
- *schema-home* (#13–18, #22) — where each unbuilt authority's data lives.
- *read-tiering* (#23) — response-shaping vs endpoint-splitting by role.
- *audit-face* (#19, #24) — the unexposed audit stream.
- *NOW/FORWARD split* (#27) — built reads re-homed now; unbuilt action-surfaces as seams.

**Frontier flags (for sensemaking):**
- **F-1 (CENTER):** place-vs-capability (#20) — does the structural model CONSOLIDATE the scattered actions under /admin, or keep them in domain routers and unify only the GATE (a cross-cutting capability)? Everything else (where to put release/dispute/admission endpoints) hangs off this.
- **F-2:** the role-gate attach-point (#12, #26) — per-route dependency vs per-action service classification; and whether maker-checker needs PER-TASK runtime separation (#21), not just the per-role split.
- **F-3:** built-reads-vs-roles re-homing (#1–3 vs the diamond) — re-home the 6 flat-gated reads to admin/operator/moderator WITHOUT the full RBAC; the gate seam is where role attaches.
- **F-4:** the unbuilt-action surfaces (#13–16) — release-queue, dispute-resolve, moderator-admission: each = schema-home + endpoint + view-row + role-gate; the prior structural finding designed the SCHEMA but not the ENDPOINT/VIEW/GATE surface.
- **F-5:** the small structural homes — moderator task-admission schema home (#22, #18); read-tiering shape (#23); audit-face graduation (#19, #24); system-User-vs-derived for the solvency reads (#16, #25).

**Workspace-populated status:** `{populated: true, extent: "all 8 regions read against the real files; built /admin surface + gate sites + models confirmed firsthand"}`.

**Recency distribution (descriptive only):** R-BUILT / R-SCATTER (admin + wallet + recording) = newest (admin files modified this session, Jun 21); R-DELTA / R-NOHOME = `source: none` (possibility — designed-but-unbuilt, no file) or older models (task/user/payment/proof = earlier commits). Recency NOT used to weight relevance.

---

## Telemetry

- Mode: artifact + possibility (dual) · entry: signal-first.
- Cycles: 8 regions · items enumerated: 30 · core: 17 · sub: 9 · side: 3 · umbrella: 0.
- Sub-phase (boundary-discovery): not fired (explicit-bounded territory).
- Convergence: territory exhaustively traversed at this resolution; no item filtered at uncertain-relevance; a second sweep surfaced only #29–30 (added). 
- `items_with_mtime`: ~22 (code) · `items_without_mtime`: ~8 (possibility/design candidates).
- Workspace-overload: not triggered.
- Failure modes checked: Missed-relevance (mitigated — swept the SCATTERED actions + the clarifier touchpoint a plain reading misses); Surfaced-irrelevance (none); Over-coverage (avoided — meaning-gaps tagged core, view-trivia side); Territory-mis-binding (held to STRUCTURAL — did not re-open the dashboard/role MEANING); Recency-bias (recency descriptive only); Interpretive-overstep (avoided — relational meaning deferred to sensemaking; gaps named, not resolved).
- **Self-assessment: PROCEED** — the structural surface is enumerated and confirmed firsthand; the center (place-vs-capability + the role-gate seam + re-homing + the unbuilt-action surfaces + the 6 meaning-gaps) is surfaced and handed to sensemaking as F-1…F-5.
