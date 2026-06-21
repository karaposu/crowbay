# Routelister — Admin Dashboard (meaning layer) — onward route-field

## User Input

> territory: this inquiry's artifacts (_branch.md + the six discipline outputs). goal: produce the MEANING-LAYER model of the Crowdjump admin dashboard (the **Operator's Seat**; NOW two-faces+three-money-authorities+attribute-extraction / FORWARD audit-face+maker-checker+exception-reviewer; anti-god-mode invariant protects the ledger algebra) and **enumerate what to DO next with that meaning** — the next inquiries (structural / process), the four preserved user-decisions (G1 release-wiring · G2 dispute loss-bearer+lifecycle · G3 wallet derived-vs-entity, G2≡G3 coupled · E1 lifespan), and what to build first. Save routelister.md + the persistent _route.md (fresh).

- **Mode:** root / project-space (breadth) · **Entry point:** fresh (no prior `_route.md`).
- **Goal (received):** turn the concluded meaning into onward directions — resolve the opens, open the next layers, build the no-blocker parts first.

---

## Update (2026-06-21 — engagement status: builds shipped + roles inquiry + resolved decisions)

Since this route-field was enumerated, the build-first routes shipped, the structural inquiry ran (twice), the four user-decisions were answered, and a roles inquiry split the single `operator` tier. Status of the dashboard-logic-relevant routes:

| route | status | what resolved / shipped it |
|---|---|---|
| **R1** — State-of-the-World (read-only) | **BUILT** | `src/services/admin.py` + `routers/admin.py` — `GET /admin/overview` (money-positions + **solvency** + busyness) + `/admin/users` (derived aggregates); pure reads. The flagged solvency meaning-gap was added. |
| **R2** — Worklist (existing authorities) | **BUILT (verdict + extraction)** | `/admin/worklist/verdicts` (+ a recording-review stream so the operator can watch the proof) + `/admin/worklist/extractions` (+ a per-user drill-down). The **payment-release** queue stays deferred (gated by R5/G1's `auto_release`, not yet built). |
| **R3** — structural-layer inquiry | **DONE ×2** | the narrow `devdocs/inquiries/2026-06-21_02-11__admin-dashboard-structural/` (4 schema-deltas: `auto_release`, `Dispute`, the balanced DISPUTE pair + `Payment.dispute_id`, the reserved system User) AND the deeper, role-aware, code-grounded `devdocs/inquiries/2026-06-21_11-49__admin-dashboard-structural-surface/finding.md` (the seat = a gate-CAPABILITY; the role-gate seam; the `_SIGN`-landmine + dispute-hold-model corrections) |
| **R5** — G1 release-wiring | **BUILT** | per-task `Task.auto_release` + the `verdict.rule_jump` branch + `release_jump` + the `/admin/worklist/releases` queue (the R2-deferred payment-release queue). Default = auto-release; the flag opts into holding. |
| **R6** — G2 dispute model | **MEANING DEVELOPED** (build deferred) | the dispute MEANING is now fully resolved in `devdocs/inquiries/2026-06-21_16-01__dispute-model-meaning/finding.md` — a jump-attached CLAIM routed by money-state into DEFLECT (held → a re-verdict) vs REVERSE (paid → the compensating transfer); the fault model is three-outcome (reject / system-absorbs-default / claw-jumper-capped). The original "operator-directed transfer" = the REVERSE surface only. Build deferred (no disputes at points-scale). |
| **R7** — G3 system-wallet | **BUILT → a real account** | a reserved **system User** (`is_system`) that HOLDS the commission reserve: commission is now a balanced transfer (Jumper `COMMISSION` −1 + system `COMMISSION_CREDIT` +1), so the solvency reserve is a real account balance (== the derived reserve — a built-in cross-check), not a derived Σ COMMISSION. Also realizes the structural finding's `_SIGN`-totality guard. |
| **R8** — attribute-extraction as a 4th non-money act | **BUILT + RECONCILED** | shipped as the metadata-only extraction drill-down (`/admin/worklist/extractions/{user_id}`); the structural-surface finding confirms it as the **moderator's** WORK act, outside the money invariant (KYC bytes withheld — PII-tier open) |
| **R9** — confirm meaning + E1 | **E1 CONFIRMED → permanent** | the role model treats admin/operator/moderator as enduring staff roles |

**The role model also engaged the two Excluded items** (below): the roles inquiry (`devdocs/inquiries/2026-06-21_10-40__administrative-roles/finding.md`) **addressed** both "redefine OPERATOR_USER_IDS as a real role system" and "the maker-checker separation." The single flat `operator` tier now splits into a **money-sensitivity diamond** (admin PLATFORM / operator MONEY · moderator WORK as disjoint siblings / member), and the operator/moderator split **realizes** maker-checker. Net dashboard-logic effect: this finding's authorities re-home — **verify + extract → moderator; release + reverse + edit-task → operator; see/add-money → admin** — and the Worklist queues become role-scoped (verdict/extraction = moderator's; release/dispute = operator's; faucet/total-money = admin's).

