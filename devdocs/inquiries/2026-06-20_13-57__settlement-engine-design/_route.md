# Route Index — Settlement Engine (Onward Build-Field)

> Persistent concept-map (routelister-owned). Within-concept identities + depth-signals + timestamps only. No process/control-flow state.

## Goal anchor
the settlement-engine design (should/shouldn't + meaning gaps). Stabilized: a structurally-enforced per-jump conservation engine. Exactly-once = a per-jump unique key inserted ATOMICALLY with the payout (a duplicate → key fails → payout rolls back) + a row-lock; conservation = a locked derived query (Σreleases ≤ hold, reuse balance()); completeness = enumerated triggers (every terminal path settles) + idempotent re-click; atomicity = one DB txn; finality = one-way (DISPUTED=claw-back hook). MUST-build-now: unique-key + REFUND type (migration) + the release op + the double-entry test oracle. The OUTBOX + automated SWEEP = crypto/scale graduations (keep backend.send() abstracted; status/tx_ref already the outbox primitives). The COMMISSION model = the build-prerequisite USER decision (recommend off-the-top + configurable rate; invariant held-per-jump = net + commission holds regardless). Spine reused (record_payment + backend + per-request txn discipline); points send = no-op so the ledger row IS the settlement.

## Identity Set

| identity | route | grain | kind | engagement | Priority | own-depth | depth-signal | first-seen | last-touched |
|---|---|---|---|---|---|---|---|---|---|
| commission-model-decision | R1 | project | epistemic | PURSUE-SEED | HIGH | none | the build-prerequisite USER decision; off-top vs on-top + rate; the release math depends on it | 2026-06-20_14-13 | 2026-06-20_14-13 |
| schema-migration-key-and-refund | R2 | project | teleological | DEVELOP | HIGH | none | per-jump unique settlement key (DB rejects 2nd settle) + REFUND(+1) type in PaymentType + _SIGN | 2026-06-20_14-13 | 2026-06-20_14-13 |
| release-operation | R3 | project | teleological | DEVELOP | HIGH | none | THE core; atomic key+payout in one txn (duplicate→rollback) + row-lock + conservation-in-same-lock + COMPLETED-direct + backend.send() | 2026-06-20_14-13 | 2026-06-20_14-13 |
| funding-escrow-hold | R4 | project | teleological | DEVELOP | HIGH | `2026-06-20_01-32__project-progress-gaps-priorities` (R4/S2) | precondition (build item #2); R3 conservation ASSUMES this records the hold correctly (shared held=Σreleases identity) | 2026-06-20_14-13 | 2026-06-20_14-13 |
| trigger-wiring | R5 | project | teleological | DEVELOP | HIGH | `2026-06-20_02-05__proof-verdict-design` | VERIFIED→pay / REJECTED·FORFEITED·submission-expiry·unfilled→refund / cancel→refund-all / dispute→hold; STUB operator button at launch; real verdict replaces it later | 2026-06-20_14-13 | 2026-06-20_14-13 |
| double-entry-test-oracle | R6 | project | epistemic | TEST | HIGH | none | MUST-build-now; assert held=Σreleases + global conservation after random approve/reject/double-click/retry/crash; how you trust the scariest code | 2026-06-20_14-13 | 2026-06-20_14-13 |
| conservation-derived-query | R7 | project | teleological | DEEPEN | MED | none | hold_remaining = hold − Σreleases, reuse balance() derivation, no stored field; part of R3 | 2026-06-20_14-13 | 2026-06-20_14-13 |
| points-pilot | R8 | project | epistemic | TEST | MED | `2026-06-20_01-32__project-progress-gaps-priorities` (R8/S6) | flip SETTLEMENT_BACKEND=points; run the loop end-to-end; M1 proof-of-life (after engine+funding) | 2026-06-20_14-13 | 2026-06-20_14-13 |
| outbox-seam | R9 | project | teleological | INVESTIGATE-FRONTIER | LOW | none | crypto graduation: PENDING intent + async sender→COMPLETED+tx_ref; decouples txn-ledger from non-txn send; status/tx_ref half-built; lands with TON rail | 2026-06-20_14-13 | 2026-06-20_14-13 |
| automated-sweep | R10 | project | teleological | INVESTIGATE-FRONTIER | LOW | none | scale/robustness graduation: periodic settle of terminal-unsettled jumps + retry PENDING; safe because idempotent; cron/manual at launch | 2026-06-20_14-13 | 2026-06-20_14-13 |
| submitted-never-verified-timeout | R11 | project | epistemic | REFRAME | LOW | none | the completeness edge; auto-refund/auto-pay after N days? (auto-release killed as launch default); deferred | 2026-06-20_14-13 | 2026-06-20_14-13 |

## Excluded (carried, not dropped)
| candidate | reason | re-entry condition |
|---|---|---|
| the verdict/criterion | stubbed (operator button); proof-verdict inquiry's concern; replaces the stub later (R5) | the verdict path is built |
| the crypto send / TON rail | no-op on points; deferred; R9 is the seam | the rail is built |
| claw-back / reversal | deferred; DISPUTED is the hook (R5 holds) | a dispute system is built |

## Individuation history
- 2026-06-20_14-13 (fresh): 11 identities from the 6 discipline outputs + _branch. Lean-to-split: R1 (commission decision) split as its own route — the build-prerequisite USER decision distinct from R3 (consumes it); R6 (double-entry test) split from R3 — the TEST of correctness ≠ building it (a must-build-now itself); R9 (outbox) + R10 (sweep) kept distinct = the two deferred crypto/scale graduations. CROSS-INQUIRY depth-links: R4 → money-loop R4/S2 (funding); R5 → proof-verdict (real verdict); R8 → money-loop R8/S6 (pilot).

## Invocation log
- 2026-06-20_14-13 · mode: root/project-space (breadth) · entry: fresh · 11 identities · 6 high-priority · convergence: reached · self-assessment: PROCEED
