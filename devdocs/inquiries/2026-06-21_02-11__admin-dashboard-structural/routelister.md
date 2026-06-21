# Routelister — Admin Dashboard (structural layer) — onward route-field

## User Input

> territory: this inquiry's artifacts (_branch.md + the six discipline outputs). goal: produce the STRUCTURAL surface of the admin dashboard (endpoints + schema-deltas + seams, extending the built read slice, G1/G2/G3 fixed) and **enumerate what to BUILD next**. Concluded model (post-critique): an endpoint inventory over FOUR schema-deltas (release / dispute / balanced-transfer / reserved-system-User) each a recombination of an existing money primitive, + the NOW hardening S1 intrinsic-sign, build-ordered (release first → dispute cluster → reads/seams), with the full double-entry graduation deferred + four flagged user-decisions. Save routelister.md + the persistent _route.md (fresh).

- **Mode:** root / project-space (breadth) · **Entry point:** fresh.
- **Goal (received):** turn the concluded structural surface into onward directions — the build pieces in dependency order, the NOW hardening, the flagged decisions, and the next layer.

---

## Update (2026-06-21 — superseded-in-part + build status)

This inquiry's surface was DEEPENED + corrected by a later structural-surface inquiry (`devdocs/inquiries/2026-06-21_11-49__admin-dashboard-structural-surface/finding.md`) — the **LIVE structural onward field is there** (the seat = a gate-CAPABILITY; the single role-gate seam; the `_SIGN`-landmine + dispute-hold-model corrections). The dispute design (R5) was further refined by the dispute-model meaning (`devdocs/inquiries/2026-06-21_16-01__dispute-model-meaning/finding.md`). Build statuses of this route-field:

