# Routelister — Administrative member roles — onward route-field

## User Input

> territory: this inquiry's artifacts. goal: clarify the role MODEL (admin/operator/moderator/member) + enumerate what to DO next. Concluded model (post-critique): a money-sensitivity DIAMOND (admin platform / operator money + moderator work as disjoint siblings / member) whose operator/moderator split FILLS the structural finding's maker-checker seam; a generative rule + secure-defaults posture (principles NOW, enforcement DEFERRED); two orthogonal axes; founder=admin bootstrap. STILL-OPEN: KYC-extract tier, read-tiering. RECOMMENDED (confirm): self-admin-ban, per-task-enforced-separation, admin=app-role-not-infra. DEFERRED: permissions-not-roles (ABAC). Save routelister.md + the persistent _route.md (fresh).

- **Mode:** root / project-space (breadth) · **Entry point:** fresh.
- **Goal (received):** turn the settled role model into onward directions — the next (RBAC structural) layer, the decisions to confirm/resolve, the cross-finding reconciliation, the deferred graduation.

---

## Map Header

- **Identities enumerated:** 6 · **High-priority:** 2 (R2 confirm-recommendeds, R1 RBAC-structural-inquiry)
- **Field shape:** the MODEL is delivered (this finding); the field is what to DO with it — confirm the recommendeds (R2), open the structural RBAC layer (R1), resolve the 2 open policy decisions (R3), reconcile the authority→role mapping (R4), with two deferred graduations (R5 audit-face-gradient, R6 ABAC).

## Route Index

| # | Direction | grain | kind | engage | Prio |
|---|---|---|---|---|---|
| R1 | Open the RBAC STRUCTURAL layer (Role + require_role) | project | teleological | INVESTIGATE-FRONTIER | HIGH |
| R2 | Confirm the recommended-resolutions + admin-scope | project | epistemic | TEST | HIGH |
| R3 | Resolve the 2 still-open policy decisions | project | teleological | PURSUE-SEED | MED |
| R4 | Reconcile the authority→role mapping across findings | project | epistemic | CONSOLIDATE | MED |
| R5 | Fold the audit-gradient into the deferred audit-face | project | teleological | DEVELOP | LOW |
| R6 | The permissions-not-roles (ABAC) graduation | project | teleological | PURSUE-SEED | LOW |

---

## Per-route records

### R1 — Open the RBAC STRUCTURAL layer
- grain: project-space · kind: teleological · engagement-type: **INVESTIGATE-FRONTIER** · Priority: **HIGH** (to open) · Confidence: **MED**
- **Movement:** the next sequential layer for roles — a `Role` concept on the User (admin/operator/moderator/none), the action→role classification (the generative rule), and `require_role(action)` replacing the flat `OPERATOR_USER_IDS` — filling the structural finding's maker-checker seam (`require_operator(op, action)`).
- **WHY:** the MODEL is now settled (a stable referent); the RBAC schema/gate is the structural implementation. It's the same Meaning→Structural sequence the dashboard used.
- **Guidance (full):** the classification rule (money/work/platform → operator/moderator/admin) gives each `action` its required role. · the ENFORCEMENT of separation (self-admin-ban, per-task verify≠release) is a sub-part **deferred to first-hire** (no conflict at solo scale) — design the seam, gate the build. · relates to the structural finding's action-builds (release/dispute): those actions need their role-gate, so the RBAC layer and the dashboard-action builds interlock — sequence them together.
  - Meaning-gaps: build-urgency — mid — at solo scale the founder is admin via today's flat gate; the RBAC BUILD is gated to the first hire, though designing it now is the foundation the user asked for.

