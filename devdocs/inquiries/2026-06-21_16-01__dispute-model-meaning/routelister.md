# Routelister — Dispute model (R6) meaning — onward route-field

## User Input

> territory: this inquiry's artifacts (_branch.md + the six discipline outputs). goal: turn the settled dispute MEANING model into onward directions — the decisions to confirm, the deferred build (when revived), and the cross-finding reconciliation; the dispute BUILD stays deferred (no disputes at points-scale), so the field is mostly confirm/reconcile/seed, not build-now. Concluded model (post-critique): a dispute = a JUMP-attached CLAIM of wrong-outcome + a requested money correction, ROUTED by the money-state into DEFLECT (held → a re-verdict reusing release_jump/close_out, no Dispute object) vs REVERSE (paid → a compensating dispute_id event = the settled DISPUTE pair + system-User). FAULT = three-outcome: REJECT | SYSTEM-absorbs (default; jumper keeps wrongly-paid; verdict-quality → a solvency input) | CLAW-jumper-CAPPED (fraud; no debt). Cells REGIME-CONDITIONED. auto_release = the LEVER (bool/manual-hold built; a TIMED window is a graduation). 1 settlement + N dispute events; solvency surfaced-not-floored. [Preserved decisions + deferred build + relations in the invocation.] Save routelister.md + _route.md (fresh).

- **Mode:** root / project-space (breadth) · **Entry point:** fresh (no prior `_route.md`).
- **Goal (received):** turn the settled dispute meaning into onward directions — confirm the policy leaves, reconcile across findings, seed the deferred build.

---

## Map Header

- **Identities enumerated:** 8 · **High-priority:** 2 (R1, R2)
- **Field shape:** 4 epistemic (confirm/reconcile/reframe the settled meaning) · 4 teleological (the deferred build + graduations). The field is mostly **confirm + reconcile** (the meaning is the deliverable; the build is deferred) — only R3 (the DEFLECT re-verdict) is near-buildable now.

## Route Index

| # | Direction | grain | kind | engage | Prio |
|---|---|---|---|---|---|
| R1 | Confirm the preserved policy decisions with the user | project | epistemic | TEST | HIGH |
| R2 | Reconcile the meaning back into the structural dispute design | project | epistemic | CONSOLIDATE | HIGH |
| R3 | Build the DEFLECT re-verdict capability (re-rule a held jump) | project | teleological | DEVELOP | MED |
| R4 | Build the REVERSE 4-tuple (the deferred dispute surface) | project | teleological | DEVELOP | LOW |
| R5 | Develop the timed dispute-WINDOW graduation | project | teleological | PURSUE-SEED | LOW |
| R6 | Seed the party-initiated dispute-INTAKE (claim record) | project | teleological | PURSUE-SEED | LOW |
| R7 | Reconcile the dashboard-meaning G2 + the meaning routelister R6 | project | epistemic | CONSOLIDATE | MED |
| R8 | Reframe verdict-quality→solvency as a monitoring feedback loop | project | epistemic | REFRAME | LOW |

---

## Per-route records

### R1 — Confirm the preserved policy decisions with the user
- grain: project · kind: epistemic · engage: **TEST** · Priority: **HIGH** · Confidence: **HIGH**
- **Movement:** get the user's call on the 5 preserved leaves — **who-opens** (operator-only at launch vs party-initiated; party-initiated reintroduces a claim-intake record even for held disputes); the **dispute window** (manual-hold now vs a timed-window graduation); **full-vs-partial** amount (full at launch); **cap-vs-debt** for the empty jumper (cap at launch); the **insolvency floor** (surface vs hard floor).
- **WHY:** the loop RESOLVED each toward a launch-lean but PRESERVED them as genuine policy choices; the user should ratify the leans before the (deferred) build consumes them.
- **Guidance (compact):** each leaf has a clean default (the finding states the lean); present as a confirmation surface. The sharpest is the fault-default (system-absorbs-by-default) — confirm the platform is willing to eat verdict errors (the cost of owning the verdict). (bc the deferred build inherits these.)

