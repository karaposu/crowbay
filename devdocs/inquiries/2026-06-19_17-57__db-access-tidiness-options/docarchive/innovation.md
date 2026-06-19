# Innovation — DB-Access Tidiness Options

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_17-57__db-access-tidiness-options/_branch.md` (+ prior `surfacing.md`, `sensemaking.md`, `decomposition.md`)

---

## Seed + Methodology Mode

**Seed (Dissatisfaction/Question):** the decomposition's flagged focus — (a) do the 3 cross-grain options (observability / module-repo / transaction-discipline) **unify** into one "data-access discipline"? (b) is there a **4th option** the cross-grain framing (pattern / convention / tooling) misses?

**Methodology-mode consideration:**
- **Inherited mode:** Standard default — elaborate the committed 3-options + baseline-verdict direction.
- **Alternative named:** Contrarian-rethink (Framer-weighted) — challenge "the 3 are separate complementary options" and "the design is good, keep it."
- **What follows under the alternative:** the candidate space foregrounds "the 3 are facets of ONE module-discipline" + "the leanest answer adds ZERO new structure" + "the wrinkles are inevitable WITHOUT enforcement."
- **Decision:** **default mode**, with the contrarian force-applied via the **Inherited Frame Audit** (the decomposition already commissioned the assembly + 4th-option probes, so the contrarian is built into the seed).

---

## Generate (7 mechanisms)

### Lens Shifting (Framer)
- **generic:** the lens is **aesthetics/tidiness vs money-safety/robustness** — under aesthetics, the module-repo (S2) leads; under money-safety, transaction-discipline (S3) leads. The user named both, so the lens choice changes which of the 3 leads.
- **focused:** under the "**what actually bites in production**" lens, the headline is S3 (transaction/concurrency correctness) + S1 (seeing what happened); tidiness (S2) is real but won't cause an incident → reinforces the payoff-ranking S1→S3→S2.
- **contrarian:** under the "**solo dev who likes tidy code**" lens, S2 (generalize `ledger.py`) is most valuable — it's the daily cognitive-load win. So the ranking is lens-dependent: incident-lens → S1/S3 first; daily-ergonomics-lens → S2 first.

### Combination (Generator)
- **generic:** S2 (module owns queries) + S3 (services never commit) → the **owning module** becomes the single place that owns BOTH the queries AND the no-commit rule for an aggregate.
- **focused (THE insight):** S1 + S2 + S3 → **the unified "data-module discipline"**: each aggregate gets a module that (a) owns all its queries [S2], (b) never commits — the request boundary owns it [S3], (c) is observable via the global query-counter [S1]. **The 3 aren't separate options — they're 3 RULES of ONE discipline**, and `ledger.py` already IS its first instance. This is the assembly the decomposition flagged.
- **contrarian:** S1 (observability) + the existing real-DB test seam (`conftest.db_session`) → a **query-budget test convention** ("every endpoint test asserts ≤N queries") → catches N+1 + makes query-count a *tested invariant*. A candidate **4th grain** (testing/enforcement), distinct from the 3.

### Inversion (Framer)
- **L1 (component):** "centralize queries into modules (S2)" → "DON'T restructure — keep queries where they are, just make them VISIBLE (S1) + CONVENTIONAL (lint)." Maybe tidiness is an enforcement problem, not a structure problem.
- **L2 (system):** "the problem is WHERE queries live" → "**the problem is we can't SEE or ENFORCE the rules**." The 3 wrinkles (router-bypass, phone.py-commit, no-observability) share a root: **nothing PREVENTS them**. Router-bypass and the phone.py self-commit happened *because nothing stops them*. So the design isn't "good with 3 wrinkles" — it's "good-but-**unguarded**, so the wrinkle-class will keep recurring." → **enforce, don't just adopt.**
- **existence-axis (could NEW structure = ZERO?):** nearly YES — the leanest answer adds **zero new architecture**: turn on observability (a flag), add lint/guard rules (no inline query in routers; no commit in services), fix `phone.py`. The "3 options" can collapse to "3 enforced rules + 1 flag" — pure convention+tooling, **no module restructure**. The design is good → don't add structure, add **visibility + guardrails**.

### Constraint Manipulation (Framer) — both directions
- **ADD:** "every query is attributable to a named module + every commit is at the request boundary" → forces the unified data-module (S2+S3).
- **REMOVE:** "drop the constraint that the answer is 3 SEPARATE things" → opens the unified-discipline assembly (1 convention, 3 effects) and the zero-structure minimal answer. (REMOVE "not-a-rewrite" → opens class-repos-everywhere — the correctly-eliminated over-engineering region; flagged not pursued.)

### Absence Recognition (Generator) — both levels
- **patch-level:** ABSENT — **a commit-guard**: nothing PREVENTS a service from committing (`phone.py:106` did). A lint/assertion "services never call `db.commit()`" is a concrete missing guardrail.
- **redesign-level (designed-from-scratch):** ABSENT — **a query-budget test seam** ("every endpoint has a known, asserted query count" — the N+1 guard) + a **single guarded money-mutation path** (exactly-once + lock + audit through ONE function, vs ad-hoc `with_for_update`).
- **already-present-in-different-form:** **`ledger.py` IS the data-module pattern already** (the assembly generalizes what exists, isn't invented); **`audit.py` IS partial observability** (domain events — the instinct exists); **`conftest.db_session` IS the test seam** a query-budget assertion extends. The "4th option" is partly already present.

### Domain Transfer (Generator) — native + different
- **native (Django/Rails/SQLAlchemy):** Django's `assertNumQueries` (query-budget tests), Rails' model `scope`s (named centralized queries = the module-repo), SQLAlchemy's own `before_cursor_execute` event (query logging/counting). All three options have proven native implementations — nothing exotic.
- **different (double-entry accounting):** a ledger has STRICT enforced invariants (every entry balances, append-only, mandatory audit trail) → the money data-module should adopt double-entry discipline (append-only [does], audited [audit.py], exactly-once [the gate]). Reinforces S3 + the unified money-module.
- **different (SRE — "you can't fix what you can't see"):** instrumentation comes FIRST. → S1-first isn't just cheapest, it's the **SRE-correct order**: instrument before you restructure. Reinforces the payoff-ranking on principle, not just cost.

### Extrapolation (Generator)
- at MVP: 3 light improvements. At 10×: the query-counter → slow-query alerting/APM; the data-module → the natural home for read-replicas/caching; the transaction-discipline → a real outbox/saga for the money rail. The launch forms are the SEEDS of each scale-up → forward-compatible. **The unified data-module is the most forward-compatible single bet** (where caching, replicas, the outbox later slot in).

---

## Inherited Frame Audit — FIRED + SATISFIED

**Seed central assumptions:**
- **A1 (Belief):** "the design is GOOD — keep it." **Challenged?** YES — the L2 system-inversion reframes it: the design is good-but-**unguarded**, so the 3 wrinkles are *inevitable without enforcement*. This doesn't say the design is bad (it agrees it's sound) — it sharpens: **adopting the 3 without enforcement lets the wrinkle-class recur.** Resolution: pair each suggestion with its enforcement (lint/guard/test) — *enforce, don't just adopt*. SURVIVES + sharpens.
- **A2 (Design choice):** "the 3 are separate complementary options." **Challenged?** YES — Combination-focused (they unify into the data-module) + existence-axis Inversion (zero new structure / 3 enforced rules). The candidate set now includes "they're ONE discipline" and "they're 3 enforced rules," not just "3 separate options." SATISFIED.
- **A3 (Constraint):** "not a full rewrite." **Challenged?** Constraint-REMOVE opens class-repos (correctly eliminated); the redesign-level absences (query-budget seam, money-mutation path) challenge it *constructively without a rewrite*. SATISFIED.

The audit didn't flip the answer — it **added two things**: the unification (A2) and the **enforce-don't-adopt** meta-insight (A1).

---

## Test (5-test cycle) + Disposition

| # | Output | Novel | Survives | Fertile | Actionable | Mech-indep | Disposition |
|---|---|---|---|---|---|---|---|
| **E1** | the 3 cross-grain options (observability / module-repo / transaction-discipline) + keep-verdict | (from sensemaking) | yes | the plan | the 3 suggestions | grounded | **ACTIONABLE** |
| **E2** | **the 3 UNIFY into one "data-module discipline"** (per-aggregate module: owns-queries + never-commits + observable; generalize `ledger.py`) | yes (assembly) | yes | the forward-compatible bet | build it | Combination + Constraint-ADD + Domain(scopes) + Extrapolation converge | **ACTIONABLE** |
| **E3** | **the 4th grain = ENFORCEMENT** (lint "no inline query in routers / no commit in services" + a commit-guard + a query-budget test) | yes | yes | makes the other 3 *stick* | the guardrails | Absence-patch + Combination-contrarian + Domain(`assertNumQueries`) + Inversion(visibility-root) | **ACTIONABLE (the answer to "is there a 4th option?": YES)** |
| **E4** | **"enforce, don't just adopt"** — the 3 wrinkles recur unless each fix is enforced (lint/guard/test) | yes (reframe) | yes (frame-audit) | the durability meta-point | pair each with enforcement | Inversion(system) + frame-audit | **ACTIONABLE** |
| **E5** | **the zero-structure minimal answer** — observability flag + lint/guard + fix `phone.py`; DEFER the module restructure | yes | yes (as the lean variant) | a fast path | the minimum | existence-axis + Constraint-REMOVE | **ACTIONABLE (the minimal variant; user-choice)** |
| **E6** | **observability-first is SRE-correct** (instrument before you restructure), not just cheapest | (confirms) | yes | reinforces the ranking | order S1 first | Domain(SRE) + Lens(production) | **ACTIONABLE (confirms the ranking)** |
| **E7** | a single guarded money-mutation path (exactly-once + lock + audit in ONE function) | yes | yes | the money-domain form | folds into settlement | Absence-redesign + Domain(double-entry) | **DEFERRED → the money loop's step 4 (settlement), not the general data-access answer** |

---

## Assembly Check

The survivors reshape the deliverable's MEANING (the headline):

> The 3 cross-grain options **stand** — but innovation reveals they are best understood as **ONE "data-module discipline" + its ENFORCEMENT**, not 3 loose options. (1) **They unify (E2):** a per-aggregate module that *owns its queries* (tidy), *never commits* (robust), and is *observable* (trackable) — and `ledger.py` is already its first instance, so the money loop is already building the answer. (2) **The genuinely-new 4th grain is ENFORCEMENT (E3):** lint ("no inline query in routers / no commit in services") + a commit-guard + a query-budget test — because the 3 wrinkles (router-bypass, `phone.py` self-commit, no observability) happened *precisely because nothing prevents them*. So the meta-rule is **enforce, don't just adopt (E4)** — an adopted-but-unenforced convention rots. The **zero-structure minimal variant (E5)** is the fast path (flag + lint + fix `phone.py`, defer the module restructure); **observability goes first (E6)** on SRE principle, not just cost.

Emergent value: the frame audit converted "3 separate options" into a **sharper 2-layer answer** — *one unifying structure (the data-module) + an enforcement grain that makes any of the improvements durable* — while preserving the user's "3 suggestions" framing (the 3 are now the 3 enforced *rules* of the discipline, payoff-ranked). Net additions beyond sensemaking/decomposition: E2 (the unification), E3 (the 4th enforcement grain), E4 (enforce-don't-adopt), E5 (the zero-structure minimum), E6 (SRE-order justification).

---

## Telemetry

- Generators applied: **4/4** (Combination, Absence, Domain-Transfer, Extrapolation) · Framers applied: **3/3** (Lens, Inversion, Constraint)
- Convergence: **YES** — "the 3 unify into the data-module + must be enforced" converges from Combination (the owning module) + Constraint-ADD (attributable queries / boundary commits) + Inversion (visibility/enforcement root) + Domain (native scopes + SRE) — ≥3 independent grounds.
- Survivors tested: **7** (6 ACTIONABLE · 1 DEFERRED).
- Inherited Frame Audit: **fired + satisfied** — A1 (design-is-good) sharpened to "good-but-unguarded → enforce", A2 (3-separate) challenged to "they unify", A3 (not-a-rewrite) constructively challenged. No empty overrides.
- Failure modes observed: **none** (generated before testing; 7 mechanisms; the audit forced the contrarian unification + enforcement; all tested; the uncomfortable "the wrinkles are inevitable / zero-structure" alternatives surfaced).
- Mechanism-independence note: E2/E3 converge from genuinely different grounds (assembly vs absence vs domain), not shared upstream input — robust, not spurious.
- **Overall: PROCEED** — sufficient coverage + convergence + tested survivors. **Critique focus: stress-test E2** (does unifying over-engineer, or contradict "not-repo-only" by making the module-repo mandatory?) **+ E3/E4** (is the enforcement grain actionable for a solo MVP, or process-heavy ceremony?) **+ E5** (is the zero-structure minimum too lean — does it leave the tidy axis unaddressed?).
