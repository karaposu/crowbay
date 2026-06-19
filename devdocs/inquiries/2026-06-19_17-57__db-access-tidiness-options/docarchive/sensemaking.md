## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_17-57__db-access-tidiness-options/_branch.md` (+ prior `surfacing.md`)

---

# Sensemaking — DB-Access Tidiness Options

## SV1 — Baseline

The current service+ORM design is fine/idiomatic. The user wants 3 options to make data access tidier / more trackable / more robust. List 3 options with pros and cons.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- **C-not-repo-only** [_branch MQ4]: the suggestions must NOT be limited to repository logic (repo allowed, not mandatory).
- **C-not-rewrite** [_branch MQ4]: not a full-app refactor; incremental.
- **C-grounded** [_branch]: must fit THIS repo — FastAPI + **sync** SQLAlchemy + `services/` + `ledger.py`.
- **C-sound-baseline** [VERIFIED via surfacing]: the current design is largely idiomatic + sound — session-per-request Unit-of-Work (`get_db`: commit-on-success/rollback-on-error), ORM = Data-Mapper, Session = UoW. The starting point is NOT broken.
- **C-three-axes-distinct** [VERIFIED]: trackable / tidy / robust are **three distinct axes**, each with a different concrete code gap — observability (`echo=False`, D1) / centralization+layering (router-bypass B1, fat-service B2, duplication B3) / transaction+concurrency discipline (phone.py self-commit C2, ad-hoc locks C3).

**Key Insights**
- **KI-wrinkles-not-rot:** the untidiness is **3 specific, LOCAL wrinkles** (router-bypass, phone.py self-commit, no observability), not a systemic architectural flaw. The fix is targeted, not structural.
- **KI-exemplar-exists:** `ledger.py` is already the "good" pattern (a function-shaped module-repository). The tidiest path is to **generalize an existing pattern the user already likes**, not import a foreign one.
- **KI-axis-grain-alignment:** each quality-axis maps cleanly to a DIFFERENT option grain — trackable→tooling/observability, tidy→convention+module-repo, robust→transaction-discipline. So "3 suggestions" naturally = **one per axis**.
- **KI-cheap-observability:** the trackable gap (no query logging) is the **cheapest fix with the highest tracking payoff** — a flag + a test-time query-count helper, no refactor.
- **KI-keep-current-is-real:** because the baseline is sound, the 3 suggestions should **compound** on it, not replace it. "Keep current" is the baseline verdict, not a fourth competing option.

**Structural Points**
- The 3 suggestions = a **set spanning the 3 axes**, each in a different grain (tooling / convention+module / transaction-discipline) — plus the explicit baseline verdict.

**Foundational Principles:** FP-fit-the-grain (prefer options that fit the existing function-based, SQLAlchemy-idiomatic style over heavyweight foreign patterns); FP-incremental-compounding (each suggestion independently adoptable + compounding); FP-payoff-over-purity (optimize trackability/robustness payoff per unit effort, not architectural purity — SQLAlchemy already supplies the purity).

**Meaning-Nodes:** "the 3 wrinkles"; "one suggestion per quality-axis"; "generalize the exemplar."

