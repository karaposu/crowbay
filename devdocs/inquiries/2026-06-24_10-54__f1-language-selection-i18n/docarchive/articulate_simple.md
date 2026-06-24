# Articulate-Simple — F1 language-selection / i18n deep-dive

## User Input

> Phase I — Onboarding after /start (three screens, two are new)
> F1 · Language selection — NEW, the first screen after /start.
>
> Inline quick options: 🇬🇧 English · 🇹🇷 Türkçe · 🇷🇺 Русский. One tap.
> Persist per user; everything after is shown in the chosen language.
> Implication: this introduces i18n. Every user-facing string (texts.py) becomes keyed per-language, and the chosen language must be stored. Foundational and wide-reaching — touches all copy. Decision needed: store language on the backend account (so bot + web/admin agree) or bot-side only.
>
> lets dive deep into this one, what it implies, what it should change etc.
>
> ---
> CONTEXT (the territory): deep-dive on finding F1 from `devdocs/scoped/1/refine1/initial.md` (first-run pilot findings for Crowdjump, a Telegram P2P task marketplace). Investigative + design. Current state: aiogram bot (`src/bot/`); `start.py:cmd_start` → `ensure_account` → `texts.WELCOME` + `main_menu()`; ALL bot copy lives in `src/bot/texts.py` as module-level English string constants referenced as `texts.NAME` across every flow; NO language field on the account; no i18n layer; other surfaces = `fe/` (member web) + `fe-admin/` (staff); some user-facing strings originate server-side (FastAPI errors, notifications). Open: storage locus (backend account vs bot-side), scope (bot-only / bot+server / whole-product), mechanism (dict vs library vs aiogram-i18n middleware), detect-vs-select (`from_user.language_code` exists), the 3 languages (EN/TR/RU), translation sourcing, persistence. Negative spec: not a trivial dict-add; don't pre-commit storage; don't ignore `language_code` or server-side strings; don't translate everything now (design, not implementation).

---

## Stage 1 — Itemize

**count = 1**

- **Item I1:** "Deep-dive into F1 (language selection / i18n): what it implies, what it should change, etc. — including the named decision of where the chosen language is stored (backend account vs bot-side only)."

*Keep-together rationale:* "what it implies" and "what it should change" read as two facets of a **single** deep-dive deliverable, not two independent work items; the "etc." marks an open-ended single exploration. Asymmetric-failure bias → one item.

---

## Item I1 — articulation

### Stage 2 — Meta-questions + MQA

**MQ1 (verdict-axis) — "What is the user asking for?"**
Answer — *identified-ambiguities-list:*
`[ implications-analysis (the blast radius — what i18n touches) / architecture-design (how i18n should be structured: storage locus + mechanism + scope) / decision-resolution (settle the named backend-account-vs-bot-side choice) / concrete-change-spec (enumerate what changes: texts.py refactor, account field, selection flow) / combination-of-all (a "deep-dive" spanning implications→design→decision→change-list) ]`

**MQ2 (context-need axis) — "What context does the response need that isn't in the statement?"**
Answer — *identified-ambiguities-list:*
- **verdict sub-axis:** `[ the current texts.py structure + EVERY texts.NAME call site (the real blast radius); the backend account/data model (where a language field would live); the server-side user-facing string inventory (FastAPI error details, notifications); whether fe/ + fe-admin are in scope; the F2/F3 onboarding copy that also needs localizing ]`
- **kinds sub-axis:** `[ code-structure (string sites + refactor surface); data-model (account schema + migration); product-roadmap (is i18n a pilot blocker or a post-pilot foundation); translation-sourcing (who writes TR/RU) ]`
- **stance sub-axis:** `[ pilot-minimal (just enough for the imminent EN/TR/RU pilot, fastest path) vs durable-foundation (full extensible i18n architecture); solo-founder / pre-launch resource reality ]`

**MQ3 (intent-axis, WHAT) — "What is the user trying to accomplish?"**
Answer — *identified-ambiguities-list:*
`[ understand-the-blast-radius (size the work before committing) / settle-the-architecture (decide locus + mechanism + scope so work can start) / produce-an-implementable-design (decisions + concrete change-list, ready to hand off) / begin-the-refactor-itself (the endpoint is the texts-layer rework, not a doc) ]`

**MQ4 (boundary-axis) — "What is the user explicitly excluding?"**
Answer — *identified-ambiguities-list:*
`[ excludes: writing the actual TR/RU translations now; excludes: the full implementation / coding pass; excludes: F2–F6 (this is the F1 deep-dive only); possibly-excludes: the fe-admin staff dashboard (operators may not need member-language i18n) — in/out unclear; possibly-excludes: languages beyond EN/TR/RU for now ]`
*(Routing note, Edge 2: "not the implementation / not the translations" is stated in-context → intrinsic exclusion, surfaced here at MQ4.)*

