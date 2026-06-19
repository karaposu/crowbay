## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_17-57__db-access-tidiness-options/_branch.md`

(Goal: assess whether the current service+ORM data-access design is good, and surface the candidate option-space for making it more trackable / tidy / robust — grounded in the real code, not-repo-only, not a full rewrite.)

---

# Surfacing — DB-Access Tidiness Options

## Mode + Entry

- **Mode:** hybrid — **artifact** (the real data-access state in `src/`) + **possibility** (the candidate improvement option-space, which must be candidate-generated). **Entry:** signal-first.
- **Territory:** explicit-bounded — (A) the current data-access mechanics; (B) tidiness signals; (C) robustness signals; (D) trackability signals; (E) the candidate option-space; (F) the decision frame.
- **Focus-deep fired** — read `db/deps.py`, `db/engine.py`, `services/tasks.py`, `services/proofs.py`, `services/ledger.py`, `db/models/*`, and grepped the query-call distribution + router-bypass + commit-sites + SQL-observability, to ground the three target qualities (trackable/tidy/robust) on the *real* code.

---

## Traversal Trace

### Region A — Current data-access mechanics (BUILT substrate; CLEARED — the baseline, not "to add")

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| A1 | **session-per-request Unit-of-Work** — `db/deps.py:get_db` (commit on success / rollback on error / always close) | core | HIGH | the transaction boundary IS the HTTP request; clean + idiomatic |
| A2 | **engine/session config** — `db/engine.py` (echo=False, autoflush=False, expire_on_commit=False; SQLite WAL + foreign_keys=ON) | core | HIGH | the ONLY place engine/session is defined; deliberate config |
| A3 | **service-takes-Session pattern** — module functions, `db: Session` first arg, inline `db.query(...)` (`tasks.py` 13 call-sites, `attributes.py` 9, `clarifier_drafts.py` 8, `auth/phone/clarifier` 7, `proofs.py` 4, `ledger.py` 3) | core | HIGH | the dominant idiom; no repository/DAO layer |
| A4 | **ORM = Data Mapper, Session = UoW** (SQLAlchemy's built-in persistence abstraction) | core | HIGH | a repo would sit *on top of* an existing abstraction |
| A5 | **tests use a real SQLite session** — `conftest.db_session` (integration-style; no mocking) | sub | HIGH | the existing test seam; informs the "testability" trade-off |

### Region B — Tidiness signals (the "tidy" axis)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| B1 | **routers bypass services and hit the ORM directly** — `auth.py:79` (`db.query(User)`), `users.py:23,42` (`db.query(Notification)`, `db.query(UserVerification)`) | core | HIGH | the Router→Service→ORM layering is NOT enforced; queries live in two layers |
| B2 | **fat service** — `browse_tasks` mixes query-building + Python-side eligibility evaluation over a bounded scan | core | HIGH | the named untidiness example; business logic + query construction co-live |
| B3 | **query-duplication risk** — common lookups (user-by-email, user-by-telegram_id, open-tasks) repeated inline; no canonical method | sub | MED | the genuine untidiness risk (vs "no repos") |
| B4 | **`ledger.py` = de-facto repository-module** — single owner of `Payment` access (`credit`/`record_payment`/`balance`); nothing else writes `db.query(Payment)` | core | HIGH | the GOOD pattern already present — the positive exemplar to generalize |

### Region C — Robustness signals (the "robust" axis)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| C1 | **transaction boundary mostly clean** — request-level commit (A1) means services just `db.flush()` and the request finalizes | core | HIGH | robust-by-default for the HTTP path |
| C2 | **mixed transaction ownership** — `services/phone.py:106` self-commits mid-request (breaks the one-commit-per-request invariant) | sub | HIGH | a real wrinkle; no "services never commit" rule |
| C3 | **ad-hoc concurrency control** — `with_for_update()` used where remembered (`proofs.py`, planned settlement exactly-once) but no systematic rule | sub | MED | robustness depends on the author remembering the lock |
| C4 | **money-loop robustness stakes** — exactly-once settlement + balance derivation (`ledger.py`); where "robust" matters most | core | HIGH | the domain that most rewards a robustness discipline |
| C5 | **non-request callers** — `db/seed*.py` + the bot path commit on their own (no request boundary) | side | MED | the UoW boundary only exists for HTTP; scripts/bot manage their own |

### Region D — Trackability signals (the "trackable" axis)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| D1 | **NO query observability** — `engine.py` `echo=False`; no SQL logging, no query-count, no slow-query/N+1 signal | core | HIGH | the concrete "trackable" gap — you can't see what queries run or where |
| D2 | **no central catalog of queries** — queries scattered inline across ~12 services + several routers | sub | MED | "where is the query that does X?" has no single answer |
| D3 | **`audit.py` exists** — a domain-event audit service (records business events) | side | MED | adjacent but different — tracks domain events, not DB queries |

### Region E — The candidate option-space (POSSIBILITY; the 3-suggestion grain)

| # | Item (candidate option family) | Tag | Conf | Note |
|---|---|---|---|---|
| E1 | **Pattern grain** — generalize `ledger.py`'s module-repository app-wide (one query-owning module per aggregate); or a unit-of-work explicit boundary; or CQRS-lite read/write split; or query-objects for complex reads | core | HIGH | the structural options; repo-as-module is the in-grain one |
| E2 | **Convention grain** — a "no inline `db.query` outside its owning module" rule + a thin-router rule (routers never touch the ORM), enforced by review/lint | core | HIGH | fixes B1/B3 with discipline, not a new layer |
| E3 | **Tooling/observability grain** — SQL/query logging behind a flag; a test-time query-count assertion (catch N+1); typed query helpers; a slow-query signal | core | HIGH | fixes D1 directly; cheapest "trackable" win |
| E4 | **Transaction-discipline grain** — "services never commit; the request boundary owns the commit" rule (fixes C2) + an explicit UoW context manager for non-request callers (scripts/bot) | sub | HIGH | fixes C2/C5; a robustness-specific option |
| E5 | **Keep-current baseline** — the design is largely idiomatic + sound; fix only the specific wrinkles (B1 router bypass, C2 phone commit, D1 no observability) without introducing a pattern | core | HIGH | the "is current design good?" verdict; keep-current is a live option |

### Region F — The decision frame

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| F1 | **the grain choice** (pattern vs convention vs tooling vs transaction-discipline) — the openness the 3 suggestions span | core | HIGH | sensemaking/decomposition must sequence/select the grain |
| F2 | **scope** — per-domain (money-first, generalize from `ledger.py`) vs whole-app; bounded by not-full-rewrite | core | HIGH | the substrate leans incremental |
| F3 | **effort-vs-payoff for an MVP** — the ranking lens for "3 suggestions" | sub | MED | the trade-off frame each option needs |

---

## State Summary

- **Territory echo:** the data-access surface of `src/` (services, routers, db plumbing, test seam, the money/ledger code) + the candidate improvement option-space.
- **Purpose echo:** assess whether the current service+ORM design is good + surface the option-space for making it more trackable/tidy/robust (not-repo-only, not a full rewrite).
- **Coverage map:** A (mechanics) — confirmed (code-read: deps/engine/services); B (tidy) — confirmed (router-bypass + fat-service + ledger-exemplar all grounded); C (robust) — confirmed (transaction boundary read; the phone.py wrinkle found); D (trackable) — confirmed (echo=False, no query logging); E (options) — candidate-generated across 5 families; F (frame) — confirmed.
- **Confirmed-absent:** no repository/DAO layer (grep clean); no SQL/query observability (echo=False, no logging); no "services never commit" rule (phone.py violates it); no enforced router→service→ORM layering.
- **Concept-names list:**
  - `session-per-request-uow` (structural-reference, A1) — the request IS the transaction boundary (`get_db`).
  - `service-takes-session` (vocabulary, A3) — the dominant idiom; inline ORM queries in module functions.
  - `module-repository` (coined-term, B4) — `ledger.py` as a function-shaped repository; the positive exemplar.
  - `router-bypass` (structural-reference, B1) — routers querying the ORM directly, past the service layer.
  - `fat-service` (vocabulary, B2) — query-building + business logic co-living (`browse_tasks`).
  - `mixed-txn-ownership` (structural-reference, C2) — `phone.py` self-commits mid-request.
  - `no-query-observability` (structural-reference, D1) — echo=False, no SQL logging/counting.
  - `grain-choice` (vocabulary, F1) — pattern vs convention vs tooling vs transaction-discipline.
- **Recency:** all surfaced items are filesystem-backed code (`source: filesystem`); recency not individually stamped this pass (region-level: actively-developed code, `ledger.py`/`payment.py` touched today in step-1 work). The candidate options (Region E) are `source: none` (possibility-generated). Recency used as a signal only — never to adjudicate relevance.
- **Frontier flags:**
  - The **grain choice** (F1) is the open decision sensemaking must structure: the 3 suggestions can be one grain (3 patterns) or cross-grain (one pattern + one convention + one tooling). The substrate leans cross-grain + incremental.
  - Whether **keep-current (E5)** is itself one of the "3 suggestions" or the baseline verdict the 3 are measured against — surfaced as live.
  - Query-duplication (B3) is asserted-as-risk but not exhaustively enumerated (would need a cross-service lookup census); flagged for decomposition if the tidy axis dominates.
- **Workspace-populated:** `{populated: true, populated-at: 2026-06-19_17-5x, extent: 6 regions / 21 items}`.

---

## Telemetry

- Mode: artifact + possibility (hybrid) · Entry: signal-first
- Cycles: 6 (one per region) · Items: 21 · Tags: core 13 / sub 6 / side 2 / umbrella 0
- Sub-phase fired: no (explicit-bounded) · Focus-deep fired: yes (deps/engine/services read; query-distribution + router-bypass + commit-sites + observability grepped)
- Convergence: territory swept at the data-access surface; the three quality-axes (trackable/tidy/robust) each grounded in concrete code facts; the candidate option-space generated across 5 families; nothing filtered at uncertain level.
- Workspace-overload: not triggered
- Failure modes checked — LAYER 1: Missed-relevance (guarded — read the real transaction/observability code rather than assuming; found the phone.py commit + echo=False + router-bypass) · Over-coverage (no — 21 items, all load-bearing) · Territory-mis-binding (no) · Recency-Equates-Idleness / Recency-Bias-Filter (no — recency captured as signal only, never adjudicated relevance). LAYER 2: Interpretive-overstep (held to item-tagging + code facts; the *grain selection* + the option *trade-offs* are left to sensemaking/innovation/critique) · Purpose-loss (no) · Self-coupling (no).
- `items_with_mtime`: 16 (the code items) · `items_without_mtime`: 5 (the Region E candidate options, `source: none`)
- **Self-assessment: PROCEED** — the current design is grounded as largely idiomatic-and-sound with three concrete wrinkles (router-bypass, mixed-txn-ownership, no-observability) and one positive exemplar (`module-repository`); the option-space is surfaced across 5 families for sensemaking to sequence into 3 suggestions; the grain choice + keep-current-as-option are the open frontiers.
