# Innovation — F1 i18n: betterments + risk frontier

## User Input

> Framer-weighted/contrarian innovation on the SETTLED i18n spine (M1, 10 pieces). Don't re-open the spine; operate on the betterment + risk frontier. Seeds: the zero-friction inversion, the RU/TR plural-grammar trap, missing pieces (change-language path, completeness guard), the unified accessor, catalog extensibility, copy-growth extrapolation. Test each; assembly check; feed Critique + the finding. [Full grounding in the branch + sensemaking + decomposition.]

**Methodology-mode:** Framer-weighted (inherited — the spine is settled; value is in challenging/de-risking). *Alternative considered:* Standard-default (balanced) → would surface more "new feature" novelty, less assumption-stress. *Decision:* keep Framer-weighted, but run Generators too (Domain-transfer for the plural trap; Absence-recognition for gaps). The spine is NOT a candidate here.

---

## Generate + Test (per candidate)

### I1 — The RU/TR plural-grammar trap *(Domain Transfer → correctness)* ⭐
**Generate (transfer linguistics):** the accessor renders `.format` templates like `"{num_jumpers} Jumper(s)"`, `"…afford at most {max_affordable} Jumpers"`, `"{deadline_days} days"`, `"{shown} of {total}"`. **Russian has 3 numeric plural forms** (1 файл / 2–4 файл**а** / 5 файл**ов**) chosen by a non-trivial rule; **Turkish takes NO plural suffix after a numeral** ("5 görev", never "5 görevler") and agglutinates case suffixes with vowel harmony. A single `.format` slot **cannot** produce correct RU count grammar.
**Test:**
- *Novelty* HIGH — sensemaking framed dict-vs-library as a **scale** call; this reframes it as a **correctness** call, specific to RU counts. New.
- *Scrutiny-survival* — Counter: "founder is TR-native + writes idiomatic TR → no TR problem; and the existing copy is already **label-style** (`Budget: {n} USDT`, `{n} Jumper(s) × …`) which mostly dodges agreement." **Defense:** true for TR (rephrasable) and true that the copy style already dodges most cases — but RU forms like "5 файлов vs 2 файла" are genuinely unreachable from one template. **Survives, scoped to RU count-nouns.**
- *Fertility* — opens a copy-style guideline + an optional `plural(n, lang)` helper / Fluent-ICU graduation.
- *Actionability* HIGH — two concrete moves: (a) **pilot dodge** — keep the existing label-style ("Jumpers: {n}", "Count: {n}") in TR/RU copy, avoiding number-prefixed inflected nouns; (b) add plural support (a `plural()` helper or Fluent) only where unavoidable.
- *Mechanism-independence* — also reachable via Critique (template review) + Constraint-manip ("render N langs correctly"). Robust.
**Verdict: ACTIONABLE.** Fold in as a named risk + the dodge-guideline; the dict stays viable **because** the copy is already label-style. Elevates dict-vs-Fluent from scale→correctness, but the dodge defuses it for the pilot.