### R2 — Confirm the recommended-resolutions + admin-scope
- grain: project-space · kind: epistemic · engagement-type: **TEST** · Priority: **HIGH** · Confidence: **HIGH**
- **Movement:** get the user's ratification of the three recommended positions — (i) conflict-of-interest → **self-administration ban** (staff may participate but never administer their own participation); (ii) enforced-vs-allowed → **per-task enforced separation** (same user can't verify AND release the same task); (iii) admin-scope → **app-role** (full dashboard power; "DB access" = the founder's infra reality, NOT an app permission).
- **WHY:** the loop RECOMMENDED these (didn't invent-and-commit) — the structural layer (R1) consumes them, so the user should confirm before they harden.
- **Guidance (compact):** present the three as the confirmation surface; each has a clean default. (bc R1 builds on them.)

### R3 — Resolve the 2 still-open policy decisions
- grain: project-space · kind: teleological · engagement-type: **PURSUE-SEED** · Priority: **MED** · Confidence: **MED**
- **Movement:** decide — (a) the **KYC-extract tier** (is attribute-extraction a moderator/work power, or higher because it's PII-sensitive?); (b) the **read-tiering** (which reads are admin-only — total platform money / the system wallet — vs role-scoped — each role sees its own worklist?).
- **WHY:** two genuine policy choices the model located but left open; they shape the partition's edges.
- **Guidance (compact):** both are leaf decisions (neither gates the other); lean: KYC=moderator-with-a-PII-note; reads=total-money-admin-only + worklists-role-scoped.

### R4 — Reconcile the authority→role mapping across findings
- grain: project-space · kind: epistemic · engagement-type: **CONSOLIDATE** · Priority: **MED** · Confidence: **HIGH**
- **Movement:** propagate the split — the prior meaning/structural findings' generic "operator" (one flat tier) now resolves to **verify→moderator, money(release/dispute/edit-task)→operator, platform→admin**. Update the dashboard authority assignments so each action gates on the right role.
- **WHY:** the critique flagged the reconciliation — the earlier role-agnostic authorities need the role mapping stamped on them so R1 implements the right gates.
- **Guidance (compact):** it's a relabeling, not a redesign — the authorities are unchanged; only WHICH role each requires is now fixed.

### R5 — Fold the audit-gradient into the deferred audit-face
- grain: project-space · kind: teleological · engagement-type: **DEVELOP** · Priority: **LOW** · Confidence: **MED**
- **Movement:** when the structural finding's audit-face seam (`GET /admin/audit`) is built, weight it by the **audit-gradient** (the more money-power, the more logged; admin = break-glass — rare, heavily-logged).
- **WHY:** the role model supplies the design principle for the (deferred) audit-face — power ⇒ logging.
- **Guidance (compact):** DEFERRED with the audit-face; the gradient is the principle that tells it what to weight.

### R6 — The permissions-not-roles (ABAC) graduation
- grain: project-space · kind: teleological · engagement-type: **PURSUE-SEED** · Priority: **LOW** · Confidence: **LOW**
- **Movement:** the eventual move from 3 fixed roles to per-permission grants (attribute-based access) — roles become bundles of classified authorities.
- **WHY:** innovation's named graduation; the generative rule (money/work/platform) is the bridge. DEFERRED — over-engineering 3 roles at solo scale.
- **Guidance (compact):** revive when the team + authorities multiply enough that 3 fixed roles chafe (sub-typed operators, regional moderators, custom grants).

---

## Excluded (candidates considered, not routed — with reasons)

- **"Re-open the role MEANING (the essences / the diamond)."** Excluded — the model is settled (this finding); the ladder was killed. Engaging it advances nothing.
- **"BUILD the RBAC enforcement (self-admin-ban / per-task-separation) NOW."** Excluded as a NOW route — the critique right-sized it as principle-now / enforce-at-first-hire; the enforcement build is a gated sub-part of R1, not an immediate action (no conflict at solo scale).
- **"The dashboard's own next builds (release / dispute / detail-views)."** Excluded — out of territory: that's the STRUCTURAL-dashboard inquiry's route-field; this roles inquiry only INTERLOCKS with it (R1's guidance notes the interlock), it doesn't own those routes.

---

## Telemetry

- Mode: root / project-space (breadth) · entry: fresh.
- Identities enumerated: 6 · teleological: 4 · epistemic: 2 (R2 TEST, R4 CONSOLIDATE) · high-priority: 2 (R1, R2).
- Individuations: R2 (confirm-recommendeds) kept SEPARATE from R3 (resolve-still-opens) — they're different epistemic states (recommended-needs-ratification vs genuinely-open); merging would blur "the loop has a default" vs "the loop has no default." R4 (reconcile) split from R1 (build) — reconciliation is a cross-finding consolidation, not a build step. The audit-gradient (R5) + ABAC (R6) kept as distinct deferred routes.
- Uncertain individuations: R5 (audit-gradient) could be seen as a sub-part of the structural finding's audit-face route (cross-inquiry); kept here as the role model's contribution to it (the gradient principle), flagged as interlocking.
- Stale entries: none (fresh).
- Convergence: swept at identity resolution; a second sweep yielded no new identities.
- Frontier flags: none (R1 routes the structural layer; R6 the graduation — not dumped).
- Failure modes checked: Over-merge (avoided — confirm-vs-resolve split; reconcile split from build), Goal-loss (every route biased to "what to do with the settled model"), Selection-creep (NO winner chosen — R1/R2 HIGH as salience, not "the decision"; the build-vs-confirm ordering is reported as the meaning→structural sequence, not a routelister pick), Process-coupling (routes are concept-directions; no control-flow).
- **Self-assessment: PROCEED** — the onward field is enumerated and typed: the structural RBAC layer (R1) cleanly separated from the confirm/resolve decision-routes (R2/R3), the cross-finding reconciliation (R4) isolated, and the two graduations (R5 audit-gradient, R6 ABAC) named + deferred — with the recommended-resolutions preserved as routes-to-confirm, not pre-ratified.
