# Branch: DB-Access Tidiness Options

## Source Input

```text
The key thing to know: SQLAlchemy already gives you a persistence-abstraction layer. The Session is a Unit-of-Work, and the ORM is a Data Mapper. So unlike a repo over raw SQL/JDBC, here a repository would sit on top of something that already abstracts the DB.

How it compares to the repository pattern [table: Current (service + ORM) vs Repository pattern across Layers / Where queries live / Query reuse / Testability / Indirection / Idiom fit].

The honest trade-off: the repository pattern's tidiness is real, but a lot of what it buys you (UoW, mapper, DB-swap) SQLAlchemy already provides — which is why SQLAlchemy's own authors discourage wrapping the Session in a thin repository unless you have a concrete reason. The genuine untidiness risk in this codebase isn't "no repos," it's query duplication and fat services (e.g., browse_tasks mixes query-building with Python-side eligibility logic).

The part that's relevant to what we're building: ledger.py is already a de-facto repository — just function-shaped instead of class-shaped. It's the single module that touches Payment; nothing else writes db.query(Payment). credit(), record_payment(), balance() are exactly repository-style methods (domain verbs hiding the query).

So for the money domain — where centralization matters most (the exactly-once gate, the balance derivation, reuse across funding/settlement/rail) — you can get the repository tidiness you like without a full-app refactor, by keeping one rule: all Payment access goes through ledger.py; funding (step 2), settlement (step 4), and the rail (step 9) call its functions, never query Payment directly. That's "repository as a module," consistent with the existing function-based style.

lets dive deep if current design is good, or we can introduce sth (not have to be repo logic) which can make thigns significantly more trackable and tidy and robust ,

give me 3 suggestions. together with advantages and minuses
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-19_17-57__db-access-tidiness-options/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** I1
- **Verdict:** HIGH-PROCEED
- **Flagged conditions:** none

## Question

**Literal statement (I1):** "Dive deep into whether the current design is good, or whether we can introduce something (not necessarily repository logic) that makes things significantly more trackable, tidy, and robust; give 3 suggestions together with advantages and downsides."

**What kind of ask this carries (MQ1 verdict-axis ambiguities):**
- The deliverable is firmly **3 candidate approaches, each with advantages + downsides**, plus a verdict on whether the current design is good.
- Open — the **grain** of the 3 options: architectural **pattern** (repository-as-module, unit-of-work, CQRS-lite read/write split) vs lightweight **convention/discipline** (per-aggregate query module, query-objects, "no inline `db.query` outside its owning service" rule) vs **tooling/observability** (query logging, transaction boundaries, typed query seams).
- Open — whether **"keep the current design as-is"** is one of the 3 suggestions or a separate baseline verdict the 3 are measured against.

**What action-endpoints are plausible (MQ3 intent-axis ambiguities):**
- `assess-and-decide-now` vs `survey-the-option-space` (decide later) vs `adopt-one-improvement` (already leaning to change).
- Endpoint shape: a **neutral decision-support comparison** (3-up) vs a **recommendation** (3 options + a "do this one").

## Goal

**Deliverable shape (Deconstruct):** a decision-support analysis — an assessment of the current data-access design **+ 3 suggestions, each with advantages and downsides**. **Kinds:** grounded analysis prose + structured pros/cons per option, grounded in the *actual* codebase (FastAPI + sync SQLAlchemy; `services/` + `ledger.py`), not generic. **Bounds:** DB-access architecture for this repo; scoped to "trackable / tidy / robust"; exactly 3 options; not-repo-only; not a full rewrite.

**Why a good answer might be wanted (MultiDepth WHY-axis — preserve as open):**
- `maintainability-as-it-grows` — keep the code tractable as the money loop + features expand.
- `money-robustness/correctness` — trackable + robust = fewer money bugs (the exactly-once / ledger stakes).
- `developer-ergonomics/aesthetics` — the user explicitly *likes* tidy patterns (cognitive load + satisfaction).
- `prevent-compounding-mess` — stop query-duplication / fat-services from snowballing before more code lands on the pattern.

**Context downstream needs (MQ2 context-need ambiguities):**
- **verdict:** the actual current state (warm) — services do inline ORM queries; no repository layer; `ledger.py` is a de-facto repository-module; the untidiness risk is query-duplication + fat services (`browse_tasks` mixes query-building with Python-side eligibility logic).
- **kinds:** operationalize the three target qualities as *distinct* axes — **trackable** (observability / where-is-this-query), **tidy** (query-reuse / thin services / one place per query), **robust** (transaction-safety / exactly-once / type-safety / test seams).
- **stance:** MVP, solo dev, FastAPI + sync SQLAlchemy, money-loop being built now; refactor appetite (per-domain incremental vs whole-app); money-domain centrality to "robust."

**Negative spec / boundary (MQ4):**
- NOT limited to repository logic ("not have to be repo logic" — repo permitted, not mandatory).
- NOT a full-app rewrite (the established frame is tidiness *without* a full-app refactor).
- NOT a re-run of the repo-vs-current comparison already delivered.

## Considered Articulations

- **Item I1 — evaluate-and-propose 3 DB-access improvement options:**
  1. **Pattern-grain survey:** assess current service+ORM, then 3 *structural* options (repository-as-module / unit-of-work transaction boundary / CQRS-lite read-write split), each pros/cons, per-domain not whole-app.
  2. **Convention-grain survey:** 3 *lightweight-discipline* options (per-aggregate query-module rule / query-objects for complex reads / "no inline `db.query` outside its owning service" + lint), no new layer, each pros/cons.
  3. **Tooling/robustness-grain survey:** 3 *trackability + robustness* options (centralized query/SQL logging + observability / explicit transaction boundaries + commit discipline / typed query helpers + test seams), each pros/cons.
  4. **Mixed, effort-ranked recommendation:** 3 options spanning pattern + convention + tooling, ranked by effort-vs-payoff for an MVP, each pros/cons, plus a verdict on whether the current design is already good enough to keep.
  5. **Money-domain-first:** focus the 3 where trackable+robust matters most (the ledger / exactly-once / settlement reuse), each pros/cons, then note which generalize.

## Scope Check

Question covers goal. The question (is the current design good, or what 3 options improve trackability/tidiness/robustness) and the goal (a grounded decision-support analysis + 3 options with trade-offs) align; the Deconstruct bounds (this repo, 3 options, not-repo-only, not-full-rewrite) match.

**Specific-vs-pattern:** the ask points at *this* repo's actual data-access design (the warm substrate), so address the **specific project state** as the primary frame — the 3 options must be grounded in the real `services/` + `ledger.py` reality, not a generic catalog. The **grain** openness (pattern vs convention vs tooling) is preserved for the pipeline to span; the default lean (per the substrate + the not-full-rewrite bound) is toward incremental, codebase-fitting options rather than heavyweight architecture, but all grains stay on the table for Surfacing/Sensemaking to weigh.

_No Layer Commitment (an ordinary problem-solving inquiry about the codebase's data-access design, not a discipline/protocol/framework artifact)._

_No Synthesis Trigger (this inquiry is grounded in the live codebase + the warm comparison substrate; it does not consolidate two or more prior inquiry findings)._
