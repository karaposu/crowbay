# Decomposition — DB-Access Tidiness Options

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_17-57__db-access-tidiness-options/_branch.md` (+ prior `surfacing.md`, `sensemaking.md`)

**The whole (from SV6):** the deliverable = a **baseline verdict** (the design is good — keep it) **+ 3 complementary, independently-adoptable, cross-grain improvements** (trackable / tidy / robust), ranked by effort-vs-payoff.

---

## 1. Coupling Map

**Elements:** V (the baseline verdict) · S1 (observability) · S2 (module-repo + thin-router convention) · S3 (transaction + concurrency discipline).

**Coupling (if I change A, must B change?):**
- **V → S1/S2/S3** — one-way framing. V ("design good, keep it") frames all 3 as *compounding* improvements, not replacements. Changing an S doesn't change V. LOW.
- **S1 ↔ S2** — LOW. Query-counting (S1) instruments at the engine/session level (a global event listener); centralizing queries (S2) is about where they live. Independent. (Weak non-blocking synergy: S2 gives S1 fewer places to look — but S1 doesn't *need* S2.)
- **S1 ↔ S3** — NONE. Logging vs commit-ownership are unrelated mechanisms.
- **S2 ↔ S3** — WEAK compose. Both touch "where DB ops live," but address different things (query *location* vs commit *ownership*). A query-owning module is a natural place to also enforce "no commit here" — they compose, but neither requires the other.

**The dominant structure:** **one verdict + three loosely-coupled improvements.** This is a LOW-coupling whole — the cutting is obvious (each axis is its own piece). The decomposition's real work is therefore NOT "where to cut" (the 3 are naturally separate, confirming sensemaking's "independently-adoptable") but **the dependency/payoff ORDER** that sensemaking left OPEN.

---

## 2. Boundaries (top-down) + 3. Validation (bottom-up)

**Boundaries:** V | S1 | S2 | S3 — cut at the quality-axis seams (each addresses a distinct axis; low cross-traffic).

**Bottom-up atom check:** S1 atoms (echo-flag, query-count test helper) all = observability; S2 atoms (module-ownership rule, thin-router rule, lint) all = centralization; S3 atoms (no-commit rule, `unit_of_work()` helper, lock convention) all = transaction-discipline; V = the keep-verdict. **No atom splits across pieces; no cross-cluster atom.** Top-down and bottom-up agree → **HIGH confidence.**

---

## 4. Question Tree (the 4 pieces)

**V — "Is the current data-access design good — keep or replace?"**
*Verify:* a grounded verdict = **KEEP**, with evidence (session-per-request Unit-of-Work in `get_db`; ORM = Data-Mapper / Session = UoW — idiomatic; the issues are **3 local wrinkles, not architectural rot**); the 3 improvements framed as compounding on the kept baseline, not replacing it.

**S1 — "How do we make queries TRACKABLE?"** (tooling grain)
*Verify:* a flag-gated SQL echo/logging seam (a SQLAlchemy `engine` event listener); a **test-time helper asserting query-count** (catches N+1 regressions); zero refactor; advantages + downsides stated.

**S2 — "How do we make queries TIDY (centralized + layered)?"** (convention + module grain)
*Verify:* the **module-repository discipline** (one module owns each aggregate's queries — generalize `ledger.py`); the **thin-router rule** (routers never inline-query — fix `auth.py:79`, `users.py:23,42`); a "no `db.query` outside its owning module" convention + optional lint; adoptable **per-domain (money-first)**; advantages + downsides stated.

**S3 — "How do we make the data path ROBUST (transaction + concurrency discipline)?"** (transaction-discipline grain)
*Verify:* the **"services never commit; the request boundary (`get_db`) owns the commit"** rule (fix `phone.py:106`); an explicit **`unit_of_work()` context manager** for the non-request callers (scripts/bot/seed); a **"money mutations take `with_for_update`"** convention; kept **LIGHT** (a rule + a small helper, NOT a framework); advantages + downsides stated.

*(The effort-payoff RANKING is not a 5th question — it is the Dependency Order, §6, which resolves sensemaking's one OPEN.)*

---

## 5. Interface Map

| Source → Target | What flows | Direction | Assumptions-not-data check |
|---|---|---|---|
| **V → S1/S2/S3** | the framing ("design good; compound, don't replace") | one-way | the 3 assume NO rewrite — they layer on the kept baseline. Holds (all incremental). |
| **S2 → S1** | fewer instrumentation points after centralization | one-way (weak) | **S1 assumes it instruments GLOBALLY** (engine/session event listener) → works with or without S2 → non-blocking. ✓ |
| **S2 ↔ S3** | a query-owning module is a natural "no-commit" enforcement site | weak (compose) | **neither requires the other** — S3's no-commit rule is universal (all services); S2's centralization doesn't need the commit rule. Compose, don't depend. ✓ |
| **S1 ↔ S3** | — | none | independent mechanisms (logging vs commit-ownership). |

**No hidden coupling:** each S instruments a *different* mechanism (logging / query-location / commit-ownership); the assumptions (S1-global, S3-universal) confirm independence.

---

## 6. Dependency Order (resolves the OPEN: the effort-payoff ranking)

**No hard dependencies** — all 3 are independently adoptable (the order is a *recommendation by payoff-per-effort*, not a constraint). V is delivered first in the writeup (it frames the 3) but requires zero work.

**Recommended sequence — V → S1 → S3 → S2:**
1. **S1 (observability) — FIRST.** Cheapest (hours: a flag + a test helper), highest immediate tracking payoff, zero refactor. It also **makes S2/S3's effects measurable** (query-count before/after), so it de-risks the other two. Best payoff-per-effort.
2. **S3 (transaction-discipline) — SECOND.** Small (fix `phone.py` + a context manager + document the rule), high robustness payoff (uniform commit boundary; hardens the money path), and **it scales in value as real money lands** (phase-weighting).
3. **S2 (module-repo + convention) — THIRD.** Most effort + most diffuse (incremental migration of inline queries + ongoing review-discipline), high tidiness payoff — but **already partially done** (`ledger.py`), so "third" = "keep generalizing the pattern you started," money-first.

**Parallel slack:** all 3 are technically parallel (no hard deps); the weak synergy (S1 makes S2/S3 measurable) is the only reason to prefer S1-first beyond raw payoff.

---

## 7. Self-Evaluation

**Minimum (3):**
- **Independence — PASS.** Each suggestion is independently adoptable (low-coupling map + the assumptions check: S1 instruments globally, S3's rule is universal, S2 is per-domain). V stands alone.
- **Completeness — PASS.** The 4 pieces cover the whole deliverable: the "is it good" verdict (V) + the user's 3 named quality-axes (trackable S1 / tidy S2 / robust S3). Nothing falls through.
- **Reassembly — PASS.** V (keep) + S1 + S2 + S3 + the payoff-ranking = the full deliverable ("the design is good; here are 3 ranked complementary improvements with pros/cons"). Determination-mechanism check: the grain choice was resolved at sensemaking (cross-grain, fixed) — no runtime determination left to address. N/A.

**Full (4 more):**
- **Tractability — PASS.** Each piece is a single-pass answer (a suggestion + pros/cons); V is a one-paragraph verdict.
- **Interface clarity — PASS.** Interfaces are weak + explicit; no hidden coupling (assumptions checked: S1-global, S3-universal, S2↔S3 compose-not-depend).
- **Balance — PASS (informative imbalance).** S2 is heaviest (migration + ongoing discipline), S1 lightest (hours), V tiny. The imbalance is the POINT — the payoff-ranking surfaces it (cheap-first S1, heavy-last S2). Not a flaw.
- **Confidence — HIGH.** Top-down (4 axis-aligned pieces) + bottom-up (atoms group cleanly) agree; the boundary is clean (the quality-axis seams).

**Heaviest piece / Innovation focus:** the **weak synergies** — could S1+S2+S3 assemble into a single unified "data-access discipline" (a module that *owns* its queries [S2], *never commits* [S3], and is *instrumented* [S1]) that is more than the sum? And is there a **4th option** the cross-grain framing misses? Both for Innovation. Failure modes checked: premature-decomp (no — sensemaking first), wrong-boundaries (no — cut at low-coupling axis seams), hidden-coupling (checked — assumptions confirm independence), missing-pieces (no — reassembly holds; V covers the "is it good" half), over-decomp (no — 4 for a 3-ask + verdict), ignoring-deps (no — the payoff order + parallel slack are explicit), imbalanced (mild + informative — surfaced by the ranking). **Verdict: PASS (7/7).**