**Still open / next:** the Worklist is now complete for the built authorities — verdict, extraction, **and payment-release** (R5/G1 shipped, incl. the `/admin/worklist/releases` queue). The `_SIGN`-totality guard shipped with R7. What remains designed-but-deferred: the **dispute** action surface (R6 — its MEANING is now fully developed; the BUILD is deferred until disputes / real money) and the **moderator-admission** surface. The **role-gate seam** (the structural-surface finding's NOW-spine: `require_role` + the action→role table + re-homing the built reads to roles) is designed and ship-ready, not yet built. R4 (process layer) and R10 (audit reframe) remain forward — the structural-surface finding named `GET /admin/audit` as a forward seam, and the roles inquiry added the **audit-gradient** principle (power ⇒ logging; admin = break-glass) it should weight.

---

## Map Header

- **Identities enumerated:** 10 · **High-priority:** 3 (R1, R2, R5)
- **Field shape:** 7 teleological (advance toward a built dashboard) · 3 epistemic (sharpen the meaning the build rests on). The "build-first" cluster (R1+R2) is unblocked NOW; the money-mutation cluster (R5/R6/R7) is gated by user-decisions.

## Route Index

| # | Direction | grain | kind | engage | Prio |
|---|---|---|---|---|---|
| R1 | Build the State-of-the-World (read-only oversight) | project | teleological | DEVELOP | HIGH |
| R2 | Build the Worklist for the EXISTING authorities (verdict + attribute queues) | project | teleological | DEVELOP | HIGH |
| R3 | Open the STRUCTURAL-layer inquiry (what the seat exposes) | project | teleological | INVESTIGATE-FRONTIER | MED |
| R4 | Open the PROCESS-layer inquiry (operator workflows + build order) | project | teleological | INVESTIGATE-FRONTIER | MED |
| R5 | Resolve G1 — release-wiring (auto-release vs a separate release gate) | project | teleological | PURSUE-SEED | HIGH |
| R6 | Develop the dispute model (G2 — object + lifecycle + loss-bearer) | project | teleological | DEVELOP | MED |
| R7 | Develop the system-wallet model (G3 — derived aggregate vs real account) | project | teleological | DEVELOP | MED |
| R8 | Seat attribute-extraction as a 4th NON-money act | project | epistemic | REFINE | MED |
| R9 | Confirm the meaning + E1 lifespan with the user | project | epistemic | TEST | MED |
| R10 | Reframe the existing audit log as the evidence/undo substrate | project | epistemic | REFRAME | LOW |

---

## Per-route records

### R1 — Build the State-of-the-World (read-only oversight) FIRST
- **[Update (2026-06-21): BUILT — `src/services/admin.py` + `routers/admin.py` ship the overview (money-positions + **solvency** + busyness) + user aggregates as pure derived reads. The flagged solvency meaning-gap was added (assets vs liabilities → "can the platform cover what it owes"). Uncommitted on the `money-loop` branch.]**
- grain: project-space · kind: teleological · engagement-type: **DEVELOP** · Priority: **HIGH** · Confidence: **HIGH**
- **Movement:** build the oversight face — users+earnings+task-counts, busyness, money-positions — as derived projections.
- **WHY:** the critique's NOW-half + decomposition's State-of-the-World face; it has **zero open decisions** (pure reads over the existing append-only ledger — B1) and serves the user's explicitly-named visibility ("see users / how much they made / how busy / wallet holdings").
- **Guidance (full):** start from the projections that already have all their inputs (Σ PAYOUT−COMMISSION per user; Σ ESCROW_HOLD−draws = escrow pool; Σ COMMISSION = revenue). · This is the literal answer to "what to build first."
  - Meaning-gaps: solvency framing (liabilities vs assets) — mid — the oversight's real question is "is the platform solvent," not raw balances; name it before building the wallet view.

### R2 — Build the Worklist for the EXISTING authorities (proof-verdict + attribute-extraction queues)
- **[Update (2026-06-21): BUILT (verdict + extraction) — `/admin/worklist/verdicts` (now carrying the proof ref + a `/{jump_id}/recording` stream so the operator can actually watch the recording it rules on) + `/admin/worklist/extractions` (+ a per-user `/{user_id}` drill-down, metadata-only). The **payment-release** queue is the one part still deferred — it waits on R5/G1's `auto_release`. Uncommitted on `money-loop`.]**
- grain: project-space · kind: teleological · engagement-type: **DEVELOP** · Priority: **HIGH** · Confidence: **HIGH**
- **Movement:** surface the already-built operator acts (verdict on SUBMITTED jumps; R3 attribute-extraction) as worklist queues.
- **WHY:** the authorities exist *headless* today (A2/A3/A4) — giving them a queue is buildable now and is the user's core ask ("approving proof videos / extracting attribute info"). The **payment-release** queue is the one part that waits (gated by R5/G1).
- **Guidance (compact):** the verdict + attribute queues are unblocked; hold the payment-release queue until G1 resolves. (bc release-wiring decides whether release is a separate queued act at all.)

### R3 — Open the STRUCTURAL-layer inquiry (what the seat exposes)
- **[Update (2026-06-21): DONE ×2 — the narrow `2026-06-21_02-11__admin-dashboard-structural/` (4 money-mutation schema-deltas) AND the deeper, role-aware, code-grounded `2026-06-21_11-49__admin-dashboard-structural-surface/` (the seat = a gate-CAPABILITY; the single role-gate seam; the `_SIGN`-landmine + dispute-hold-model corrections). The NOW/FORWARD split was carried in as planned.]**
- grain: project-space · kind: teleological · engagement-type: **INVESTIGATE-FRONTIER** · Priority: **MED** · Confidence: **MED**
- **Movement:** the next sequential layer per `_branch.md`'s Layer Commitment plan — the dashboard's schema/views/endpoints/the seat's surface.
- **WHY:** the meaning is now fixed (a stable referent exists); the Layer Commitment explicitly sequenced Meaning → **Structural** → Process. The NOW/FORWARD split + the 4 authorities + the 2-3 faces are the structural inputs.
- **Guidance (compact):** carry the NOW/FORWARD split in — design the NOW surface; leave seams (not builds) for the FORWARD graduations (audit-face, maker-checker).

### R4 — Open the PROCESS-layer inquiry (operator workflows + build order)
- grain: project-space · kind: teleological · engagement-type: **INVESTIGATE-FRONTIER** · Priority: **MED** · Confidence: **LOW**
- **Movement:** the operator's step-by-step workflows + the build sequence — the third layer.
- **WHY:** explicitly deferred by the Layer Commitment (Meaning → Structural → **Process**); downstream of R3.
- **Guidance (compact):** wait for R3; the workflows presuppose the exposed surface.

### R5 — Resolve G1: release-wiring (the first user-decision)
- **[Update (2026-06-21): BUILT — per-task `Task.auto_release` (default auto; the flag opts into holding) + the `verdict.rule_jump` branch + `release_jump` + the `/admin/worklist/releases` queue (the R2-deferred payment-release queue). Uncommitted on `money-loop`.]**
- grain: project-space · kind: teleological · engagement-type: **PURSUE-SEED** · Priority: **HIGH** · Confidence: **MED**
- **Movement:** decide whether the verdict auto-releases payment, or whether release is a separate operator gate (the treasury authority).
- **WHY:** a preserved user-decision that gates R2's payment-release queue AND sets R6's dispute difficulty (held-but-unreleased money is trivially reversible; released money is the hard clawback). The meaning is settled (verify ≠ release = two authorities); the WIRING is the user's.
- **Guidance (compact):** this is the highest-leverage open — it's small, it unblocks the payment worklist, and it aligns with the already-decided "explicit-approve at launch / drop auto-release" stance. (bc resolving it early makes R2 and R6 concrete.)

### R6 — Develop the dispute model (G2)
- **[Update (2026-06-21): MEANING DEVELOPED (build deferred) — a full meaning-layer inquiry (`devdocs/inquiries/2026-06-21_16-01__dispute-model-meaning/finding.md`) resolved the dispute CONCEPT: a jump-attached CLAIM routed by money-state into DEFLECT (held → a re-verdict reusing release_jump/close_out) vs REVERSE (paid → the compensating DISPUTE pair + the system account); the loss model is three-outcome (reject / system-absorbs-default / claw-jumper-capped). "Operator-directed transfer" was only the REVERSE surface. BUILD deferred (no disputes at points-scale).]**
- grain: project-space · kind: teleological · engagement-type: **DEVELOP** · Priority: **MED** · Confidence: **LOW**
- **Movement:** the dispute as a first-class object — lifecycle (who opens, window, states) + the loss-bearer (Jumper-clawback vs platform-absorbs).
- **WHY:** "give back the money on dispute" has no model today; the meaning is fixed (reversal = a compensating event, never an edit) but the lifecycle + loss-bearer are user-decisions. Forward-leaning (no disputes at points-scale yet).
  - Meaning-gaps: loss-bearer — high — platform-absorbs *requires* a real platform account (couples to R7); Jumper-clawback against a withdrawn balance needs a debt/negative-balance meaning the ledger lacks. · clawback-as-compensating-event — mid — reuse the exactly-once engine's REFUND/close_out primitives (build-hint).

### R7 — Develop the system-wallet model (G3)
- **[Update (2026-06-21): BUILT → a real account — a reserved **system User** (`is_system`) holds the commission reserve via a balanced transfer (Jumper `COMMISSION` −1 + system `COMMISSION_CREDIT` +1), so the solvency reserve is a real account balance (== the derived reserve, a built-in cross-check), not a derived Σ COMMISSION. Gives R6's "system absorbs" its real debit counterparty + ships the `_SIGN`-totality guard. Uncommitted on `money-loop`.]**
- grain: project-space · kind: teleological · engagement-type: **DEVELOP** · Priority: **MED** · Confidence: **LOW**
- **Movement:** decide whether a "system wallet" is a derived named aggregate (escrow/revenue/float) or a real first-class platform-account entity; resolve "why plural."
- **WHY:** no platform account exists; for POINTS oversight a derived aggregate suffices, but platform-absorbed disputes (R6) + future crypto reconciliation need a real account. **Coupled to R6** — these resolve together (decide R7 first: does a real account exist? → then R6's loss-bearer options open).
  - Meaning-gaps: real-account-vs-derived — high — gates R6's platform-absorbs option and crypto reconciliation; the choice is coin/feature-dependent.

### R8 — Seat attribute-extraction as a 4th NON-money act
- **[Update (2026-06-21): BUILT + RECONCILED — shipped as the metadata-only extraction drill-down (`/admin/worklist/extractions/{user_id}`, listing the user's uploaded proofs — no KYC bytes). The structural-surface finding (2026-06-21_11-49) confirms extraction as the **moderator's** WORK act, outside the anti-god-mode money invariant; serving the encrypted KYC bytes is withheld pending the still-open PII-tier decision.]**
- grain: project-space · kind: epistemic · engagement-type: **REFINE** · Priority: **MED** · Confidence: **MED**
- **Movement:** sharpen the taxonomy so attribute-extraction (a data-capture authority, not money-movement) is a first-class 4th act, not forced into the "three money authorities" frame.
- **WHY:** the critique's flagged gap — the "three authorities" framing under-serves the attribute-extraction the user named as "extremely important." Refining it now keeps R3 (structural) from mis-modeling it.
- **Guidance (compact):** it shares the Worklist face + the audit trail, but routes to VerificationData, not the ledger — so it's outside the anti-god-mode money invariant.

### R9 — Confirm the meaning + E1 lifespan with the user
- **[Update (2026-06-21): E1 CONFIRMED → permanent — the role model treats admin/operator/moderator as enduring staff roles (not a throwaway ≤250 tool). The rest of the model held through the structural + roles inquiries.]**
- grain: project-space · kind: epistemic · engagement-type: **TEST** · Priority: **MED** · Confidence: **HIGH**
- **Movement:** validate the concluded model against the user's intent — does "Operator's Seat / NOW→FORWARD / enduring-authority-seat" match what they meant, and is E1 (permanent seat vs ≤250 scaffold) confirmed?
- **WHY:** the loop *resolved* E1 toward enduring-authority and *preserved* it as a user-decision; the finding presents the model and the four opens for the user to confirm before the structural layer consumes the framing.
- **Guidance (compact):** present the NOW/FORWARD split + the four opens (R5/R6/R7 + E1) as the confirmation surface.

### R10 — Reframe the existing audit log as the evidence/undo substrate
- grain: project-space · kind: epistemic · engagement-type: **REFRAME** · Priority: **LOW** · Confidence: **MED**
- **Movement:** adopt the framing "the existing `audit.record` stream IS the dashboard's evidence/undo view" — the present, right-sized form of the FORWARD accountability face.
- **WHY:** critique demoted the audit-trail from co-equal-face to forward; but it's grounded (audit events already emit on operator actions) and serves disputes (R6's evidence) + the founder's own oversight now. A reframe, not a build.

---

## Excluded (candidates considered, not routed — with reasons)

- **"Redefine OPERATOR_USER_IDS as a real admin/role system (G5)."** Excluded as a top route now — it's a *structural*-layer sub-concern (folds into R3); at the meaning layer it advances nothing the model hasn't already located (the operator is a flagged user, sufficient for solo cold-start). **[Update: now ADDRESSED — the roles inquiry (`2026-06-21_10-40__administrative-roles/`) defines the admin/operator/moderator/member model at the meaning layer; the RBAC *build* is its deferred structural sub-part. The exclusion-reason held at the time — it took its own inquiry, not a route off this map.]**
- **"Build the maker-checker 2-operator separation."** Excluded — premature (solo founder); it's the FORWARD/scaled form already carried as a note inside R5. Engaging it now sharpens nothing. **[Update: now ADDRESSED as a *principle* — the operator/moderator split realizes maker-checker; the runtime *enforcement* (per-task verify≠release) stays deferred to first-hire, so the "don't build it at solo scale" judgment still holds.]**
- **"The money-loop next steps (proof→verdict integration, dispute path, points pilot, TON rail)."** Excluded — out of territory: that is a *different inquiry's* route-field (the money loop), not this dashboard-meaning inquiry's onward field. (R6/R7 touch disputes only as the dashboard's dispute-MEANING, not the money-loop build.)

---

## Telemetry

- Mode: root / project-space (breadth) · entry: fresh.
- Identities enumerated: 10 · teleological: 7 · epistemic: 3 · high-priority: 3 (R1, R2, R5).
- Individuations: G2≡G3 kept as TWO routes (R6/R7) with the coupling carried as within-route WHY/meaning-gaps (lean-to-split; not collapsed) — over-merging would have hidden the wallet-entity decision. attribute-extraction split out as R8 (the critique flag) rather than merged into the verdict route.
- Uncertain individuations: R6/R7 coupling (could be one "dispute-money-model" identity at a coarser goal; kept split — recoverable).
- Stale entries: none (fresh).
- Convergence: swept at identity resolution; a second sweep yielded no new identities.
- Frontier flags: none (the structural/process layers are routed as R3/R4, not dumped).
- Failure modes checked: Over-merge (avoided — G2/G3 split, attribute-extraction split), Wrong-grain (identities not manifestations), Goal-loss (every route biased to "turn the meaning into next action"), Selection-creep (NO winner chosen — Priorities are attributive; R1/R5 marked HIGH as salience, not as "the decision"), Process-coupling (routes are concept-directions; no terminate/widen/merge control-flow).
- **Self-assessment: PROCEED** — the onward field is enumerated and typed; the build-first cluster (R1/R2) is cleanly separated from the user-decision-gated cluster (R5/R6/R7) and the next-layer inquiries (R3/R4), with the genuine decisions preserved as routes-to-pursue, not pre-decided.
