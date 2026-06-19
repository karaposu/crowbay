---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: DB-Access Tidiness — Is the Current Design Good, + 3 Improvements

## Question

From the user: *"lets dive deep if current design is good, or we can introduce sth (not have to be repo logic) which can make things significantly more trackable and tidy and robust — give me 3 suggestions, together with advantages and minuses."*

The context: Crowdjump is a FastAPI + SQLAlchemy backend. An earlier discussion compared the current data-access style against the repository pattern. This inquiry goes deeper: **is the current way of talking to the database actually good, or should something be introduced to make it more trackable, tidy, and robust?** The ask is for 3 concrete suggestions with pros and cons — explicitly *not* limited to the repository pattern, and (from the established frame) *not* a full rewrite.

## Finding Summary

- **The current design is GOOD — keep it.** The way services talk to the database (each gets a request-scoped session, runs its own ORM queries) is idiomatic and sound. SQLAlchemy already gives you the two things a repository pattern is usually introduced to provide: the session is a Unit-of-Work (one transaction per request), and the ORM is a Data-Mapper. There is no architectural rot — just **3 small, local wrinkles**.

- **The 3 wrinkles, verified in the code:** (1) some **routers query the database directly** instead of going through a service (`auth.py:79`, `users.py`); (2) one **service commits its own transaction** mid-request (`phone.py:106`), breaking the otherwise-clean "one commit per request" rule; (3) there is **no query visibility at all** (`engine.py` has `echo=False`, no logging, no query counting).

