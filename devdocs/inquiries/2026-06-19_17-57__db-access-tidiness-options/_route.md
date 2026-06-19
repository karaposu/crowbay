# Route Index — DB-Access Tidiness: Onward Route-Field

> Persistent concept-map (routelister-owned). Within-concept identities + depth-signals + timestamps only. No process/control-flow state. Loaded + enriched + saved each run.

## Goal anchor
act on the DB-access-tidiness conclusion: the design is GOOD (session-per-request UoW, ORM=Data-Mapper) — KEEP it. 3 payoff-ranked improvements each with a cheap scan-test guard; FLOOR (do-now) = observability + transaction-discipline + the guards; CEILING (grow) = the module-repo (ledger.py template). Enforce-don't-adopt.

## Identity Set

| identity | route | grain | kind | engagement | Priority | own-depth | depth-signal | first-seen | last-touched |
|---|---|---|---|---|---|---|---|---|---|
| query-observability | R1 | project | teleological | DEVELOP | HIGH | none | do FIRST (SRE-correct); `before_cursor_execute` listener + query-count test on `conftest`; `engine.py` echo=False today | 2026-06-19_18-16 | 2026-06-19_18-16 |
| transaction-discipline | R2 | project | teleological | DEVELOP | HIGH | none | fix `phone.py:106` self-commit; services-never-commit + `unit_of_work()` for scripts/bot; keep LIGHT | 2026-06-19_18-16 | 2026-06-19_18-16 |
| scan-test-enforcement-guards | R3 | project | teleological | DEEPEN | HIGH | `test_clarifier_contracts.py::test_code_literal_scan_advisory` | the 4th move; COPY the existing rglob+warn pattern; advisory-first; scan-test NOT ruff lint | 2026-06-19_18-16 | 2026-06-19_18-16 |
| module-repo-centralization | R4 | project | teleological | DEVELOP | MED | none | CEILING/grow; generalize `ledger.py` per-aggregate, money-first; DIRECTION not mandate/rewrite (critique E2 REFINE); move router-inline queries in | 2026-06-19_18-16 | 2026-06-19_18-16 |
| keep-vs-grow-framing | R5 | project | epistemic | REFRAME | MED | none | the stance: design is GOOD, improvements compound; resist class-repos/CQRS/UoW-framework (SQLAlchemy-redundant) | 2026-06-19_18-16 | 2026-06-19_18-16 |
| query-duplication-census | R6 | project | epistemic | DIAGNOSE | LOW | none | precursor to R4; enumerate repeated inline lookups (B3 asserted, not censused) | 2026-06-19_18-16 | 2026-06-19_18-16 |
| guarded-money-mutation-path | R7 | project | teleological | INVESTIGATE-FRONTIER | LOW | `2026-06-19_13-19__launchable-mvp-next-10-steps` step 4 | innovation E7 DEFERRED; belongs to settlement (the money loop), NOT general data-access; listed-not-entered | 2026-06-19_18-16 | 2026-06-19_18-16 |

## Excluded (carried, not dropped)
| candidate | reason | re-entry condition |
|---|---|---|
| class-repos app-wide / CQRS / UoW-framework | over-engineering region; SQLAlchemy already provides UoW+Data-Mapper; violates not-repo-only + not-a-rewrite; a UoW-framework would REDUCE robustness | the app outgrows sync SQLAlchemy (not an MVP concern) |

## Individuation history
- 2026-06-19_18-16 (fresh): 7 identities individuated from the inquiry's 6 discipline outputs + _branch.md. Lean-to-split applied: R3 (enforcement) kept separate from R2 (transaction-discipline) — enforcement is the cross-cutting durability layer, transaction-discipline is one thing it guards; R6 (census) kept separate from R4 (centralization) — the census is the targeting input, centralization is the build; R5 (keep-stance) kept as an epistemic REFRAME route (resist-over-engineering is an active direction) despite being verdict-adjacent. 1 candidate excluded (the over-engineering region).

## Invocation log
- 2026-06-19_18-16 · mode: root/project-space (breadth) · entry: fresh · 7 identities · 3 high-priority (the floor) · convergence: reached · self-assessment: PROCEED