### SV2 — Anchor-informed
The current design is sound; the real opportunity is **3 targeted improvements, one per named quality-axis, each in its natural grain**: trackable→query observability (tooling), tidy→centralize queries (generalize `ledger.py`'s module-repo + a thin-router convention), robust→transaction+concurrency discipline. "Keep current" is the baseline these compound on, not a 4th option.

*Meta-inspection (post-SV2): H4 concept-names ("the 3 wrinkles", "module-repository", "one-per-axis") are real + grounded. H5 motivating examples (`browse_tasks`, `phone.py:106`, `auth.py:79`/`users.py`, `echo=False`) are verified code facts. Solid.*

---

## Phase 2 — Perspective Checking

- **Technical:** each axis has a clean, sync-SQLAlchemy-fitting fix. Trackable: a query-logging/counting seam (a flag-gated SQL echo + a test "assert ≤N queries" helper via a SQLAlchemy event listener) → visibility + N+1 catch. Tidy: the module-repository discipline (one module owns each aggregate's queries) + routers never inline-query → generalizes `ledger.py`. Robust: "services never commit (the request boundary owns it)" + a `unit_of_work()` context manager for the few non-request callers + a money-mutation lock convention.
- **Human/Founder:** the user explicitly *likes* tidy patterns AND wants robustness; "generalize what you already built in `ledger.py`" is satisfying + low-friction, and honors "not-repo-only" because only ONE of the 3 is repo-flavored.
- **Strategic/Long-term:** as the money loop grows, robustness (exactly-once, no double-commit) + trackability (see the queries) compound in value; the conventions stop fat-service/duplication rot from snowballing. All 3 are forward-compatible (observability→slow-query alerts later; module-repo→swappable if ever needed).
- **Risk/Failure (decisive):** the biggest risk is **OVER-ENGINEERING** — importing class-based repositories app-wide or CQRS that SQLAlchemy makes redundant (the user even flagged "not have to be repo logic"). Second: the robust option, done heavy, could **reduce** robustness by muddying the already-clean request-scoped commit — it must be a LIGHT rule + a small helper, not a framework. Third: presenting "keep current" as a non-option when it's the sound baseline — must explicitly bless it.
- **Resource/Feasibility:** all 3 are small — observability ≈ hours; module-repo convention ≈ incremental (money-first); transaction-discipline ≈ fix phone.py + a context manager + document the rule. None is a rewrite. Feasible for a solo MVP.
- **Definitional/Internal-consistency:** SYNTHESIZES the surfacing facts + the prior comparison (SQLAlchemy = UoW + Data-Mapper) without contradiction. Re-test: not-repo-only HOLDS (1 of 3 repo-flavored); not-rewrite HOLDS (all incremental); sound-baseline HOLDS (surfacing confirmed idiomatic).
- **Phase/Calibration (required):** the recommendation IS phase-dependent — at the MVP/solo/money-loop-being-built phase, the LIGHT options (conventions + tooling) are right and heavyweight patterns would be premature. The robustness rigor's WEIGHT scales up as real money goes live (the two-phase hold / exactly-once become load-bearing). Phase-appropriate now; flag that robustness rigor increases at real-money launch.

### SV3 — Multi-perspective
The answer is "the design is **good** — and here are **3 complementary, cross-grain improvements**, one per named axis (trackable/tidy/robust), ranked by effort-vs-payoff, exactly one repo-flavored." The decisive constraint is **avoid over-engineering**: the heavyweight repo/CQRS/UoW-framework region is eliminated as SQLAlchemy-redundant + premature.

*Meta-inspection (post-SV3): H1 candidate set — the 5 surfaced families collapse to 3 axis-aligned suggestions + the baseline. Check the collapse isn't over-merging: UoW-as-framework REJECTED (SQLAlchemy already is UoW); CQRS REJECTED (premature); query-objects FOLD INTO the module-repo/convention option (a tactic within it). Justified, not over-merged. H2 frame-scope: correctly the data-access layer. H3 question-framing: "is current good OR introduce sth" → answered as "good AND here are 3 compounding improvements" (honors both halves). H7 phase: addressed (MVP-calibrated; robustness scales at launch).*

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 — Are the "3 suggestions" alternatives to CHOOSE ONE from, or COMPLEMENTARY improvements?
- **Counter:** "'give me 3 suggestions' usually means 3 alternatives to pick one."
- **Why it fails (structural):** the 3 map to 3 DISTINCT axes the user named *together* ("more trackable AND tidy AND robust"); they don't conflict (adopting all 3 is coherent), and picking one leaves 2 axes unaddressed. But the user may still want to choose by effort/payoff.
- **Confidence:** HIGH. **Resolution:** present **3 complementary, independently-adoptable improvements, RANKED by effort-vs-payoff** — adopt all, or start with the highest-payoff. **Fixed:** complementary, not competing; ranked.

### Ambiguity 2 — Does "not have to be repo logic" mean AVOID repo or just "don't be limited to it"?
- **Counter:** "the user is tired of the repo discussion — avoid repo entirely."
- **Why it fails (structural):** "not HAVE to be" = repo permitted, not mandatory; and the tidiest option (generalize `ledger.py`) IS a module-repository the user already likes. Banning repo discards the best-fit tidy option.
- **Confidence:** HIGH. **Resolution:** include **exactly ONE** repo-flavored option (the module-repository, framed as "what you already have in `ledger.py`"); the other two (observability, transaction-discipline) are non-repo. **Fixed:** 1 of 3 repo-flavored.

### Ambiguity 3 (load-bearing) — Is the current design actually "good," or is the user sensing a real problem?
- **Counter:** "the user is asking because something feels off — there must be a real architectural problem."
- **Why it fails (structural):** surfacing VERIFIED the baseline is idiomatic + sound (session-per-request UoW, ORM = Data-Mapper); the issues are **3 LOCAL wrinkles**, not architectural rot. The user's instinct points at real-but-small gaps (observability, layering, transaction-discipline), not a bad design.
- **Confidence:** HIGH (code evidence). **Resolution:** verdict = **the design is GOOD (keep it); the 3 suggestions are targeted compounding improvements, not fixes for a broken design.** This answers the "dive deep if current design is good" half. **Fixed:** good baseline + improvements on it.

### Ambiguity 4 — What's the grain of the 3 (all patterns? all conventions? mixed)?
- **Counter:** "keep them the same grain for consistency (e.g., 3 patterns)."
- **Why it fails (structural):** the 3 axes have DIFFERENT natural grains — trackability is tooling, tidiness is convention+module, robustness is transaction-discipline. Forcing one grain mis-fits ≥2 axes (e.g., "3 patterns" gives no observability answer).
- **Confidence:** HIGH. **Resolution:** **cross-grain — each suggestion in its natural grain.** **Fixed:** cross-grain, one-per-axis.

**Load-bearing concept test:** "the 3 wrinkles" — domain-property test → VERIFIED real (auth.py:79, phone.py:106, echo=False). "module-repository" — terminology test → coined but grounded in the real `ledger.py` structure + aligned with the user's expressed liking; validated. "one-per-axis" — proxy-vs-structural → the 3-axis mapping is a real structural distinction (observability vs centralization vs transaction-safety are genuinely different concerns), not incidental framing.

### SV4 — Clarified
The current design is **GOOD** (sound, idiomatic — keep it). The answer is **3 complementary, independently-adoptable, cross-grain improvements, one per quality-axis, ranked by effort-vs-payoff**: (1) trackable→query observability (tooling, cheapest); (2) tidy→the module-repository discipline + thin-router convention (generalize `ledger.py`); (3) robust→transaction+concurrency discipline (services-never-commit + a UoW context manager for non-request callers + a money-mutation lock convention). Exactly one is repo-flavored. The over-engineering region (class-repos app-wide, UoW-framework, CQRS) is eliminated.

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed:** design = good baseline; 3 complementary cross-grain axis-aligned improvements; 1-of-3 repo-flavored; ranked by payoff; incremental/money-first; MVP-calibrated (robustness rigor scales at real-money launch).

**Eliminated:** heavyweight class-based repository layer app-wide (over-engineering; SQLAlchemy-redundant); UoW-as-framework wrapping the clean request boundary (reduces robustness); CQRS (premature); repo-ban (discards the best tidy fit); same-grain-for-all-3 (mis-fits axes); keep-current-as-do-nothing (baseline is good, but the 3 wrinkles are real + worth fixing).

**Remaining / open:** the exact effort-payoff sequencing of the 3 (for decomposition; likely observability → convention → transaction-discipline); whether the user adopts 1, 2, or all 3 (their call — the deliverable presents all 3 + a recommended order).

### SV5 — Constrained
Three complementary, independently-adoptable improvements on a sound baseline, one per quality axis, cross-grain, ranked by payoff. The heavyweight/over-engineering region is eliminated; the light/idiomatic region is the viable solution space.

---

## Phase 5 — Conceptual Stabilization

### SV6 — Stabilized Model

**Verdict: the current service+ORM design is GOOD — idiomatic and sound (session-per-request Unit-of-Work; the ORM is already a Data-Mapper), NOT broken. Keep it.** The genuine opportunity is **3 complementary, independently-adoptable improvements**, each targeting one quality the user named, each in its NATURAL grain, ranked by effort-vs-payoff:

1. **Trackable → query observability (tooling; cheapest, highest tracking payoff).** A flag-gated SQL echo + a test-time "assert ≤N queries" helper (a SQLAlchemy event listener counting queries). Makes queries visible; catches N+1 regressions. *Pros:* tiny effort, no refactor, immediate visibility. *Cons:* logging noise if always-on (gate it); doesn't itself reduce duplication.

2. **Tidy → the module-repository discipline + a thin-router convention (generalize `ledger.py`).** One module owns each aggregate's queries (the `ledger.py` pattern, function-shaped); routers never inline-query (fix `auth.py`/`users.py`); a "no `db.query` outside its owning module" convention, optionally lint-enforced. *Pros:* generalizes a pattern the user already likes, kills duplication + router-bypass, no new layer. *Cons:* a convention needs review-discipline to hold; mechanical migration of existing inline queries.

3. **Robust → transaction + concurrency discipline (light, not a framework).** "Services never commit — the request boundary (`get_db`) owns the commit" (fixes the `phone.py` self-commit); an explicit `unit_of_work()` context manager for the few non-request callers (scripts, bot); a "money mutations take `with_for_update`" convention. *Pros:* removes the mixed-ownership wrinkle, uniform transaction boundary, hardens the money path. *Cons:* must stay LIGHT — over-abstracting the already-clean request boundary would *reduce* robustness.

Plus the explicit baseline verdict: **the design is good; these 3 compound on it, none replaces it.** Exactly one (the module-repo) is repo-flavored — honoring "not-repo-only." The over-engineering region (class-based repos app-wide, a UoW framework, CQRS) is eliminated as SQLAlchemy-redundant + premature for the MVP/solo/money-loop phase.

**Difference from SV1:** SV1 = "design is fine; list 3 tidy-up options." SV6 = "the design is **verified-good (keep it)**; the 3 suggestions are **complementary cross-grain improvements — one per named quality-axis (trackable/tidy/robust), ranked by payoff, exactly one repo-flavored, with the heavyweight region explicitly eliminated** — grounded in 3 real code wrinkles + 1 existing exemplar (`ledger.py`)."

**1 OPEN:** the exact effort-payoff sequencing (→ decomposition); whether the user adopts 1 / 2 / all-3 (their call).

---

## Self-Assessment (failure modes + telemetry)

- **Status-quo bias:** avoided — did not reflexively defend OR condemn the current design; tested it against the code (surfacing) and found it genuinely sound, with 3 genuine wrinkles. The "keep it" verdict is evidence-based, not familiarity-based.
- **Premature stabilization:** 4 ambiguities each tested with a structural counter; perspectives produced new anchors (the over-engineering risk; the phase-scaling of robustness; the axis→grain mapping). Not premature.
- **Anchor dominance:** rests on independent anchors (sound-baseline; 3-distinct-axes; exemplar-exists; over-engineering-risk). Removing any one doesn't collapse the model.
- **Perspective blindness:** the uncomfortable Risk perspective (over-engineering; robustness-done-heavy reducing robustness) was checked and reshaped the answer (LIGHT options only).
- **Clean-resolution trap:** each resolution refuted its counter on structural grounds (the 3-axis structure is in the user's words; SQLAlchemy-is-already-UoW disproves the repo-everywhere counter; code evidence disproves the design-is-broken counter).
- **Self-reference:** n/a (evaluating a codebase, not the discipline).
- **Saturation:** perspectives saturated; SV1→SV6 delta large (flat-3-options → verified-good-baseline + 3-complementary-cross-grain-payoff-ranked-improvements with the heavyweight region eliminated); anchors span 5 types. 4/4 ambiguities HIGH; 1 OPEN (sequencing — a USER/decomposition call).
- **Verdict: PROCEED.** The design is good (keep it); the deliverable is 3 complementary cross-grain improvements (observability / module-repo+convention / transaction-discipline), ranked by payoff, exactly one repo-flavored, heavyweight region eliminated. Next: Decomposition.
