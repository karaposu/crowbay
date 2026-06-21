# Surfacing — Admin Dashboard (structural layer)

## User Input

> Territory: `_branch.md` for this inquiry. DUAL case, STRUCTURAL layer (meaning fixed; process excluded). (1) ARTIFACT — read the actual code the surface extends (the built read-only admin slice, the existing operator action endpoints, the money spine, the conventions) and note what's ABSENT (no release-gate, no Dispute, no reversal/transfer type, no real system account, no admin role, no audit-read). (2) POSSIBILITY — the structural surface to design: Worklist + State-of-the-World endpoints, the action endpoints (verify/extract built; release per G1; dispute-transfer per G2), the SCHEMA-DELTAS the authorities force, the FORWARD seams (audit-face, maker-checker, AI-verdict), the output-grain question. Center on: schema-deltas + action-endpoint surface + FORWARD seams. Save surfacing.md.

- **Mode:** dual — `artifact` (existing code) + `possibility` (surface to design). **Entry:** signal-first.
- **Purpose (bias):** define the admin dashboard's exposed surface (endpoints + schema + seams) for the NOW slice, extending the built read-only code, with G1/G2/G3 as fixed inputs.

---

## WORKSPACE (surfaced items, relevance-tagged)

Levels: **core** (the load-bearing surface/delta) · **sub** (a component) · **side** (grounding/convention) · **umbrella** (kept under uncertainty).

### Region A — ARTIFACT: the built read-only NOW slice (the surface so far)
- **A1 · the 4 admin read endpoints** — `sub` / HIGH. `routers/admin.py`: `GET /admin/overview` (per-coin positions + busyness), `/admin/users` (aggregates), `/admin/worklist/verdicts` (SUBMITTED jumps), `/admin/worklist/extractions` (users w/ uploaded proofs). The State-of-the-World + half the Worklist already exposed.
- **A2 · the operator-gate pattern** — `sub` / HIGH. `admin.require_operator(operator)` over `OPERATOR_USER_IDS` (config), called at the top of each endpoint. The reusable authorization seam for every new admin endpoint.
- **A3 · the read-projection shape** — `side` / HIGH. service returns typed schema objects; router wraps in `Page[T]`; all derived (no stored admin state). The template the new read views follow.

### Region B — ARTIFACT: the existing operator ACTION endpoints (the seat's headless authorities)
- **B1 · the VERIFY authority** — `core` / HIGH. `POST /tasks/{id}/jumps/{jid}/verdict` (`routers/tasks.py rule_jump_verdict` → `services/verdict.py rule_jump`): operator rules SUBMITTED→VERIFIED/REJECTED, which **today auto-settles**. This is the authority G1 wants to split (verify ≠ release).
- **B2 · the EXTRACT authority** — `sub` / HIGH. `POST /verification/{user_id}/verify` + `/reject` (`routers/verification.py` → `verify_user`/`reject_proofs`): operator types attributes (R3). The 4th non-money authority, already built.
- **B3 · faucet / cancel / sweep** — `side` / MED. `wallet.faucet` (money-in), `tasks.cancel`/`sweep-expired` (close-out). Existing operator money actions the dashboard will also surface.

### Region C — ARTIFACT: the money spine the action surface MUST route through
- **C1 · the ledger primitive + sign-map** — `core` / HIGH. `services/ledger.py`: `record_payment` (append-only), `balance` (derived signed sum over COMPLETED), `POINTS`; `_SIGN` assigns a FIXED sign per `PaymentType`. **Load-bearing constraint:** any new money event is a Payment row with a fixed-sign type — a transfer (debit-X / credit-Y) needs TWO rows (a −1 type + a +1 type), because one type cannot be both signs.
- **C2 · the PaymentType vocabulary** — `core` / HIGH. DEPOSIT(+1)/PAYOUT(+1)/REFUND(+1) · WITHDRAWAL(−1)/ESCROW_HOLD(−1)/COMMISSION(−1). The reversal/transfer event (G2) needs new type(s) here.
- **C3 · the exactly-once anchor pattern** — `core` / HIGH. `db/models/settlement.py`: `Settlement.jump_id UNIQUE` inserted in the same txn as the payout = the per-jump exactly-once guard. The dispute-resolution transfer (G2) needs its OWN such anchor (a per-dispute UNIQUE key).
- **C4 · settle_jump / close_out / verdict→settle** — `core` / HIGH. `services/settlement.py` + `services/verdict.py`: verdict currently calls `settle_jump` inline. G1 (manual release) DECOUPLES this — the verdict stops settling; a release action settles.
- **C5 · commission is VIRTUAL** — `core` / HIGH. COMMISSION is a −1 row on the jumper; platform revenue = Σ(COMMISSION rows), NO account holds it. G3 (real system account) changes this: the platform becomes a debitable balance.
- **C6 · the settlement-backend flag + Task.commission_rate** — `side` / MED. `SETTLEMENT_BACKEND` (off|points|real_crypto), `Task.commission_rate` (stamped at funding). The config seam release-config might extend.