### I2 — The zero-friction inversion *(Inversion, depth-iterated)*
**Generate:** L1 picker-as-first-screen → picker-as-override. **L2 (system):** the picker is *never* a screen — `language_code` auto-sets the language; a quiet **"🌐 change language"** (Profile button + `/lang`) handles the rest → **zero-screen onboarding** for the majority. L3 (per-message adaptive) → rejected (language is a stable per-user setting; over-engineering).
**Test:**
- *Scrutiny-survival* — **Counter (defends the founder's F1):** for a **TR/RU audience whose phones may default to English**, `language_code` auto-detect would **mis-default many users**, and an explicit picker is a *trust signal* ("this bot speaks your language") + teaches multilinguality. **The inversion does NOT dominate** — it's a real friction-vs-explicitness/trust trade, and this specific audience tilts toward explicit. Survives as an **option**, not a winner.
- *Fertility* — forces the change-affordance (I3), which is needed regardless.
- *Mechanism-independence* — also via Constraint-manip REMOVE ("picker needn't be a screen").
**Verdict: DEFERRED-to-founder.** Present both; robust sub-finding either way = **`language_code`-seed the default**. (Do not unilaterally drop the founder's picker.)

### I3 — The missing change-path + the completeness guard *(Absence Recognition: patch + redesign)* ⭐
**Generate — patch-level absence:** the plan picks language at /start (P6) but has **no post-onboarding change path**; `PROFILE_TEMPLATE` has no language row. → add a Profile **"🌐 Change language"** button + `/lang`.
**Generate — redesign-level absence:** a **catalog-completeness guard** — a test asserting `keys(EN) == keys(TR) == keys(RU)`. The fallback (missing key → EN) is **silent**, so as F2–F6 copy grows, a forgotten TR/RU key becomes an **English island that rots back in** invisibly. A one-line test is cheap insurance.
**Generate — pre-choice copy:** before language is known, the picker is shown **trilingually / native-named** ("English · Türkçe · Русский" + flags) — the universal self-evident pattern.
**Test:**
- *Scrutiny-survival* — change-path clearly needed (mis-taps, mis-defaults). Completeness-guard counter: "51 keys, just eyeball it" → **fails structurally** because copy GROWS and the fallback is SILENT; eyeballing degrades, a test doesn't. Survives.
- *Mechanism-independence* — the guard also falls out of Extrapolation (I6) → convergent.
**Verdict: ACTIONABLE.** Add **P11 (change-language affordance)** + **P12 (catalog-completeness test)** to the plan; settle pre-choice copy = trilingual/native-names.

### I4 — Unify the render call *(Combination)*
**Generate:** one `render(key, user, **fmt)` for bot + server + notifications.
**Test:** the bot middleware already resolved `lang` (wants `t(key, lang)`); the server has a `user` (wants `render(key, user)`). Forcing one signature couples the bot to a user object it doesn't hold (it has telegram_id + cached lang). **Refine, don't unify:** keep a pure **core `t(key, lang, **fmt)`**; the server adds a thin wrapper `render(key, user) = t(key, user.language)`.
**Verdict: REFINED** (design clarification — core `t()` + thin server adapter; don't over-unify).

### I5 — Catalog extensibility *(Constraint-Manip — ADD)*
**ADD "a 4th/5th language later":** the keyed catalog (`key → {en,tr,ru}`) stays cheap — add a lang = add a column + run P12 to find gaps. **REMOVE "picker must be a screen"** → I2. **Verdict: CONFIRMS the spine** — the keyed catalog scales to N langs cheaply (vs per-lang code branches); reassures the dict choice isn't a dead end.

### I6 — Copy-growth rot *(Extrapolation)*
**Extrapolate:** 75 keys → ~150+ (F2–F6) → beyond; the every-key-in-every-lang invariant rots silently. **Converges with I3's P12.** **Verdict: reinforces I3** — 3 mechanisms (absence + extrapolation + constraint) now point at the completeness guard → HIGH confidence it's necessary, not optional.

---

## Assembly Check — emergent architecture

The survivors compose into **the spine + 2 additive pieces + 1 refinement + 1 founder-decision + 1 risk-guideline**:

- **P11 · change-language affordance** (Profile button + `/lang`) — I3.
- **P12 · catalog-completeness test** (`keys(EN)==keys(TR)==keys(RU)`) — I3+I6 convergent.
- **Refinement:** core `t(key, lang)` + thin server `render(key, user)` wrapper — I4.
- **Founder-decision surfaced:** picker-as-screen vs auto-detect+change-affordance — I2 (seed-the-default either way).
- **Risk-guideline:** keep TR/RU copy **label-style** (dodge number-prefixed inflected nouns); add plural support only where unavoidable — I1.

**Emergent insight (the compose):** **P11 is the lynchpin that de-risks the I2 inversion.** If changing language is always 2 taps away, a `language_code` mis-default is *cheaply reversible* — which lowers the cost of auto-detect-first and tilts the founder's UX call toward zero-friction onboarding **without losing the safety net**. So even if the founder keeps the explicit picker, **P11 should be built regardless**, and it quietly makes the lighter onboarding option safe.

The spine itself was **stress-tested, not reopened**: I5 confirmed N-language extensibility; I1 found the one real correctness edge (RU counts), defused by the existing copy style. No candidate destabilized M1.

---

## Telemetry

- Generators applied: **4/4** (Combination I4, Absence-recognition I3, Domain-transfer I1, Extrapolation I6). Framers: **3/3** (Inversion I2 depth-iterated, Constraint-manip I5 both directions, Lens-shift — implicit in the founder-UX-call framing of I2).
- Convergence: **YES** — the completeness guard (P12) reached by 3 mechanisms (absence + extrapolation + constraint) → high confidence; the change-affordance (P11) by 2.
- Survivors tested (5 tests each): I1 ACTIONABLE, I3 ACTIONABLE, I4 REFINED, I5 CONFIRMS, I6→I3; I2 DEFERRED-to-founder.
- Failure modes checked: no single-mechanism trap (6 mechanisms); no premature evaluation (generate-then-test); survival-bias guard — kept the uncomfortable I2 (challenges the founder's explicit F1) + the I1 correctness catch rather than only safe additive ideas.
- **Verdict: PROCEED** — 2 additive pieces (P11/P12), 1 refinement (core-t + server-wrapper), 1 founder-decision (picker vs auto-detect, de-risked by P11), 1 risk-guideline (RU/TR label-style copy). All feed Critique + the finding; the spine survived stress-testing intact.