### R2 — Reconcile the meaning back into the structural dispute design
- grain: project · kind: epistemic · engage: **CONSOLIDATE** · Priority: **HIGH** · Confidence: **HIGH**
- **Movement:** feed this meaning BACK into the structural-surface finding's dispute design (`devdocs/inquiries/2026-06-21_11-49__admin-dashboard-structural-surface/finding.md`): the dispute is **jump-attached** (key the `Dispute` by `jump_id`-ref, not task); the loss-bearer×beneficiary grid is **regime-conditioned** (not a free grid) with **system-absorbs as the default** and a **REJECT** (no-money-moves) outcome the grid didn't have; the cells cap-at-balance for the empty jumper.
- **WHY:** the structural finding settled the REVERSE *mechanics* but predates this *concept*; the critique's reconciliation flag — the structural grid should reflect the three-outcome fault model + regime-conditioning + jump-attachment so the deferred build implements the right shape.
- **Guidance (compact):** an addendum on the structural-surface finding (like the meaning-finding update), not a rewrite — the mechanics hold; the loss-allocation semantics sharpen. (bc the build follows the structural finding.)

### R3 — Build the DEFLECT re-verdict capability (re-rule a held jump)
- grain: project · kind: teleological · engage: **DEVELOP** · Priority: **MED** · Confidence: **MED**
- **Movement:** a small `re_rule` capability — let the operator change a verdict on a HELD jump (verified→refund-launcher, rejected→pay-jumper) before release, reusing `release_jump`/`close_out`. NO `Dispute` object, no `DISPUTE_*` types.
- **WHY:** the cheap half of the model is **near-buildable now** (auto_release is built; this reuses the engine) AND has standalone value beyond disputes — operator error-correction on held jumps ("I mis-ruled; fix it before the money leaves"). It's the DEFLECT regime made real.
  - Meaning-gaps: is-it-wanted-now — mid — there are no disputes yet, but held-jump error-correction is independently useful; gated by the user's appetite + whether held jumps exist in practice (needs auto_release=false tasks).

### R4 — Build the REVERSE 4-tuple (the deferred dispute surface)
- grain: project · kind: teleological · engage: **DEVELOP** · Priority: **LOW** (deferred) · Confidence: **MED**
- **Movement:** the REVERSE regime's surface — the `Dispute` entity + `DISPUTE_*` types + `Payment.dispute_id` + the system-User + the operator resolve-action implementing the three-outcome decision (reject | system-absorbs | claw-jumper-capped). The mechanics are structurally designed (2026-06-21_11-49); this adds the meaning-correct surface.
- **WHY:** "reverse a paid dispute" has no surface; DEFERRED — no disputes at points-scale; revive when real money / a first dispute is imminent.
  - Meaning-gaps: three-outcome-resolve — mid — the resolve action gates on reject-vs-valid first, THEN loss-bearer; build it as that two-step, not a flat grid. · jump-attachment — low — key by the jump.

### R5 — Develop the timed dispute-WINDOW graduation
- grain: project · kind: teleological · engage: **PURSUE-SEED** · Priority: **LOW** · Confidence: **LOW**
- **Movement:** a TIMED dispute window — auto-release a held payout after a configurable dispute period (a duration + a scheduler), on top of the built `auto_release` bool. Turns the manual-hold lever into a chargeback-style automatic window.
- **WHY:** the chargeback-window prior-art; DEFERRED — the bool gives manual hold now; the timed window needs a duration + scheduler (NOT the existing flag). Revive with real money (where a standard dispute window matters).

