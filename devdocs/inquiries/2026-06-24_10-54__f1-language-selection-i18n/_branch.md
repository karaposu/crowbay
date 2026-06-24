# Branch: F1 — language-selection / i18n deep-dive

## Source Input

[The user's raw request, preserved verbatim. Also lives in `articulate_simple.md`'s `## User Input` section; both copies are authoritative for transcription audit.]

```text
Phase I — Onboarding after /start (three screens, two are new)
F1 · Language selection — NEW, the first screen after /start.

Inline quick options: 🇬🇧 English · 🇹🇷 Türkçe · 🇷🇺 Русский. One tap.
Persist per user; everything after is shown in the chosen language.
Implication: this introduces i18n. Every user-facing string (texts.py) becomes keyed per-language, and the chosen language must be stored. Foundational and wide-reaching — touches all copy. Decision needed: store language on the backend account (so bot + web/admin agree) or bot-side only.

lets dive deep into this one, what it implies, what it should change etc.
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-24_10-54__f1-language-selection-i18n/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** I1
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none

## Question

**Item I1 (literal-statement, non-contaminating):** Dive deep into F1 — language selection as the first screen after `/start` (EN/TR/RU one-tap, persisted per user, all subsequent copy shown in the chosen language) — what it implies and what it should change, including the named decision of storing language on the backend account (shared by bot + web/admin) versus bot-side only.

**What kind of ask this carries (MQ1 verdict-axis — preserved as ambiguities, not chosen):**
- an **implications-analysis** (the blast radius — what i18n touches), and/or
- an **architecture-design** (how i18n should be structured: storage locus + mechanism + scope), and/or
- a **decision-resolution** (settle the named backend-account-vs-bot-side choice), and/or
- a **concrete-change-spec** (enumerate what changes: `texts.py` refactor, account field, selection flow), and/or
- a **combination** spanning implications → design → decision → change-list (a full "deep-dive").

**What action-endpoint is plausible (MQ3 intent-axis, WHAT — preserved as ambiguities):**
- **understand-the-blast-radius** (size the work before committing), or
- **settle-the-architecture** (decide locus + mechanism + scope so work can start), or
- **produce-an-implementable-design** (decisions + concrete change-list, ready to hand off), or
- **begin-the-refactor-itself** (the endpoint is the texts-layer rework, not a doc).

*(MQA reconcile: MQ1 and MQ3 fold onto one joint axis — the **action-depth** of the output along `analyze-implications → settle-architecture → produce-implementable-design → begin-implementing`. The pipeline should hold this depth open and serve the deep-dive across it, leaning to the design/decision depth the word "deep-dive" implies while not pre-collapsing to "start coding.")*

## Goal

**Deliverable shape (Deconstruct tuple):** an **analysis + design document** (a deep-dive report) — investigative + design, *not* code. Its kinds: implications/blast-radius map · architecture options · decision surfacing (storage locus · mechanism · scope boundary · detect-vs-select) · change-inventory (what-touches-what) · recommendation(s). Bounds: **F1 / i18n only**; the **bot** as the primary surface; design-not-implementation; the named storage decision **in**-bounds.

**Motivations a good answer might serve (MultiDepth WHY-axis — preserved as ambiguities, not chosen):**
- **engineering-prudence** — get the foundation right BEFORE it's wired everywhere; avoid a costly retrofit.
- **market-reach** — actually serve TR + RU-speaking users (founder-authentic; the audience is multilingual).
- **decision-unblocking** — the storage locus is named "decision needed"; resolve what's blocking progress.
- **resource-budgeting** — size the solo-founder cost/time before committing.

A strong answer should serve at least one of these — most likely the engineering-prudence + decision-unblocking pair (get the architecture right and settle the named decision), without losing the market-reach *why*.

**Context the answer needs that isn't in the raw input (MQ2 context-need — preserved as ambiguities):**
- **verdict:** the current `texts.py` structure + EVERY `texts.NAME` call site (the real blast radius); the backend account/data model (where a language field would live); the server-side user-facing string inventory (FastAPI error details, notifications); whether `fe/` + `fe-admin` are in scope; the F2/F3 onboarding copy that also needs localizing.
- **kinds:** code-structure (string sites + refactor surface); data-model (account schema + migration); product-roadmap (is i18n a pilot blocker or a post-pilot foundation); translation-sourcing (who writes TR/RU).
- **stance:** pilot-minimal (just enough for the imminent EN/TR/RU pilot, fastest path) vs durable-foundation (full extensible i18n architecture); solo-founder / pre-launch resource reality.

**Negative spec — what would explicitly fail (MQ4 boundary exclusions):**
- excludes **writing the actual TR/RU translations now**;
- excludes the **full implementation / coding pass**;
- excludes **F2–F6** (this is the F1 deep-dive only);
- *possibly-excludes* the **fe-admin staff dashboard** (operators may not need member-language i18n) — in/out unclear, to be resolved in the dive;
- *possibly-excludes* **languages beyond EN/TR/RU** for now.

## Considered Articulations

**Item I1 — the F1 / i18n deep-dive:**
1. **Implications-first** — Map the full blast radius of i18n (every `texts.NAME` site, the account model, the server-side strings, the other frontends) and *size* the work, without yet deciding the architecture. *(depth = analyze)*
2. **Architecture-decision** — Settle the i18n architecture: storage locus (backend account vs bot-side), mechanism (hand-rolled dict vs gettext/Babel vs aiogram-i18n/Fluent middleware), and scope boundary (bot-only / bot+server / whole-product), with a recommendation. *(depth = decide)*
3. **Implementable-design** — Produce a hand-off design: the architecture decisions PLUS the concrete change-list (`texts.py` → keyed structure, the language keyboard, the account field + migration, the select+detect flow), ready for implementation. *(depth = design)*
4. **Decision-resolution-first** — Resolve specifically the named choice (backend account vs bot-side storage) and let that one decision drive the rest of the design. *(MQ1 decision-axis lead)*
5. **Stance-framed (minimal vs durable)** — Contrast a pilot-minimal i18n (just enough for the EN/TR/RU pilot, bot-only, fastest path) against a durable-foundation i18n (whole-product, library-based, extensible), and recommend which to build now. *(MQ2 stance-axis)*

## Scope Check

**Question covers goal: YES.** The question (deep-dive into F1 / i18n — implications + what-should-change + the storage decision) maps onto the goal's deliverable bounds (analysis + design doc, F1/i18n only, bot-primary, design-not-implementation). IN-scope (Deconstruct bounds): the i18n blast-radius, the architecture options, the storage-locus decision, the change-inventory, recommendations. OUT-of-scope (MQ4): the actual translations, the full coding pass, F2–F6.

**Specific-vs-pattern check:** the user scoped explicitly to "this one" (F1). The inquiry addresses **F1's i18n design as the unit** — but note that *within* F1, "i18n" already **is** the broader pattern (the architecture generalizes across all copy + potentially the whole product); the dive should treat the architecture at the pattern level (extensible, not hard-wired to exactly EN/TR/RU) while staying bounded to F1 as the triggering feature. Not widened to F2–F6.

*(Layer Commitment: omitted — the inquiry targets a product feature's i18n design, not a discipline / protocol / framework artifact for from-scratch redefinition. Synthesis Trigger: omitted — the dive consumes one prior finding (refine1 F1) as context, not a roll-up of 2+ prior inquiry outputs.)*