**MQA — reconcile / surface / ALIGNED:**
**reconcile.** MQ1 (analysis / design / decision / change-spec) and MQ3 (understand / settle / design / refactor) span the **same joint axis: the action-depth of the deep-dive output along the gradient `analyze-implications → settle-architecture-decisions → produce-implementable-design → begin-implementing`.** The two MQ sets are folded onto this depth axis. (Related but not folded: MQ2's stance sub-axis — *pilot-minimal vs durable-foundation* — modulates *how much* architecture the chosen depth commits to, but is a distinct scope/stance axis, left surfaced.)

### Stage 3 — Deconstruct + MultiDepth

**Deconstruct — tuple `(deliverable, kinds, bounds)`:**
- **deliverable:** an analysis + design document (a deep-dive report) — investigative + design, *not* code.
- **kinds:** implications/blast-radius map · architecture options · decision surfacing (storage locus · mechanism · scope boundary · detect-vs-select) · change-inventory (what-touches-what) · recommendation(s).
- **bounds:** F1 (language selection / i18n) only; the **bot** as primary surface; design-not-implementation; the named storage decision is **in**-bounds; actual translations + the full coding pass are **out**-of-bounds.
- *Late-split check:* the tuple is multi-faceted (implications + design + decision + change-list) but the facets cohere as **one** deep-dive document → no late-split; count stays 1.

**MultiDepth — literal-statement (non-contaminating):**
"Dive deep into F1 — language selection as the first screen after `/start` (EN/TR/RU one-tap, persisted per user, all subsequent copy shown in the chosen language) — what it implies and what it should change, including the named decision of storing language on the backend account (shared by bot + web/admin) versus bot-side only."

**MultiDepth — identified-purpose-motivation-ambiguities (WHY-axis):**
*identified-ambiguities-list:*
`[ engineering-prudence (get the foundation right BEFORE it's wired everywhere — avoid a costly retrofit) / market-reach (actually serve TR + RU-speaking users; founder-authentic — the audience is multilingual) / decision-unblocking (the storage locus is named "decision needed" — resolve what's blocking progress) / resource-budgeting (size the solo-founder cost/time before committing) ]`

### Stage 4 — Rephrase — considered articulations

(Bounded by: deliverable = deep-dive analysis/design doc · aggregated ambiguities = action-depth + scope + storage-locus + mechanism + stance · NOT-list = no translations / no full-impl / F1-only · substrate = warm project context.)

1. **Implications-first:** "Map the full blast radius of i18n — every `texts.NAME` site, the account model, the server-side strings, the other frontends — and *size* the work, without yet deciding the architecture." *(depth = analyze)*
2. **Architecture-decision:** "Settle the i18n architecture — the storage locus (backend account vs bot-side), the mechanism (hand-rolled dict vs gettext/Babel vs aiogram-i18n/Fluent middleware), and the scope boundary (bot-only / bot+server / whole-product) — with a recommendation." *(depth = decide)*
3. **Implementable-design:** "Produce a hand-off design — the architecture decisions PLUS the concrete change-list (texts.py → keyed structure, the language keyboard, the account field + migration, the select+detect flow) — ready for implementation." *(depth = design)*
4. **Decision-resolution-first:** "Resolve specifically the named choice — store language on the backend account (shared with web/admin/server strings) vs bot-side only — and let that one decision drive the rest of the design." *(MQ1 decision-axis lead)*
5. **Stance-framed (minimal vs durable):** "Contrast a pilot-minimal i18n (just enough for the EN/TR/RU pilot, bot-only, fastest path) against a durable-foundation i18n (whole-product, library-based, extensible), and recommend which to build now." *(MQ2 stance-axis)*

---

## Statement-level bundle

- **Itemize count:** 1
- **Per-item identifiers:** I1
- **Self-check (LAYER 1, single LIGHT pass):** Mode 1 not-fired · Mode 2 not-fired · Mode 3 not-fired · Mode 4 not-fired · Mode 5 not-fired (MQ2 has verdict+kinds+stance) · Mode 6 not-fired · Mode 7 not-fired (all answers 2-shape) · Mode 8 not-fired (MQ3 = WHAT endpoints, MultiDepth = WHY motivations, no conflation) · Mode 9 not-fired (variants preserve shape, span ambiguities, exclude NOT-list vocab, within substrate). **Zero fires.**
- **Perceived friction:** low.

## Self-assessment verdict

**HIGH-PROCEED**