### R6 — Seed the party-initiated dispute-INTAKE (claim record)
- grain: project · kind: teleological · engage: **PURSUE-SEED** · Priority: **LOW** · Confidence: **LOW**
- **Movement:** if disputes become party-initiated (a launcher/jumper FILES a claim, not the operator), a claim-intake record is needed — even for held disputes (the critique's C4 caveat) — plus a who-opens policy + evidence/SLA.
- **WHY:** the who-opens leaf's graduation; DEFERRED — operator-only at launch needs no intake object (audit covers it). Revive when parties self-serve.

### R7 — Reconcile the dashboard-meaning G2 + the meaning routelister R6
- grain: project · kind: epistemic · engage: **CONSOLIDATE** · Priority: **MED** · Confidence: **HIGH**
- **Movement:** mark the dashboard meaning-finding's G2 (dispute loss-bearer + lifecycle) and its routelister R6 ("develop the dispute model G2") as now RESOLVED by this finding — the loss-bearer is the three-outcome fault model; the lifecycle is the side-object-on-the-jump.
- **WHY:** this inquiry IS the meaning-finding's R6; closing the loop keeps the route-fields consistent (like the prior meaning-routelister updates).
- **Guidance (compact):** a per-record marker on the meaning routelister's R6 + the dashboard finding's G2. (bc those route-fields point here.)

### R8 — Reframe verdict-quality→solvency as a monitoring feedback loop
- grain: project · kind: epistemic · engage: **REFRAME** · Priority: **LOW** · Confidence: **MED**
- **Movement:** adopt the framing "system-absorbed verdict errors drain the reserve, so the solvency view PRICES verdict quality" — a healthy feedback loop the operator should watch (a rising dispute-absorption = a verdict-quality signal).
- **WHY:** the critique surfaced it; it connects the dispute model to the built solvency reads (a forward monitoring concept, not a build). DEFERRED with the audit/solvency monitoring.

---

## Excluded (candidates considered, not routed — with reasons)

- **"Build the dispute NOW."** Excluded as a now route — the dispute BUILD is deferred (no disputes at points-scale; the user scoped this to the MEANING). The deferred build is R3 (the cheap DEFLECT half, near-buildable) / R4 (the REVERSE surface, revival-gated), not a now-action.
- **"Re-open the dispute MECHANICS or the model's essence/regimes."** Excluded — settled (this finding + the structural-surface finding). Engaging advances nothing.
- **"Build a debt / negative-balance ledger concept (allow-debt)."** Excluded as a now route — cap-at-balance was chosen at launch; allow-debt is a deferred graduation living inside R4/R6, not its own route now (it needs a new ledger primitive for a case that can't occur yet).
- **"The money-loop / settlement engine internals."** Excluded — out of territory: built + done. This inquiry only sits the dispute concept ON the engine; it doesn't modify it.

---

## Telemetry

- Mode: root / project-space (breadth) · entry: fresh.
- Identities enumerated: 8 · teleological: 4 · epistemic: 4 (R1 TEST, R2/R7 CONSOLIDATE, R8 REFRAME) · high-priority: 2 (R1/R2).
- Individuations: R1 (confirm-policy-leaves) kept SEPARATE from R2 (reconcile-into-structural) — different epistemic targets (the user's ratification vs cross-finding propagation). R3 (DEFLECT build) split from R4 (REVERSE build) — different buildability (R3 near-now/reuses built code; R4 revival-gated) + the model's two-regime split makes them genuinely different. R7 (reconcile the dashboard G2) split from R2 (reconcile the structural design) — different target findings.
- Uncertain individuations: R3 (the DEFLECT re-verdict) could be seen as part of the auto_release/release work rather than the dispute model; kept here as the dispute model's cheap regime made real, flagged as the one near-buildable route.
- Stale entries: none (fresh index).
- Convergence: swept at identity resolution; a second sweep yielded no new identities.
- Frontier flags: none (the deferred build is routed as R3/R4; the graduations as R5/R6 — not dumped).
- Failure modes checked: Over-merge (avoided — confirm/reconcile/build split; DEFLECT/REVERSE builds split); Wrong-grain (identities, not manifestations); Goal-loss (every route biased to "what to do with the settled meaning, mostly confirm/reconcile"); Selection-creep (NO winner chosen — R1/R2 HIGH as salience, not "the decision"; build-deferral reported as the model's own stance); Process-coupling (routes are concept-directions; no control-flow).
- **Self-assessment: PROCEED** — the onward field is enumerated + typed: the confirm/reconcile epistemic routes (R1/R2/R7) cleanly separated from the deferred build (R3 near-now / R4 revival-gated) and the graduations (R5/R6/R8), with the build-deferral preserved as the model's stance, not a routelister pick.