### Region D — ARTIFACT: conventions the surface follows
- **D1 · Page[T] + response_model + operator-gate-in-service** — `side` / HIGH. The endpoint conventions every new admin route follows.
- **D2 · the migration format** — `side` / HIGH. alembic `src/migrations/versions/*` (down_revision chain; head = `c3d4e5f6a7b8`). Every schema-delta needs one.
- **D3 · audit.record writes AuditEvent** — `sub` / MED. operator endpoints already call `audit.record(...)`; the rows exist (`db/models/audit.py`) — nothing READS them yet (the audit-face seam's data is already there).

### Region E — ARTIFACT: the ABSENCES (confirmed-absent structure the authorities force) [CORE]
- **E1 · NO release-gate** — `core` / HIGH. verdict auto-settles; there is no "verified-but-unreleased" state, no release action, no release-config. G1 forces all three.
- **E2 · NO Dispute entity/lifecycle** — `core` / HIGH. disputes don't exist as data; "open disputes" (a worklist) + "give back money" (an action) have no model.
- **E3 · NO reversal/transfer event** — `core` / HIGH. settlement is one-way; `close_out` only refunds UNDRAWN hold. A paid PAYOUT cannot be moved/reversed. G2's operator-directed transfer has no ledger primitive.
- **E4 · NO real system/platform account** — `core` / HIGH. commission revenue is virtual (E/C5). G2's "system eats the loss" needs a debitable system balance — absent.
- **E5 · NO admin role distinct from OPERATOR_USER_IDS** — `sub` / MED. the gate is a flat id-list; no verifier-vs-releaser roles (the maker-checker seam has nowhere to attach yet).
- **E6 · NO audit-read surface** — `sub` / MED. D3's rows are unexposed; the audit-face seam = an endpoint over them.

### Region F — POSSIBILITY: the WORKLIST face endpoints (the surface to design)
- **F1 · verdict-queue + extraction-queue** — `sub` / HIGH. BUILT (A1). May extend with detail (the proof/recording reference for review).
- **F2 · the PAYMENT-RELEASE queue (NEW, G1)** — `core` / HIGH. a queue of VERIFIED-but-unreleased jumps awaiting the operator's release press (only exists in manual-release mode). Presupposes E1's new jump state.
- **F3 · the DISPUTE queue (NEW, G2)** — `core` / HIGH. a queue of OPEN disputes awaiting operator resolution. Presupposes E2's Dispute entity.

### Region G — POSSIBILITY: the STATE-OF-THE-WORLD face
- **G1 · overview + users** — `sub` / HIGH. BUILT (A1).
- **G2 · per-user / per-task DETAIL views (NEW)** — `sub` / MED. drill-downs (a user's payments/jumps; a task's jumps/settlements) — derived reads, buildable now.
- **G3 · the system-account / wallet view (NEW, G3)** — `core` / MED. exposes the real platform account's balance once E4 exists; today the overview shows virtual commission revenue.

### Region H — POSSIBILITY: the ACTION endpoints (the authorities) [CORE]
- **H1 · verify / extract** — `sub` / HIGH. BUILT (B1/B2).
- **H2 · the RELEASE action (NEW, G1)** — `core` / HIGH. `POST .../release` (or a flag on the verdict): settles a VERIFIED-but-unreleased jump. Plus the release-config that decides auto vs manual.
- **H3 · the DISPUTE-RESOLVE action (NEW, G2)** — `core` / HIGH. `POST /admin/disputes/{id}/resolve` with `{loss_bearer ∈ system|jumper|launcher, beneficiary ∈ jumper|launcher, amount}` → emits a conservation-preserving transfer (debit loss-bearer, credit beneficiary), exactly once.
- **H4 · the DISPUTE-OPEN action (NEW, G2)** — `sub` / MED. who opens a dispute (launcher/jumper via a user endpoint, or operator-only at cold-start?) — the lifecycle entry.

### Region I — POSSIBILITY: the SCHEMA-DELTAS (the load-bearing new structure) [CORE — CENTERED]
- **I1 · release-config** — `core` / HIGH. a flag deciding auto-release vs manual. **GAP (where it lives):** a `Task` column (`release_mode`) / a global `SETTLEMENT_*` setting / per-task-overriding-global. + a jump state to distinguish "verified, awaiting release" from "verified + released" (a status value or a `released_at`/Settlement-deferral).
- **I2 · the Dispute entity** — `core` / HIGH. fields: id, against (jump_id and/or task_id), opener, status (open|resolved|rejected), amount, reason, created_at, resolved_at, resolution (loss_bearer, beneficiary). **GAP:** against-jump vs against-task; amount = full `you_earn` vs partial.
- **I3 · the REVERSAL/TRANSFER PaymentType(s)** — `core` / HIGH. **GAP (the structural fork):** ONE signed transfer vs a PAIR of types (a new −1 `DISPUTE_DEBIT` + a +1 `DISPUTE_CREDIT`) — forced because `_SIGN` is fixed-per-type (C1). + the exactly-once anchor: a per-dispute UNIQUE key mirroring `Settlement.jump_id` (a `DisputeResolution` row, or `Dispute.id` used once).
- **I4 · the real SYSTEM/PLATFORM account** — `core` / HIGH. **GAP (the structural fork):** a reserved `User` row (a `SYSTEM_USER_ID` — reuses `ledger.balance`/`record_payment` for free) vs a new `Account` entity. + the ripple: does COMMISSION now CREDIT the system account (making revenue real) instead of being a virtual −1 on the jumper? (a commission-flow change, or leave commission virtual and only fund the system account another way.)

### Region J — POSSIBILITY: the FORWARD SEAMS (design the seam, NOT the build)
- **J1 · the AUDIT-FACE seam** — `sub` / MED. `GET /admin/audit` over the existing AuditEvent rows (D3) — the data exists; the seam is one read endpoint. Design the seam shape; the full accountability face is FORWARD.
- **J2 · the MAKER-CHECKER seam** — `core` / MED. the release authority separable from the verify authority across two operators. **Seam:** a role/permission concept (a verifier role ≠ releaser role) where `OPERATOR_USER_IDS` is today flat (E5). Design WHERE roles plug in; don't build roles.
- **J3 · the human→AI verdict seam** — `side` / HIGH. ALREADY a seam: `rule_jump(outcome)` is decoupled from WHO decides (basis⟂authority). The structural surface just notes it (no new structure).

### Region K — POSSIBILITY: the output-grain + the structural meaning-gaps
- **K1 · output-grain (the MQA axis)** — `core` / HIGH. buildable-spec (ready endpoints + schema + migrations) vs structural-map (organized inventory). The decomposition/sensemaking must take a position.
- **K2 · the load-bearing structural gaps** — `core` / HIGH (consolidated from I): (a) WHERE release-config lives; (b) reversal = new-type vs type-pair; (c) system-account = reserved-User vs new-Account (+ commission ripple); (d) dispute amount full vs partial + against jump vs task; (e) the transfer's exactly-once anchor.

---

## THIN ARTIFACT

### Traversal Trace

| # | Region | Item id(s) | Verdict | Conf | Note | Recency |
|---|---|---|---|---|---|---|
| 1 | A built-slice | A1 reads; A2 gate; A3 projection | sub,sub,side | HIGH | State-of-World + half the Worklist already exposed | fs / this-session |
| 2 | B operator-actions | B1 verify; B2 extract; B3 faucet/cancel/sweep | core,sub,side | HIGH | the seat's authorities, headless | fs / this-session |
| 3 | C money-spine | C1 ledger+sign; C2 types; C3 anchor; C4 settle; C5 virtual-commission; C6 flag | core×4,side | HIGH | the constraints the action surface routes through | fs / this-session |
| 4 | D conventions | D1 Page+gate; D2 migrations; D3 audit-writes | side,side,sub | HIGH | how new surface is shaped | fs / this-session |
| 5 | E ABSENCES | E1 no-release; E2 no-dispute; E3 no-reversal; E4 no-system-acct; E5 no-roles; E6 no-audit-read | core×4,sub,sub | HIGH | the structure the authorities force | fs / this-session |
| 6 | F worklist | F1 built; F2 release-queue; F3 dispute-queue | sub,core,core | HIGH | new queues presuppose E1/E2 | none |
| 7 | G state-of-world | G1 built; G2 detail; G3 system-acct-view | sub,sub,core | HIGH/MED | drill-downs + the real-account view | none |
| 8 | H actions | H1 built; H2 release; H3 dispute-resolve; H4 dispute-open | sub,core,core,sub | HIGH | the new authorities' endpoints | none |
| 9 | I schema-deltas | I1 release-config; I2 Dispute; I3 reversal-type; I4 system-account | core×4 | HIGH | CENTERED — the load-bearing new structure | none |
| 10 | J seams | J1 audit-face; J2 maker-checker; J3 AI-verdict | sub,core,side | MED/HIGH | design the seam, not the build | none |
| 11 | K grain+gaps | K1 spec-vs-map; K2 the 5 structural gaps | core,core | HIGH | what decomposition/sensemaking must resolve | none |

### State Summary

- **Territory echo:** the Crowdjump admin code (built read slice + operator actions + money spine + conventions) ∪ the structural surface to design (endpoints + schema-deltas + seams), structural layer only.
- **Purpose echo:** define what the Operator's Seat exposes — endpoints + schema + FORWARD seams — extending the built slice, with G1/G2/G3 fixed.
- **Coverage map:**
  - A/B/C/D (what exists) — **confirmed** (the surface extends a real, known codebase).
  - E (absences) — **confirmed** (the 4 core gaps the authorities force are isolated).
  - F/G/H (the endpoint surface) — **confirmed** (built vs new clearly split).
  - I (schema-deltas) — **confirmed + CENTERED** (the load-bearing new structure, each with its fork).
  - J (seams) — **scanned** (audit-face + maker-checker as seams; AI-verdict already seamed).
  - K (grain + gaps) — **confirmed** (the open questions handed to decomposition/sensemaking).
- **Confirmed-absent (in code, load-bearing):** release-gate · Dispute entity · reversal/transfer ledger event · real system/platform account · operator roles · audit-read endpoint.
- **Concept-names:** verified-but-unreleased-state · release-config-location · operator-directed-transfer · debit-credit-pair (fixed-sign constraint) · per-dispute-exactly-once-anchor · reserved-system-User vs Account-entity · commission-goes-real (ripple) · dispute-against-jump-vs-task · amount-full-vs-partial · audit-face-seam · maker-checker-role-seam · output-grain(spec-vs-map).
- **Recency:** Regions A–D/E reference real files modified THIS session (fs, newest); F–K are design possibilities (`source:none`).
- **Frontier flags (for sensemaking):**
  - F-1 (CENTER): resolve the four SCHEMA-DELTAS' forks (I1 release-config location · I2 Dispute shape · I3 reversal-type vs pair + anchor · I4 system-account reserved-User vs Account + commission ripple).
  - F-2: resolve how G1's manual-release reshapes the verdict→settle coupling (the new jump state + which action settles).
  - F-3: resolve the output-grain (K1 buildable-spec vs structural-map) — gates how the finding is expressed.
  - F-4: resolve the FORWARD seams' shape (audit-face endpoint; maker-checker role attachment point) — seam, not build.
- **Workspace-populated:** {populated: true, populated-at: 2026-06-21_02-14, extent: Regions A–K read into attention with per-item tags}.

### Telemetry

- Mode: dual (artifact + possibility); entry: signal-first.
- Cycles: 11 regions; items ~40; tags — core: 18, sub: 13, side: 7, umbrella: 0.
- Sub-phase (boundary-discovery): not fired (explicit-bounded).
- Convergence: territory swept at structural resolution; no item filtered under uncertainty.
- Workspace-overload: not triggered.
- Failure modes checked: Missed-relevance (mitigated via the E-region absence sweep + the K2 gap consolidation), Interpretive-overstep (avoided — gaps/forks surfaced as OPEN, not resolved; resolution deferred to sensemaking/decomposition), Purpose-loss (structural-surface purpose held), Recency-bias (none — design items correctly source:none, not down-weighted).
- items_with_mtime: ~20 (A–E, real files); items_without_mtime: ~20 (F–K).

**Self-assessment verdict: PROCEED** — the structural surface is surfaced with the built/absent split clear and the four load-bearing schema-deltas (I1–I4) centered with their forks intact. Resolution (which fork; the grain) is correctly handed to sensemaking + decomposition via sharp frontier flags.