- **The answer is 3 complementary improvements, one per quality you named, ranked by effort-vs-payoff** — adopt all, or start with the cheapest. They are *complementary* (they don't compete), and exactly **one** of them is repository-flavored (honoring "not-repo-only").

- **A genuine 4th move emerged: ENFORCEMENT.** The wrinkles exist *because nothing prevents them*. So each improvement should be paired with a cheap guard — and the repo already has the exact mechanism to do it (a test that scans the source tree and warns). **Enforce, don't just adopt** — an unenforced convention rots.

- **Do-now FLOOR vs grow-over-time CEILING.** The floor (do now, all cheap): query observability + fix the transaction wrinkle + the scan-test guards. The ceiling (grow money-first, over time): centralize queries into per-aggregate modules — `ledger.py` is already the template. This is a *direction*, not a rewrite.

- **What was explicitly rejected:** adding class-based repositories everywhere, CQRS, or a Unit-of-Work framework. SQLAlchemy already provides those; layering them on would add indirection for no gain — and a UoW framework would actually *reduce* robustness by muddying the already-clean request boundary.

## Implementation Note (2026-06-19 — Suggestion 2 built)

Suggestion 2 (transaction discipline) was implemented, and building it corrected one thing this finding originally got wrong. **`phone.py:106`'s self-commit is NOT a careless wrinkle** — it deliberately persists the failed-OTP attempt counter before the request's rollback-on-error path could erase it (without it, the brute-force cap is defeatable). So it was **restructured, not deleted**: `verify_code` now RETURNS `VerifyResult.INVALID` (increment, no commit) and the router RETURNS a 400 response (not raises), so `get_db` commits the counter on the normal path and the cap still accumulates across requests. Net result: **zero in-service commits**; the "request owns the commit" rule is now documented in `get_db` with no exceptions; the money-lock convention is noted in `ledger.py` for settlement. The only non-request DB callers are 2 dev seed scripts (the bot is a pure API client — no DB), so no `unit_of_work()` helper was needed. **184 tests pass** (including `test_wrong_code_attempts_are_capped_and_persist`, which proves the counter still persists per-request).

## Implementation Note (2026-06-19 — Suggestion 3, first slice built)

Suggestion 3 (centralize queries) was started with its bounded, faithful first slice — the **router-bypass kill + the clearest duplication** — using *existing* owning modules (no new modules, no rewrite). Each aggregate's reads now live in one place: `services/auth.py` gained `get_user_by_email` + `get_user_by_telegram_id` (the user-by-email query was duplicated in `register_user`, `authenticate`, AND the auth router — now one owner, all 3 sites call it); `services/notifications.py` gained `list_for_user`; `services/attributes.py` gained `list_user_verifications`. The 3 router-bypasses (`auth.py:79`, `users.py:23`, `users.py:42`) are gone — routers no longer touch the ORM directly. **184 tests pass; ruff clean.** Deliberately left for "grow over time" (faithful to *not-a-rewrite*): the remaining scattered-but-not-duplicated queries (e.g. `phone.py`'s by-phone lookups, `tasks.py`'s reads) — they're the ongoing direction, not this slice. The natural lock-in is the scan-test guard (Suggestion 4 / "no inline `db.query` in routers"), not yet added.

## Finding

### Why we're discussing this, and the bottom line

The question behind the question is "is my data-access code good, or am I missing a tidier/safer way to do it?" After surveying the real code, the honest answer is: **it's good — keep it, and compound a few small improvements on top.** This is not a "defend the status quo" answer; it's grounded in what the code actually does.

Here's the key fact. In many codebases a "repository" layer is introduced to hide raw SQL and to manage transactions. But SQLAlchemy already does both of those: the **Session is a Unit-of-Work** (it batches changes and commits them as one transaction) and the **ORM is a Data-Mapper** (your model classes are the mapping; you never write raw SQL). So a repository here would sit *on top of* something that already abstracts the database. That's why SQLAlchemy's own maintainers discourage wrapping the Session in a thin repository unless you have a concrete reason.

The current setup, verified in the code:
- Each request gets a session that **commits on success, rolls back on error, and always closes** (`db/deps.py`'s `get_db`). The transaction boundary is the HTTP request — clean and standard.
- Services are plain functions that take that session and query the ORM directly (`db.query(...)`, `db.get(...)`).
- The ORM models are the data layer; Pydantic schemas handle the API boundary.

So the design isn't broken. What it has is **3 small wrinkles** and **one positive pattern worth growing** (`ledger.py` — the money-ledger module that is the *single* place anything touches the `Payment` table; nothing else queries it). The three suggestions below fix the wrinkles and grow the good pattern.

### The 3 suggestions (one per quality you named, ranked by effort-vs-payoff)

Each is independently adoptable. Do them in this order — it's cheapest-first, and the first one makes the effects of the other two measurable.

---

**Suggestion 1 — TRACKABLE: add query observability (do this first; cheapest, highest payoff).**

*What:* turn on query visibility. Two cheap pieces: (a) a flag-gated SQL log — a SQLAlchemy `before_cursor_execute` event listener that counts/logs queries, off by default; and (b) a test-time helper that asserts "this endpoint ran at most N queries" (the Django `assertNumQueries` idea), hosted on the existing real-database test fixture (`conftest.db_session`).

*Why first:* right now you are flying blind — `engine.py` has `echo=False` and there is no logging or counting anywhere, so you cannot see what queries run, how many, or where. This is the cheapest fix (hours, zero refactor) and the highest immediate payoff: you can *see* the database, and the query-count assertion catches "N+1" regressions (one query silently becoming a hundred) before they ship. It's also the right order on principle — instrument before you change anything, the way you'd never optimize without measuring first.

- **Advantages:** tiny effort; no refactor; immediate visibility; catches a whole class of performance bugs automatically; makes Suggestions 2 and 3 measurable (you can prove their effect on query counts).
- **Downsides:** always-on logging is noisy, so it must be gated behind a flag (start test-only); observability alone doesn't reduce query *duplication* — it shows you the problem, it doesn't centralize the code.

---

**Suggestion 2 — ROBUST: tighten the transaction discipline (keep it light).**

*What:* make the transaction boundary uniform. Concretely: (a) remove the self-commit in `phone.py:106` and let the request boundary (`get_db`) own the commit, like every other service; (b) adopt the rule "services never commit — the request owns it"; (c) add a small `unit_of_work()` context manager for the few callers that run *outside* a request (the seed scripts, the bot); and (d) a convention that money-mutating code takes a row-lock (`with_for_update`).

*Why:* the design's transaction boundary is clean *except* for one violation — `phone.py` commits its own transaction in the middle of a request, which breaks the "exactly one commit per request" guarantee everywhere else relies on. That's a real robustness wrinkle, and it's cheap to remove. The money path especially benefits: as the settlement/ledger work lands, "no double-commit, take the lock" is exactly the discipline that prevents money bugs.

- **Advantages:** removes the mixed-ownership wrinkle; one uniform, predictable transaction boundary; directly hardens the money path; cheap (fix one file + document a rule + a tiny helper).
- **Downsides:** must stay **light** — a rule plus a small helper, *not* a framework. Over-abstracting the already-clean request boundary (e.g., a heavyweight Unit-of-Work layer) would *reduce* robustness by muddying what is currently simple. The discipline relies on people following it — which is what Suggestion 4 (below) addresses.

---

**Suggestion 3 — TIDY: centralize queries into per-aggregate modules (grow this over time, money-first).**

*What:* grow the pattern you already have in `ledger.py` — one module owns all the queries for a given thing (Payments, Users, Tasks…), and nothing else queries that table directly. Move the queries that currently live in routers (`auth.py:79`, `users.py:23,42`) down into their owning service/module. This is the one repository-flavored suggestion — but it's the *function-shaped module* you already like, not a class-based repository layer.

*Why:* `ledger.py` is already proof this works and reads well in this codebase. Centralizing means a given query lives in exactly one place (no duplication, no "which copy is right?"), and routers stop reaching past the service layer into the ORM. Treat this as a **direction you grow toward per-domain, money-first — not a rewrite and not a mandate.** You do not need to restructure the app; you let the good pattern spread where it pays off.

- **Advantages:** generalizes a pattern that already exists and that you like; kills query duplication and the router-bypass; keeps queries findable (one place per table); no new architectural layer.
- **Downsides:** the most effort and the most diffuse of the three (it's incremental migration plus ongoing review-discipline, not a one-shot change); a convention needs enforcement to hold (Suggestion 4). It's the **ceiling**, not the floor — grow it over time.

---

### The 4th move that makes the other three stick: ENFORCEMENT

The three wrinkles all share one root cause: **nothing prevents them.** A router could query the ORM directly, and `phone.py` could commit on its own, because no guard says "don't." So an adopted-but-unenforced convention will quietly rot as more code lands.

The fix is cheap, and — importantly — **the repo already has the exact mechanism.** There is an existing test, `test_clarifier_contracts.py::test_code_literal_scan_advisory`, that walks every `.py` file under `src/` (skipping tests and migrations) and *warns* when a convention is violated. Copy that pattern to add two guard tests:
- "no inline `db.query` in `routers/`" (catches the router-bypass wrinkle),
- "no `db.commit()` in `services/`" (catches the `phone.py`-style wrinkle).

Keep them **advisory-first** (warn, not fail the build), matching the existing test's posture, so they don't get in a solo developer's way. This is a *scan-test*, not a linter rule — to be precise, the project's linter (ruff, with its current rule set) cannot express "no method call X in directory Y," so the scan-test is the right tool, and it's a proven, cheap idiom already in this codebase.

**The principle: enforce, don't just adopt.** Pair each suggestion with its cheap guard and the improvement sticks instead of decaying.

### Floor vs ceiling — what to actually do

- **The FLOOR (do now, all cheap):** Suggestion 1 (observability) + Suggestion 2 (fix `phone.py`, transaction discipline) + the scan-test guards. This makes queries *visible* and *guarded* and the transaction boundary *uniform*.
- **The CEILING (grow over time, money-first):** Suggestion 3 (centralize into modules, `ledger.py` as the template).

One honest caveat about doing only the floor: it makes queries visible and guards against *new* bypass, but it does not by itself *centralize* the queries that are already duplicated. That centralization is the ceiling you grow toward — fine to defer, as long as you know that's what you're deferring.

## Next Actions

### MUST
*(none — this finding is advice, not a committed change. The MUST is the user's decision of which suggestions to adopt. The COULD items below are the adopt-paths.)*

### COULD

- **What:** Suggestion 1 — add the flag-gated query log + a query-count test helper.
  - **Who:** backend.
  - **Gate:** anytime; it's the cheapest and unlocks measuring the others.
  - **Why:** query visibility + N+1 regression catch; near-zero effort.

- **What:** Suggestion 2 — fix `phone.py:106`'s self-commit and document "services never commit."
  - **Who:** backend.
  - **Gate:** anytime; small.
  - **Why:** uniform transaction boundary; hardens the money path as settlement lands.

- **What:** the scan-test guards (copy `test_code_literal_scan_advisory`), advisory-first.
  - **Who:** backend.
  - **Gate:** alongside Suggestions 1–2 (it's what makes them stick).
  - **Why:** prevents the wrinkle-class from recurring; cheap (copy an existing pattern).

- **What:** Suggestion 3 — grow the `ledger.py` module pattern per-aggregate, money-first.
  - **Who:** backend.
  - **Gate:** ongoing/incremental, after the floor.
  - **Why:** centralizes queries, kills duplication + router-bypass.
  - **Depends-on:** the floor items (esp. the query-duplication picture from observability). This COULD is the CEILING — grow it after the floor; do not treat it as a rewrite.

### DEFERRED

- **What:** a single guarded money-mutation path (exactly-once + lock + audit through one function).
  - **Gate:** revived at the money loop's settlement step (the launchable-MVP roadmap, step 4).
  - **Why (if revived):** it's money-loop-specific, not a general data-access concern — it belongs to settlement, not here.

## Reasoning

The conclusion held up through adversarial testing. The notable decisions:

- **"The design is broken" was rejected.** The instinct behind the question ("something feels improvable") is real, but the code shows the baseline is idiomatic (session-per-request Unit-of-Work; ORM as Data-Mapper). The issues are 3 *local* wrinkles, not architectural rot. The keep-verdict is evidence-based, not status-quo defense.

- **"Introduce repositories everywhere / CQRS / a UoW framework" was killed.** SQLAlchemy already provides Unit-of-Work and Data-Mapper, so these add redundant indirection — and the user explicitly said "not have to be repo logic." A UoW framework would even *reduce* robustness by complicating the already-clean request-scoped commit. This is the dominant risk the analysis guarded against: over-engineering.

- **"Unify the 3 into one grand discipline" was refined, not adopted as-is.** An earlier framing proposed unifying the 3 into a single "data-module discipline." That's a useful *insight* (the 3 do cohere, and `ledger.py` shows the shape), but as a *mandate* it would imply restructuring the whole app — a rewrite the user excluded. It was demoted to "the coherence behind the 3 + the direction to grow," preserving both "not-repo-only" and "not-a-rewrite."

- **The enforcement angle survived strongly — because the mechanism already exists.** The strongest objection to "add guards" is "that's process-heavy ceremony for a solo developer." That objection fails against a verified fact: the repo *already* has a source-tree-scanning advisory test. Copying it is cheap and idiomatic here, so enforcement is actionable, not ceremony.

- **The minimal "floor" survived with its gap named.** Doing only observability + guards + the `phone.py` fix is a legitimate fast path, but it leaves query *centralization* (the tidy ceiling) for later — stated explicitly so the trade-off is visible.

Every claim about the code was checked against the actual repository (the three wrinkles, the `ledger.py` exemplar, and the decisive existing scan-test pattern), so the answer rests on the real state, not on generic best-practice.

## Open Questions

### Monitoring
- **Whether the advisory scan-test guards are enough**, or whether they need to become hard failures, is observable over time: if the guarded wrinkles keep recurring despite the warnings, harden the guards from advisory to failing.

### Refinement Triggers
- **If the app ever outgrows sync SQLAlchemy** (e.g., moves to async, or needs read/write splitting at scale), the rejected heavyweight options (a real repository abstraction, CQRS) re-open. That is explicitly *not* an MVP concern.

### Research Frontiers
- **The query-duplication census** — the actual extent of duplicated inline lookups (user-by-email, user-by-telegram_id, etc.) was asserted as a risk but not enumerated. Enumerating it would better target Suggestion 3 (centralize the queries that are actually duplicated first).

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
lets dive deep if current design is good, or we can introduce sth (not have to be repo logic) which can make thigns significantly more trackable and tidy and robust ,

give me 3 suggestions. together with advantages and minuses
```

</details>