| route | status | note |
|---|---|---|
| **R1** release (`auto_release`) | **BUILT** | shipped — BUT with default = **auto**-release (a per-task `Task.auto_release` set at creation), NOT the planned manual-default-stamped-at-funding. The user chose auto-default; the flag opts INTO holding. Incl. `release_jump` + `/admin/worklist/releases`. |
| **R2** `_SIGN` intrinsic-sign | **BUILT** | the totality test ships (`test_system_account.py`) — guards the landmine. |
| **R3** transfer primitive (`DISPUTE_*` + `record_transfer`) | **PARTIAL / deferred** | the `DISPUTE_DEBIT/CREDIT` types + a general `record_transfer` are NOT built (disputes deferred). But the balanced-pair PATTERN shipped for commission (`COMMISSION` −1 / `COMMISSION_CREDIT` +1). |
| **R4** system account | **BUILT** | the reserved `is_system` User ships — AND it holds the commission reserve (see R8). |
| **R5** Dispute entity + lifecycle | **DEFERRED (design refined)** | build deferred; the dispute MEANING is now fully developed (`2026-06-21_16-01`): a jump-attached claim routed by money-state into DEFLECT/REVERSE; three-outcome fault (reject / system-absorbs-default / claw-capped). Supersedes R5's flat loss_bearer/beneficiary. |
| **R6** read detail views | **PARTIAL** | the system-account position in `/admin/overview` ships (`platform_reserve`); the per-user/per-task detail GETs don't. |
| **R7** seams | **FORWARD** | audit-face + `require_operator(op, action)` unbuilt; the `11-49` finding re-framed the gate as `require_role` + an action→role registry (supersedes R7's parametrize-`require_operator`). |
| **R8** commission-ripple | **RESOLVED → revenue-real** | the user chose to ROUTE commission to the system account (revenue is a real positive balance), NOT the recommended virtual-first. So R4 was built WITH a `settle_jump` change, and the reserve is a real account balance — a step toward R11. |
| **R9** minor flags | **PARTIAL** | refund-gate = payouts-only (built — `auto_release` doesn't gate reject); the dispute amount default is now the `16-01` finding's concern. |
| **R10** process layer | **FORWARD** | not opened. |
| **R11** double-entry graduation | **DEFERRED (nibbled)** | still deferred — but the `COMMISSION`/`COMMISSION_CREDIT` pair is its first brick (transfers as the money primitive). |

**Net:** R1/R2/R4 BUILT; R8 resolved AGAINST its own lean (revenue-real, not virtual-first); the live structural onward field + the dispute design moved to `11-49` + `16-01`. The per-route records below are preserved as the historical state at conclusion.

---

## Map Header

- **Identities enumerated:** 11 · **High-priority:** 3 (R1 release, R2 intrinsic-sign, R8 commission-ripple decision)
- **Field shape:** 7 build routes (teleological DEVELOP) · 2 decision routes (resolve the flags) · 1 next-layer (INVESTIGATE-FRONTIER) · 1 deferred graduation. The build splits into the INDEPENDENT release thread (R1) and the dispute CLUSTER (R3→R4→R5, gated by R8).

## Route Index

| # | Direction | grain | kind | engage | Prio |
|---|---|---|---|---|---|
| R1 | Build the RELEASE delta (P1) | project | teleological | DEVELOP | HIGH |
| R2 | Build the S1 INTRINSIC-SIGN hardening | project | epistemic | REFINE | HIGH |
| R3 | Build the TRANSFER primitive (P3) | project | teleological | DEVELOP | MED |
| R4 | Build the SYSTEM ACCOUNT (P2) | project | teleological | DEVELOP | MED |
| R5 | Build the DISPUTE entity + lifecycle (P4) | project | teleological | DEVELOP | MED |
| R6 | Build the READ DETAIL views (P5) | project | teleological | DEVELOP | LOW |
| R7 | Build the SEAMS (P6) | project | teleological | DEVELOP | LOW |
| R8 | Resolve the COMMISSION-RIPPLE decision | project | teleological | PURSUE-SEED | HIGH |
| R9 | Confirm the minor flags (backstop/refund-gate/amount) | project | epistemic | REFINE | LOW |
| R10 | Open the PROCESS-layer inquiry | project | teleological | INVESTIGATE-FRONTIER | MED |
| R11 | The DOUBLE-ENTRY graduation (deferred) | project | teleological | PURSUE-SEED | LOW |

---

## Per-route records

### R1 — Build the RELEASE delta (P1) FIRST
- **[Update (2026-06-21): BUILT — but the default was resolved the OTHER way: a per-task `Task.auto_release` defaulting to AUTO (set at creation), not the manual-default-stamped-at-funding this record planned. So the "MUST flip the global default to manual + update auto-settle tests" note below did NOT apply (auto-default preserved the existing tests). Incl. `release_jump` + `/admin/worklist/releases`.]**
- grain: project-space · kind: teleological · engagement-type: **DEVELOP** · Priority: **HIGH** · Confidence: **HIGH**
- **Movement:** `Task.auto_release` (stamped at funding from global `SETTLEMENT_AUTO_RELEASE` = manual at launch) + `rule_jump` caller-branch (auto→settle inline, manual→defer-mark-VERIFIED) + `release_jump` action + `GET /admin/worklist/releases` (VERIFIED jumps with no Settlement) + a release endpoint.
- **WHY:** decomposition's independent thread + the highest-value first build — it unblocks the payment-release queue the user asked about, it's self-contained, and it implements the resolved G1. `settle_jump` is UNCHANGED.
- **Guidance (full):** keep `settle_jump` pure (the caller branches). · "unreleased" = a derived query, no new jump status. · **MUST:** the global default flips to manual → UPDATE the existing auto-settle tests (set `auto_release=True` or keep an auto test-default) — a bounded chore (the tests already monkeypatch settings).
  - Meaning-gaps: refund-gate — low — does `auto_release` gate REJECTED→refund too? (lean: payouts-only; safely defaulted).

### R2 — Build the S1 INTRINSIC-SIGN hardening
- grain: project-space · kind: epistemic · engagement-type: **REFINE** · Priority: **HIGH** · Confidence: **HIGH**
- **Movement:** assert `_SIGN` is TOTAL over `PaymentType` (a startup check or a one-line test `set(_SIGN) == {t.value for t in PaymentType}`), so adding a type without its sign fails loudly.
- **WHY:** the critique's clean SURVIVE — a ~3-line fix for the decomposition's single highest-risk hidden coupling (I-3: a new PaymentType without a `_SIGN` entry silently corrupts every balance). Do it BEFORE/WITH R3 (which adds the two DISPUTE types).
- **Guidance (compact):** pair it with R3 — the moment new types are added is exactly when the landmine would fire. (bc the assertion guarantees R3 can't ship a half-registered type.)

### R3 — Build the TRANSFER primitive (P3)
- grain: project-space · kind: teleological · engagement-type: **DEVELOP** · Priority: **MED** · Confidence: **HIGH**
- **Movement:** `PaymentType += DISPUTE_DEBIT(−1)/DISPUTE_CREDIT(+1)` (+ `_SIGN` entries, guarded by R2) + `Payment.dispute_id` (nullable FK) + a THIN general `record_transfer(db, *, from_user, to_user, amount, reason, dispute_id, coin)` writing the balanced pair in one txn + a conservation test.
- **WHY:** foundational for the dispute cluster (decomposition P3 → P4) and the first brick of the eventual double-entry (innovation) — built general so the graduation is incremental.
- **Guidance (compact):** "general" = the thin from→to signature ONLY — NOT the double-entry refactor (that's R11). (bc the framing must not seduce into building escrow/revenue accounts now.)
  - Meaning-gaps: DB-backstop — low — add a partial-unique on the dispute transfer as a belt-and-suspenders to the status-lock (lean: yes, money code).

### R4 — Build the SYSTEM ACCOUNT (P2)
- **[Update (2026-06-21): BUILT — a reserved `is_system` User + `system_user(db)` getter, filtered from `/admin/users` + the real-user aggregates. Per R8 it ALSO holds the commission reserve (revenue-real), so it's non-empty + its balance is the solvency reserve.]**
- grain: project-space · kind: teleological · engagement-type: **DEVELOP** · Priority: **MED** · Confidence: **MED**
- **Movement:** `SYSTEM_USER_ID` config + a seeded reserved `User` + a `system_user(db)` getter; the dispute transfer debits/credits it as the "system" party.
- **WHY:** G3's real account; reuses the ledger. **Gated by R8** (the commission-ripple decides whether R4 also touches `settle_jump`).
- **Guidance (compact):** pollution-guards — filter `SYSTEM_USER_ID` from the admin `/users` list; ensure it can't auth (no email/password) or participate (never a jumper/launcher); the double-entry oracle SHOULD include it (its balance is real money).

### R5 — Build the DISPUTE entity + lifecycle (P4)
- grain: project-space · kind: teleological · engagement-type: **DEVELOP** · Priority: **MED** · Confidence: **MED**
- **Movement:** the `Dispute` model (against jump, operator-opened, status open|resolved, amount OPERATOR-ENTERED defaulting to gross `you_earn`, loss_bearer, beneficiary) + `open_dispute` + `resolve_dispute` (row-lock + status guard → `record_transfer` via R3, system party via R4) + `GET /admin/worklist/disputes` + `POST /admin/disputes/{id}/resolve` + a double-resolve 409 test.
- **WHY:** the G2 authority; the bigger new subsystem. DEPENDS on R3 (transfer) + R4 (system party). DESIGNED now / BUILT after release (decomposition order).
  - Meaning-gaps: amount-basis — mid — operator-entered dissolves the gross-vs-net ambiguity (the operator picks the amount per case); partial-amount + user-opened = FORWARD.

### R6 — Build the READ DETAIL views (P5)
- grain: project-space · kind: teleological · engagement-type: **DEVELOP** · Priority: **LOW** · Confidence: **HIGH**
- **Movement:** `GET /admin/users/{id}` (their payments/jumps) + `GET /admin/tasks/{id}` (its jumps/settlements) + the system-account position in `/admin/overview`.
- **WHY:** additive pure-derived reads — independent, buildable anytime (the system-account position depends on R4).

### R7 — Build the SEAMS (P6)
- grain: project-space · kind: teleological · engagement-type: **DEVELOP** · Priority: **LOW** · Confidence: **MED**
- **Movement:** `GET /admin/audit` over existing `AuditEvent` (the audit-face seam — cheap; the data exists) + parametrize `require_operator(op, action="...")` (the maker-checker role hook; action ignored now).
- **WHY:** the FORWARD seams as SHAPES — the audit endpoint is cheap enough to ship now-or-forward; the gate-by-action is a signature refactor that costs nothing now and is the role attachment point later.

### R8 — Resolve the COMMISSION-RIPPLE decision
- **[Update (2026-06-21): RESOLVED → revenue-real (AGAINST this record's "recommend virtual-first" lean). The user chose to route commission to the system account, so `settle_jump` now writes the `COMMISSION_CREDIT` and the reserve is a real positive balance — a deliberate step toward R11. The virtual-first option below was NOT taken.]**
- grain: project-space · kind: teleological · engagement-type: **PURSUE-SEED** · Priority: **HIGH** · Confidence: **MED**
- **Movement:** decide — commission stays VIRTUAL (the system account goes negative when it absorbs a dispute; non-invasive) vs commission CREDITS the system account (revenue becomes a real positive balance; touches the just-built `settle_jump` + the double-entry oracle).
- **WHY:** a flagged user-decision that GATES R4 (whether the system account hardens with or without a settle_jump change). Recommend **virtual-first** (don't touch the settled engine); revenue-real is the R11 graduation.
- **Guidance (compact):** decide before R4 hardens. (bc it's the one delta that could ripple into the money core.)

### R9 — Confirm the minor flags
- grain: project-space · kind: epistemic · engagement-type: **REFINE** · Priority: **LOW** · Confidence: **HIGH**
- **Movement:** confirm the three lean-resolved minors — the DB-backstop (lean yes), the refund-gate (lean payouts-only), the dispute amount default (lean gross you_earn, operator-overridable).
- **WHY:** each is already leaned; a quick confirm avoids a build-time surprise. Low stakes.

### R10 — Open the PROCESS-layer inquiry
- grain: project-space · kind: teleological · engagement-type: **INVESTIGATE-FRONTIER** · Priority: **MED** · Confidence: **MED**
- **Movement:** the next sequential layer (Meaning → Structural → **Process**) — the operator's step-by-step workflows + the build sequence over this surface.
- **WHY:** the surface is now fixed (a stable referent); the Layer Commitment sequenced Process last. The build-order (R1→R3→R4→R5) is the structural input it sequences workflows over.
- **Guidance (compact):** open after the NOW surface is built-or-confirmed; the process layer presupposes the exposed surface.

### R11 — The DOUBLE-ENTRY graduation (deferred)
- grain: project-space · kind: teleological · engagement-type: **PURSUE-SEED** · Priority: **LOW** · Confidence: **LOW**
- **Movement:** the full double-entry refactor — `record_transfer` becomes THE money primitive; escrow + revenue + system all real accounts; a money row carries its leg-sign (debit/credit) so `_SIGN` retires; settle/fund/refund/commission/dispute all unify as transfers.
- **WHY:** innovation's named GRADUATION — the eventual accounting architecture, cheapest to adopt at the TON crypto-rail rewrite (the engine is touched anyway). Named so R3's thin primitive is built as its first brick, not a throwaway.
- **Guidance (compact):** DEFERRED — do NOT build now (the critique right-sized it as over-reach at points-scale). Revival: the TON-rail rewrite.

---

## Excluded (candidates considered, not routed — with reasons)

- **"Re-open the meaning layer (the essence/the 4 open decisions)."** Excluded — the meaning is fixed (concluded in the meaning inquiry); G1/G2/G3 are resolved. Engaging it advances nothing structural.
- **"Build the full double-entry NOW."** Excluded as a NOW route — the critique judged it over-reach at points-scale; it lives as R11 (deferred). Building it now would rewrite the just-built engine.
- **"The money-loop's other next steps (TON rail, proof→verdict integration, the points pilot)."** Excluded — out of territory: a different line of work (the money loop / launch), not this dashboard-structural inquiry's onward field.

---

## Telemetry

- Mode: root / project-space (breadth) · entry: fresh.
- Identities enumerated: 11 · teleological: 8 · epistemic: 2 (R2, R9) · high-priority: 3 (R1, R2, R8).
- Individuations: the dispute CLUSTER kept as THREE routes (R3 transfer / R4 system-account / R5 dispute) — lean-to-split preserves the P3→P4 / P2→P4 build dependencies (merging would hide them). The three minor flags MERGED into R9 (they share one goal-role: confirm-a-lean-resolved-minor) — an attributive grouping, not a hidden concept. R2 (intrinsic-sign) split out as its own route (the critique's clean SURVIVE, distinct from R3).
- Uncertain individuations: R8 (commission-ripple) could be seen as a sub-part of R4; kept SEPARATE because it's a decision that GATES R4 (a decision-route, not a build-route).
- Stale entries: none (fresh).
- Convergence: swept at identity resolution; a second sweep yielded no new identities.
- Frontier flags: none (the process layer is routed as R10; the graduation as R11 — not dumped).
- Failure modes checked: Over-merge (avoided — the dispute cluster split; intrinsic-sign split), Wrong-grain (identities not manifestations), Goal-loss (every route biased to "what to build/decide next"), Selection-creep (NO winner chosen — R1/R2/R8 marked HIGH as salience, not "the decision"; the build ORDER is reported as decomposition's dependency fact, not a routelister pick), Process-coupling (routes are concept-directions; no terminate/widen control-flow).
- **Self-assessment: PROCEED** — the onward build-field is enumerated and typed; the independent release thread (R1) is cleanly separated from the gated dispute cluster (R3→R4→R5, gated by R8), the NOW hardening (R2) is isolated, the graduation (R11) is named+deferred, and the next layer (R10) is routed — with the flagged decisions preserved as routes, not pre-decided.
