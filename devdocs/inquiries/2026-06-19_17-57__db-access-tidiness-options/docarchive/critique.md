# Critique — DB-Access Tidiness Options

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_17-57__db-access-tidiness-options/_branch.md` (consume ALL priors: surfacing.md, sensemaking.md, decomposition.md, innovation.md). **Candidates:** E1 (the 3 cross-grain options: observability / module-repo / transaction-discipline + the keep-verdict) · E2 (the 3 unify into one "data-module discipline") · E3 (the 4th ENFORCEMENT grain: lint + commit-guard + query-budget test) · E4 (enforce-don't-adopt) · E5 (zero-structure minimal variant) · E6 (observability-first is SRE-correct). **Critique focus:** E2 (over-engineer / contradict not-repo-only?), E3/E4 (actionable for solo MVP or ceremony?), E5 (too lean — leaves tidy unaddressed?). Ground against real code.

---

## Phase 0 — Dimension Construction

### External-anchor checks (run BEFORE evaluating)

| Claim (candidate) | Anchor | Result |
|---|---|---|
| the 3 wrinkles are real | `auth.py:79` `db.query(User)` ✓ (re-confirmed); `phone.py:106` `db.commit()` ✓; `engine.py:20` `echo=False` ✓ (surfacing) | **CONFIRMED** |
| `ledger.py` is the module-repo exemplar | `services/ledger.py` (sole owner of `Payment` access) | **CONFIRMED** |
| **E3 enforcement is actionable, not novel ceremony** | `test_clarifier_contracts.py::test_code_literal_scan_advisory` — already `rglob`s `src/**/*.py`, skips tests/migrations, warns on a convention violation | **CONFIRMED — the tree-scan-guard pattern ALREADY EXISTS in-repo** |
| "lint-enforced" (E3's wording) | ruff configured rules = E/F/I/UP/B (`pyproject.toml`) | **PARTIAL — ruff can't express "no `db.query` in routers"; enforcement = a scan-test (the existing pattern), NOT a ruff rule** |
| query-budget test is native | SQLAlchemy `before_cursor_execute` event + the existing `conftest.db_session` real-DB seam | **CONFIRMED feasible** |

→ Mechanism-independence: **VALIDATED** (candidates cite real code + an existing in-repo enforcement precedent).

### Dimensions (weighted by purpose-fitness)

| # | Dimension | Weight | What it asks |
|---|---|---|---|
| D1 | **Correctness / Fit** | CRITICAL | does it address the 3 named qualities AND fit sync-SQLAlchemy + the function-based style? |
| D2 | **Honors-constraints** | CRITICAL | not-repo-only · not-a-rewrite · MVP-appropriate (the E2 tension) |
| D3 | **Empirical-grounding** (external anchor) | CRITICAL | are the code + enforcement-mechanism claims TRUE? |
| D4 | **Actionability-for-solo-MVP** | HIGH | cheap to do, not process-heavy ceremony (the E3/E4 risk) |
| D5 | **Completeness** | HIGH | covers all 3 axes (trackable/tidy/robust) (the E5 risk) |
| D6 | **Over-engineering-resistance** (project-risk) | HIGH | avoids indirection SQLAlchemy makes redundant (the E2 risk) |
| D7 | **Durability** | MED | the improvement sticks vs rots (E4's thesis) |

*Project-risk axis (D6) + external-anchor axis (D3) both present and exercised → dimension space spans the failure space (no Axis Absence). No Synthesis Trigger declared by `_branch.md`, so the formal Frame-premise test's trigger isn't met; innovation's Inherited Frame Audit already challenged the "design is good" inherited belief.*

---

## Phase 1 — Fitness Landscape

- **Viable:** options that fit the function-style + honor not-repo-only/not-rewrite + are cheap + grounded + don't over-engineer (E1, E3, E4, E6).
- **Dead:** heavyweight class-repos app-wide / CQRS / a UoW-framework (already eliminated at sensemaking); anything requiring a rewrite.
- **Boundary:** **E2** (the unification — risks over-centralizing the repo-flavored idea / implying a restructure) and **E5** (the minimum — risks leaving the tidy axis partly unaddressed).
- **Unexplored:** the single guarded money-mutation path (innovation's E7) — deferred to the settlement step (the money loop), out of this inquiry's general data-access scope.

---

## Phase 2 — Adversarial Evaluation

### E1 — the 3 cross-grain options + keep-verdict
**Prosecution:** is "keep the design + 3 improvements" too safe — does it under-challenge whether the design is actually fine? **Defense + collision:** the keep-verdict is grounded (session-per-request UoW + ORM=Data-Mapper are idiomatic; surfacing verified it), and the 3 map cleanly to the user's 3 named qualities. Innovation's frame audit already stress-tested "design is good" → "good-but-unguarded," which doesn't overturn it. **SURVIVE** — the core deliverable; caveat: needs E4's enforcement to be durable (carried into E4).

### E2 — the 3 UNIFY into one "data-module discipline" — **focus**
**Prosecution (D6 over-engineering + D2 honors-constraints):** "unify into ONE discipline" risks two failures. (a) Read as "restructure the whole app into per-aggregate modules," it becomes a **rewrite** (violates not-a-rewrite) and **over-centralizes the repo-flavored idea** the user explicitly de-emphasized ("not have to be repo logic") — making the module-repo the *headline/mandate* inverts the user's signal. (b) A grand "unifying discipline" subtly implies the current design *isn't* good, contradicting the verified keep-verdict.
**Defense:** E2 is an *organizing insight* grounded in `ledger.py` (which already exists, function-shaped — NOT class-repos), framed as the direction the tidy axis (S2) grows toward, money-first and incremental, not a mandate.
**Collision → REFINE.** Keep E2 as a **lens/coherence frame + a growth direction**, NOT as "the answer" or a restructure mandate: *"the 3 improvements cohere — `ledger.py` shows the shape of a module that owns-queries + never-commits + is-observable; grow toward it per-domain (money-first), don't retrofit the app."* Demote from "the sharper answer / the 3 unify into ONE discipline" to "the coherence behind the 3 + the optional ceiling." This preserves not-repo-only (the module-repo stays ONE optional rule, not the center) and not-a-rewrite (incremental). *Purpose-fitness: left as a mandate, the candidate would mislead toward a rewrite the user excluded → fix needed; the fix lives in E2's own frame (reframe as direction-not-mandate) → REFINE, not KILL.*

### E3 — the 4th ENFORCEMENT grain — **focus**
**Prosecution (D4 actionability):** is enforcement **process-heavy ceremony** for a solo dev? And the word "lint" overclaims — ruff's configured rules (E/F/I/UP/B) **cannot** express "no `db.query` in routers / no `db.commit()` in services."
**Defense + external anchor (decisive):** the repo **already has the exact enforcement mechanism** — `test_code_literal_scan_advisory()` rglobs the source tree, skips tests/migrations, and *warns* on a convention violation. So a commit-guard and a no-inline-query-in-routers guard = **copy a proven, cheap in-repo pattern** (a scan-test, advisory or failing), not novel ceremony. The query-budget test is native (`assertNumQueries`-style via SQLAlchemy's `before_cursor_execute` + the existing `conftest.db_session` seam).
**Collision → SURVIVE (strong).** E3 is the genuinely-new 4th option AND it's actionable — the enforcement is a copy of an existing repo idiom. *Correction to E3's wording:* enforcement is a **scan-test guard (the existing pattern), not a ruff lint rule** — say "a cheap scan-test" not "lint." Caveat: keep it **advisory-first** (like the existing test) so it doesn't block solo velocity.

### E4 — enforce-don't-adopt
**Prosecution:** is "the wrinkles recur without enforcement" overstated — maybe a solo dev just remembers? **Defense + collision:** the two wrinkles (router-bypass, `phone.py` self-commit) happened *precisely because nothing prevents them* — that's the empirical proof an unenforced convention rots; and enforcement is cheap (E3's scan-test precedent). **SURVIVE.** Caveat: advisory-first enforcement (warn, not block) matches the repo's existing posture and avoids ceremony.

### E5 — zero-structure minimal variant — **focus**
**Prosecution (D5 completeness):** **too lean** — flag (observability) + scan-guards + fix `phone.py` makes queries *visible* and *guarded* but does NOT *centralize* them. The tidy axis (duplication B3, query-location) is only PARTIALLY addressed: the router-bypass guard stops *new* bypass, but existing duplicated inline lookups stay scattered. So E5 delivers trackable + robust + *bypass-guarded*, but not full *centralization*.
**Defense:** for a solo MVP, "visible + guarded" may be sufficient tidy; centralization can grow money-first via `ledger.py`.
**Collision → SURVIVE (as the floor, with the gap named).** E5 is the honest **must-do minimum** (trackable + robust + bypass-guarded), but it must NAME what it defers (query centralization / growing the module-repo). Reframe E5 as **the floor**, E2's module-repo direction as **the ceiling you grow toward**. This is actually the cleanest sequencing: do the floor now, grow tidy over time. *Purpose-fitness: E5 still does its job (a real minimum) with the gap left in, as long as the gap is stated → SURVIVE with the caveat, not KILL.*

### E6 — observability-first is SRE-correct
**Prosecution:** it's a justification, not a standalone option. **Defense + collision:** it correctly reinforces the payoff-ranking (instrument before you restructure) on principle, not just cost. **SURVIVE-as-confirm** (folds into the ranking rationale).

---

## Phase 3.5 — Assembly Check

The survivors assemble into the final deliverable shape — sharper than any single candidate:

> **The design is GOOD — keep it. Here are 3 improvements (payoff-ranked), each paired with a cheap guard so it sticks, with a clear floor and ceiling:**
> 1. **Observability (do first — cheapest, SRE-correct):** a flag-gated query log + a query-count test.
> 2. **Transaction-discipline (robust):** fix `phone.py`'s self-commit; "services never commit" + a money-mutation lock convention.
> 3. **Centralization (tidy — grow over time):** the module-repo direction (`ledger.py` is the template), money-first.
> **The 4th, cross-cutting move (E3/E4 — the genuine addition): ENFORCE each with a cheap scan-test guard** (copy the existing `test_code_literal_scan_advisory` pattern — advisory-first), because the wrinkles recur otherwise.
> **Floor (E5):** observability + the guards + fix `phone.py` (do now). **Ceiling (E2, REFINEd):** the module-repo as the *coherence + growth direction*, NOT a rewrite or a mandate.

Emergent value: the assembly converts "3 options + a unification + a 4th option" into **"3 ranked improvements + a cheap enforcement wrapper + a floor/ceiling sequencing"** — preserving the user's "3 suggestions" framing and not-repo-only, while delivering innovation's real contribution (enforcement makes it durable). **Assembly SURVIVES** — the deliverable structure for the finding.

---

## Phase 3 — Verdicts (summary)

| Candidate | Verdict | Constructive output |
|---|---|---|
| **E1** the 3 options + keep-verdict | **SURVIVE** | the core; pair with E4's enforcement for durability |
| **E2** unify into one discipline | **REFINE** | demote from mandate to **coherence-frame + growth-direction** (ledger.py is the template); preserves not-repo-only + not-a-rewrite |
| **E3** the 4th ENFORCEMENT grain | **SURVIVE (strong)** | actionable — **copy the existing scan-test pattern**; say "scan-test guard," not "ruff lint"; advisory-first |
| **E4** enforce-don't-adopt | **SURVIVE** | grounded (the wrinkles prove it); advisory-first to avoid ceremony |
| **E5** zero-structure minimum | **SURVIVE (the floor)** | name the deferred gap (centralization); frame as floor vs E2's ceiling |
| **E6** observability-first SRE-correct | **SURVIVE-as-confirm** | folds into the payoff-ranking rationale |

---

## Phase 4 — Coverage + Convergence + Telemetry

**Coverage map:** 6 candidates evaluated; the 3 focus candidates (E2, E3/E4, E5) given multi-axis prosecution (over-engineering / actionability / completeness) + external-anchor checks; all claims grounded against real code + an existing in-repo enforcement precedent.

**Signal: TERMINATE with ranked survivors** (the candidates were 5-test-cycled at Innovation; Critique confirms + corrects rather than overturns).

**Ranked survivors:**
1. **The Assembly** (3 ranked improvements + cheap enforcement wrapper + floor/ceiling) — the deliverable.
2. **E3/E4** (the enforcement grain — the genuine 4th-option addition, upgraded by the in-repo precedent).
3. **E1** (the 3 options) · **E5** (the floor) · **E6** (the ranking rationale).
4. **E2** (REFINEd — the coherence-frame + growth-direction, not a mandate).

**Convergence Telemetry:**
- **Dimension coverage:** COMPLETE — default + project-risk (D6) + external-anchor (D3, exercised).
- **Adversarial strength:** **STRONG** — a substantive REFINE on E2 (demote-from-mandate), a wording-correction + actionability-upgrade on E3 (scan-test not lint), a gap-naming on E5; not a rubber-stamp; the core survived, so not nitpicking.
- **Landscape stability:** **STABLE** — confirms-and-sharpens Innovation; no candidate overturned.
- **Clean SURVIVE exists:** **YES** — E1, E3, E4 survive with no critical-dimension caveats.
- **Mechanism-independence:** **VALIDATED** (external anchors throughout — the wrinkles, `ledger.py`, and the decisive `test_code_literal_scan_advisory` precedent).
- **Failure modes observed:** **none** — not Rubber-Stamping (real REFINE + corrections), not Nitpicking (core + most candidates survive), not Wrong-Dimensions/Axis-Absence (project-risk + external-anchor axes present and exercised), not External-Grounding-Absence (anchors checked).

**Output: PROCEED.** The design is good (keep it); the deliverable = 3 payoff-ranked improvements + a cheap enforcement wrapper (the genuine 4th-option, proven actionable by an existing repo test pattern) + a floor/ceiling sequencing; E2's unification is REFINEd to a coherence-frame-and-direction (not a rewrite mandate), preserving not-repo-only.
