# Route Index — Launchable MVP: Onward Route-Field

> Persistent concept-map (routelister-owned). Records only within-concept identities + their depth-signals + timestamps. No process/control-flow state. Loaded + enriched + saved each run.

## Goal anchor
the onward route-field for executing the launchable-MVP 10-step roadmap, grounded in verified code state. The MVP = one automated loop-engine {S1·S3·S4·S5} + two operator-manual edges {S2,S9} + one before-real-money safety gate (E6); points-first (M1) validates before the flag-flip to irreversible TON (M2). Critical path S1→S3→S4→S6→S7[USER]→S9→S10.

## Identity Set

| identity | route | grain | kind | engagement | Priority | own-depth | depth-signal | first-seen | last-touched |
|---|---|---|---|---|---|---|---|---|---|
| settlement-backend-flag | R1 | project | teleological | DEVELOP | HIGH | none | mirror CLARIFIER_BACKEND selector (`config.py:77,99`); SETTLEMENT_BACKEND absent | 2026-06-19_13-42 | 2026-06-19_13-42 |
| task-funding-escrow-hold | R2 | project | teleological | DEVELOP | MED | none | light edge; ESCROW_HOLD type exists (`payment.py:14`) | 2026-06-19_13-42 | 2026-06-19_13-42 |
| operator-cockpit-verdict | R3 | project | teleological | DEVELOP | HIGH | none | THE central build; OPERATOR_USER_IDS allow-list exists (`config.py:90`); keep verdict separable from UI | 2026-06-19_13-42 | 2026-06-19_13-42 |
| exactly-once-settlement | R4 | project | teleological | DEVELOP | HIGH | none | critique-corrected: automated engine NOT manual edge; release-key + unique-constraint + row-lock; build backend-agnostic (FP1) | 2026-06-19_13-42 | 2026-06-19_13-42 |
| money-state-machine | R5 | project | teleological | DEVELOP | MED | none | reuse notifier.py; settle state authority with R3 | 2026-06-19_13-42 | 2026-06-19_13-42 |
| points-pilot | R6 | project | epistemic | TEST | HIGH | none | M1 capstone; the zero-cost validation of R4; pull minimal exactly-once test here | 2026-06-19_13-42 | 2026-06-19_13-42 |
| launch-stance-decision | R7 | project | teleological | PURSUE-SEED | HIGH | none | the ONE open USER decision; gates M2; cousin of R12; surface during M1 | 2026-06-19_13-42 | 2026-06-19_13-42 |
| wallet-linkage | R8 | project | teleological | DEVELOP | MED | none | paste-an-address lean form; prep during M1, needed by R9 | 2026-06-19_13-42 | 2026-06-19_13-42 |
| ton-rail | R9 | project | teleological | DEVELOP | HIGH | none | conditional: days-not-weeks IFF R4 backend-agnostic (FP1); tx_ref exists; send is operator-manual | 2026-06-19_13-42 | 2026-06-19_13-42 |
| trust-legal-floor | R10 | project | teleological | DEVELOP | HIGH | none | weight set by R7; ToS needs real legal; shares safeguards with R11 | 2026-06-19_13-42 | 2026-06-19_13-42 |
| before-real-money-safety-gate | R11 | project | epistemic | CONSOLIDATE | HIGH | none | E2/E5 convergence; idempotent-settlement is a concrete bar; mandatory if points skipped | 2026-06-19_13-42 | 2026-06-19_13-42 |
| skip-points-option | R12 | project | epistemic | REFRAME | MED | none | caveat-bound user-decision; ONLY with R11 + low cap + irreversibility caveat; NOT equal-safety | 2026-06-19_13-42 | 2026-06-19_13-42 |
| gateway-first-boot-harden | R13 | project | teleological | DEEPEN | MED | `2026-06-19_12-33__healthcheck-integration-harmony/` | infra prereq enabling R3; first --build boot + harden service_started→service_healthy | 2026-06-19_13-42 | 2026-06-19_13-42 |
| money-loop-integration-test | R14 | project | epistemic | TEST | LOW | none | full form deferred post-launch; minimal exactly-once slice folds into R4/R6 | 2026-06-19_13-42 | 2026-06-19_13-42 |
| graduations-automation-frontier | R15 | project | teleological | INVESTIGATE-FRONTIER | LOW | none | post-MVP; deposit-watcher→send-signer→AI-pre-screen; listed-not-entered | 2026-06-19_13-42 | 2026-06-19_13-42 |

## Excluded (carried, not dropped)
| candidate | reason | re-entry condition |
|---|---|---|
| clarifier (task-consumer LLM) | substrate / parallel polish; not on the money-loop critical path (CLARIFIER_BACKEND=off; tasks post directly) | user reopens the product-quality frontier |
| build-once-coupling (FP1) as a standalone route | a how-to-build constraint on R4 + a precondition on R9, not a distinct direction — folded into their guidance | — |

## Individuation history
- 2026-06-19_13-42 (fresh): 15 identities individuated from the inquiry's 6 discipline outputs + _branch.md. Lean-to-split applied: R14 (integration test) kept separate from R6 (points pilot) — the minimal exactly-once slice folds into R4/R6, the full automated form stays R14; R12 (skip-points) kept separate from R7 (launch-stance) — both launch-pacing decisions but distinct (R12 = skip the pilot, R7 = capped-vs-public stance). FP1 (build-once coupling) NOT split into its own route (a constraint, not a direction). 2 candidates excluded.

## Invocation log
- 2026-06-19_13-42 · mode: root/project-space (breadth) · entry: fresh · 15 identities · 8 high-priority · convergence: reached · self-assessment: PROCEED
