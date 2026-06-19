# Routelister — DB-Access Tidiness: Onward Route-Field

## User Input

territory: `/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_17-57__db-access-tidiness-options/` (this inquiry's artifacts — _branch.md + the six discipline outputs). goal: "the onward route-field for acting on the DB-access-tidiness conclusion — the design is GOOD (keep it); 3 payoff-ranked improvements each paired with a cheap scan-test guard, with a FLOOR (do-now) and a CEILING (grow-over-time): observability / transaction-discipline / centralization; the 4th move is ENFORCEMENT (scan-test guards copying `test_code_literal_scan_advisory`); enforce-don't-adopt. Serve: what-to-do-first + cheap-guardrails + keep-vs-grow."

---

## Map Header

- **Run mode:** root / project-space (breadth) · **Entry:** fresh
- **Identities enumerated:** 7 routes · **Excluded:** 1
- **High-priority:** 3 (the FLOOR — R1 observability, R2 transaction-discipline, R3 the scan-test guards)
- **At-a-glance:** the design is GOOD — do NOT restructure. The **floor (do now)** is R1+R2+R3 (all cheap); the **ceiling (grow over time)** is R4 (the module-repo, money-first). **Do observability (R1) FIRST** (SRE-correct: instrument before you change anything).

---

## Route Index

| # | Direction | grain | kind | engagement | Priority | Tier |
|---|---|---|---|---|---|---|
| R1 | query observability (SQL log + query-count test) | project | teleological | DEVELOP | **HIGH** | FLOOR · do first |
| R2 | transaction-discipline (fix phone.py + services-never-commit) | project | teleological | DEVELOP | **HIGH** | FLOOR |
| R3 | the scan-test enforcement guards | project | teleological | DEEPEN | **HIGH** | FLOOR · the 4th move |
| R4 | module-repository centralization (generalize ledger.py) | project | teleological | DEVELOP | MED | CEILING · grow |
| R5 | the keep-vs-grow framing (resist over-engineering) | project | epistemic | REFRAME | MED | the stance |
| R6 | the query-duplication census | project | epistemic | DIAGNOSE | LOW | precursor to R4 |
| R7 | the single guarded money-mutation path | project | teleological | INVESTIGATE-FRONTIER | LOW | → settlement (cross-inquiry) |

---

## Per-Route Records

### R1 — query observability  ·  **do first (the cheapest, SRE-correct)**
- **Goal:** make queries visible · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** add a flag-gated SQL log (a SQLAlchemy `before_cursor_execute` event listener counting queries) + a test-time "assert ≤N queries" helper.
- **WHY:** critique E6/SRE — instrument BEFORE you restructure; cheapest (hours), highest immediate tracking payoff, zero refactor, and it makes R2/R4's effects measurable. Grounded: `engine.py` is `echo=False` today (no observability); the test seam (`conftest.db_session`) exists to host the assertion.
- **Priority:** HIGH · **Confidence:** HIGH
- **Guidance Mode:** full
  - · "use a `before_cursor_execute` event listener, flag-gated off by default" (bc always-on logging is noise; gate it)
  - · "add the query-count assertion to the existing `conftest` test seam" (bc the real-DB test style already supports it — `assertNumQueries`-shaped)
  - **Meaning-gaps:**
    - the flag's shape (env var vs a test-only fixture) — low — safely stubbable; start test-only
    - what "N" budget per endpoint is — mid — needs a first measurement pass; don't guess, measure then assert
- **Depth-link:** none

### R2 — transaction-discipline (fix phone.py + services-never-commit)  ·  **FLOOR**
- **Goal:** a uniform, robust transaction boundary · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** remove `phone.py:106`'s self-commit (let the request boundary `get_db` own the commit); document "services never commit"; add a "money mutations take `with_for_update`" convention; add a `unit_of_work()` context manager for the non-request callers (scripts/bot/seed).
- **WHY:** critique — the mixed-ownership wrinkle (`phone.py` self-commits mid-request) breaks the one-commit-per-request invariant; cheap to fix; robustness scales as the money loop lands.
- **Priority:** HIGH · **Confidence:** HIGH
- **Guidance Mode:** full
  - · "fix `phone.py:106` first — it's the concrete violation" (bc it's the one place that breaks the clean `get_db` boundary)
  - · "keep it LIGHT — a rule + a small `unit_of_work()` helper, NOT a framework" (bc over-abstracting the already-clean request boundary REDUCES robustness — critique's decisive risk)
  - **Meaning-gaps:**
    - the non-request callers' boundary (`seed*.py`, the bot) — mid — they commit on their own today; the `unit_of_work()` helper standardizes them
    - whether to enforce no-commit via R3's scan-test — low — yes, pair them (enforce-don't-adopt)
- **Depth-link:** none

### R3 — the scan-test enforcement guards  ·  **the genuine 4th move; the durability layer**
- **Goal:** make the conventions STICK (don't rot) · **grain:** project-space · **kind:** teleological · **engagement-type:** DEEPEN
- **Movement:** add cheap tree-scanning guard tests — "no inline `db.query` in `routers/`" (catches the `auth.py:79`/`users.py` bypass), "no `db.commit()` in `services/`" (catches `phone.py`-style) — copying the EXISTING `test_clarifier_contracts.py::test_code_literal_scan_advisory` pattern; advisory-first (warn, not block).
- **WHY:** critique's decisive external anchor — **the scan-test pattern ALREADY EXISTS in-repo** (`test_code_literal_scan_advisory` rglobs `src/**/*.py` + warns), so this is copying a proven cheap idiom, NOT new ceremony. Enforce-don't-adopt: the wrinkles happened *because nothing prevents them*.
- **Priority:** HIGH · **Confidence:** HIGH
- **Guidance Mode:** full
  - · "COPY `test_code_literal_scan_advisory` — don't invent" (bc the rglob+skip-tests/migrations+warn pattern is already proven in the repo)
  - · "advisory-first (warn), not a hard CI gate" (bc solo velocity; the existing precedent is advisory; harden later if it rots anyway)
  - · "it's a scan-test, NOT a ruff lint rule" (bc ruff's E/F/I/UP/B can't express 'no method call X in dir Y')
- **Depth-link:** the existing `test_clarifier_contracts.py::test_code_literal_scan_advisory` (the template to copy)

### R4 — module-repository centralization (generalize ledger.py)  ·  **CEILING · grow over time**
- **Goal:** centralize queries; kill duplication + router-bypass · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** grow the `ledger.py` pattern per-aggregate (one module owns each aggregate's queries); move router-inline queries (`auth.py:79`, `users.py:23,42`) into their owning service/module; money-first, incremental.
- **WHY:** critique REFINEd this from "a mandate / unify-into-one-discipline" to a **growth direction** — `ledger.py` is the template; grow toward it per-domain, NOT a rewrite. The tidy axis's ceiling.
- **Priority:** MED · **Confidence:** MED (it's a direction, not a one-shot build)
- **Guidance Mode:** compact
  - · "it's a DIRECTION, not a mandate or a rewrite" (bc not-repo-only + not-a-rewrite — critique's E2 REFINE)
  - · "money-first; `ledger.py` is already the first instance" (bc the money domain rewards centralization most + the template exists)
  - **Meaning-gaps:**
    - class-based vs function-module shape — mid — stay function-shaped (matches `ledger.py` + the repo style); resolved by the prior comparison
    - which aggregates get a module first — low — money first, then high-duplication lookups (see R6)
- **Depth-link:** none

### R5 — the keep-vs-grow framing (resist over-engineering)  ·  **the stance**
- **Goal:** prevent wasted churn · **grain:** project-space · **kind:** epistemic · **engagement-type:** REFRAME · **Priority:** MED · **Confidence:** HIGH
- **Movement:** treat the current design as GOOD (session-per-request UoW + ORM=Data-Mapper are idiomatic); improvements COMPOUND, they don't replace; actively resist the urge to add class-repos/CQRS/a UoW-framework.
- **WHY:** sensemaking + critique — the dominant risk is over-engineering (SQLAlchemy already IS UoW+Data-Mapper); the keep-verdict is the stance that keeps the floor cheap.
- **Guidance Mode:** compact · "improvements compound, don't replace" (bc the design is verified-sound) · "resist class-repos/CQRS/UoW-framework" (bc SQLAlchemy makes them redundant — the eliminated region)
- **Depth-link:** none

### R6 — the query-duplication census  ·  **precursor to R4**
- **Goal:** find where queries actually duplicate · **grain:** project-space · **kind:** epistemic · **engagement-type:** DIAGNOSE · **Priority:** LOW · **Confidence:** MED
- **Movement:** enumerate the repeated inline lookups across services + routers (e.g., user-by-email, user-by-telegram_id) — the duplication surfacing asserted (B3) but did not census.
- **WHY:** surfacing flagged duplication as a risk without enumerating it; R4 (centralization) is better targeted once the actual duplication is known. Cheap, informs R4.
- **Guidance Mode:** compact · "do it just before R4, not now" (bc it's the targeting input for centralization, not a floor item)
- **Depth-link:** none

### R7 — the single guarded money-mutation path  ·  **→ settlement (cross-inquiry)**
- **Goal:** one guarded path for money mutations · **grain:** project-space · **kind:** teleological · **engagement-type:** INVESTIGATE-FRONTIER · **Priority:** LOW · **Confidence:** MED
- **Movement:** a single function for money mutations (exactly-once + `with_for_update` + audit), vs ad-hoc per-call discipline.
- **WHY:** innovation E7 (DEFERRED) — designed-from-scratch, money mutations would go through ONE guarded function. This belongs to the **money loop's settlement step (step 4)**, not the general data-access answer — listed-not-entered.
- **Guidance Mode:** compact · "this is settlement's (the launchable-MVP step 4), not this inquiry's" (bc it's money-loop-specific; route it there)
- **Depth-link:** the launchable-MVP roadmap (`2026-06-19_13-19__launchable-mvp-next-10-steps`), step 4 settlement

---

## Excluded (candidate-concepts considered + rejected, with reasons)

- **Class-based repositories app-wide / CQRS / a UoW-framework** — **Excluded:** engaging it does NOT advance the goal — it is the over-engineering region explicitly eliminated by sensemaking (SQLAlchemy already provides UoW + Data-Mapper; wrapping it adds redundant indirection) and re-confirmed by critique (it would violate not-repo-only + not-a-rewrite, and a UoW-framework would REDUCE robustness by muddying the clean request boundary). Re-enters only if the app outgrows sync SQLAlchemy (not an MVP concern).

---

## Telemetry

- **Mode:** root / project-space (breadth) · **Entry:** fresh
- **Identities enumerated:** 7 · **routes by kind:** teleological 5 (R1–R4, R7), epistemic 2 (R5, R6) · **high-priority:** 3 (the floor)
- **Individuations made:** 7 · **uncertain-individuations:** 1 (R5 the keep-stance — verdict-adjacent; kept as an epistemic REFRAME route because "resist over-engineering" is an active direction, not a bare disposition) · **stale entries:** 0 (fresh)
- **Convergence:** reached — the conclusion's actionable directions all enumerated (the 3 improvements + the enforcement 4th + the stance + the census precursor + the deferred money-path); a re-sweep yields no new identities.
- **Frontier flags:** 1 (R7 — the money-mutation path, routed to the settlement step, listed-not-entered)
- **LAYER 1 checked:** Over-merge (no — leaned to split: R3-enforcement ≠ R2-transaction, R6-census ≠ R4-centralization) · Under-coverage (no — all 3 improvements + the 4th + the stance covered) · Wrong-grain (no — identities not manifestations) · Goal-loss (no — every route typed against the act-on-the-conclusion goal, FLOOR/CEILING tagged) · Type-misassignment (no — verified against the membership test) · Index-drift (n/a — fresh)
- **LAYER 2 checked:** Selection-creep (no — R5 reframes the stance but picks no winner; priorities are attributive) · Process-coupling (no — routes engage concepts, not the traverse loop) · Description-collapse (no — all prescriptive) · Manifestation-dump (no — compact, one route per identity)
- **Self-assessment: PROCEED** — the onward route-field is enumerated, typed, grounded in verified code; the FLOOR (R1+R2+R3, all HIGH + cheap) is the immediate field, R1 (observability) first; R4 is the grow-over-time ceiling; the over-engineering region is explicitly excluded.
