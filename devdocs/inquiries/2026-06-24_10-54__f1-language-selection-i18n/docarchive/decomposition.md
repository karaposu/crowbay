# Decomposition — F1 language-selection / i18n build plan

## User Input

> Decompose the stabilized i18n design (M1) into dependency-ordered BUILD PIECES (the change-inventory). Dependency order = the implementation sequence; the question-tree = per-piece what+done. Coupling map + question tree + interface map + dependency order + self-eval. SETTLED (spine) vs OPEN (stance dials). Design plan, not execution. [Seeds P1–P10 + couplings in the branch/grounding.]

**Prerequisite check:** the whole is understood (sensemaking M1 — one clear paragraph). Proceed.

---

## 1. Coupling Map

**Clusters (high coupling within → become pieces):**
- **[ROOT] P1 · Storage** — `User.language` + the API to read/write it. Atomic. Everything that needs "what language is this user?" points here.
- **[CORE] P2 · Catalog + P3 · Accessor** — tightly coupled (the accessor resolves keys against the catalog); together they are the **i18n core module**. The boundary *decision inside this cluster* is its **location** (see Hidden Coupling #1).
- **[BOT-WIRING] P4 · Middleware + P5 · Call-site rework + P6 · F1 picker** — the bot-side surface. P4 resolves+injects; P5 consumes the injected accessor; P6 is the onboarding flow that writes storage.
- **[SERVER-TIER] P7 · Server errors + P8 · Notifications** — the server-side surface; both read storage + use the core accessor server-side. Stance-gated (T2).
- **[CONTENT] P9 · Translations** — fills the catalog; parallel to all structure.
- **[DEFERRED] P10** — fe/ web, error-codes refactor, gettext graduation — named, not built.

**Boundaries (low-coupling valleys → clean cuts):** storage ↔ core (a DB column vs a copy module — independent); core ↔ bot-wiring (the accessor is pure; the middleware/handlers consume it); bot-wiring ↔ server-tier (separated by the shared-module seam); structure ↔ content (P9 is copy, swappable without touching logic).

**Hidden coupling #1 — the shared-module seam (the load-bearing boundary).** P7/P8 (server-side) assume the accessor (P3) is **importable outside aiogram**. If P2/P3 are placed inside `src/bot/`, FastAPI importing the bot package is a bad dependency → the server tier breaks. **Therefore the i18n core must live in a neutral location** (e.g., `src/i18n/`) that BOTH `src/bot/` and the FastAPI app import. This boundary decision is what makes the bot-tier and server-tier independently buildable.

**Hidden coupling #2 — the bot is a pure API client (no DB session).** P4 (bot middleware) **cannot read `User.language` from the DB** — `main.py` states the bot "opens no database sessions." So "resolve the language once per update" is an **API-mediated + cached** read, not a DB query: the backend returns the language (on the bridge/`ensure_account` or `me` response), and the bot caches it per-process (telegram_id→lang), refreshed on /start and on a picker change. This reshapes P1 (it must *expose* language via the API) and P4 (fetch+cache, don't query).

---

## 2. Question Tree (pieces as questions + verification criteria)

**P1 · Storage — "Where does a user's language live, and how is it read/written?"**
- [ ] `User.language String(8) nullable` column added (mirrors `notifications_muted`); NULL = unset.
- [ ] Alembic migration created + applied.
- [ ] The language is **returned** on the user-facing API responses the bot already calls (the bridge / `ensure_account` / `me`).
- [ ] A write path accepts a language update (consumed by P6) — operator-free, the user's own.

**P2 · Catalog — "What is the keyed copy store, and how is it seeded?"**
- [ ] A keyed catalog structure: `key → {en, tr, ru}` (or per-lang modules), living in the **neutral shared location** (Hidden Coupling #1).
- [ ] All ~51 `texts.py` constants converted to keys (names preserved as keys).
- [ ] The ~15 inline-tail strings + ~10 keyboard labels added as keys (the full ~75 surface).
- [ ] `key` set is the single source of truth; no English literals remain in handlers/keyboards.

**P3 · Accessor — "How does code turn (key, language) into a rendered string?"**
- [ ] `t(key, lang, **fmt)` resolves a key for a language, applies `.format(**fmt)` for placeholder templates (C4).
- [ ] Fallback chain: missing lang → EN; missing key → the key name (loud, not silent).
- [ ] Importable by both the bot and FastAPI (lives with P2 in the shared module).

**P4 · Bot middleware — "How does each bot update learn the user's language?"**
- [ ] `LanguageMiddleware` resolves the user's language **via the API + a per-process cache** (NOT a DB read — Hidden Coupling #2); default seeds from `from_user.language_code` (tr→TR, ru→RU, else EN) when unset.
- [ ] Injects `t`/lang into handler `data` so handlers call `t("KEY")`.
- [ ] Cache invalidated on /start and on a picker change.

**P5 · Call-site rework — "How do all ~75 bot strings render in the chosen language?"**
- [ ] Every `texts.NAME` → `t("NAME")` across the 9 flow files (launch 24, start 7, …).
- [ ] The inline tail (callback answers, launch prompts, flood notices) → `t()`.
- [ ] Keyboard labels (`keyboards.py` main_menu + `launch.py` `options_kb` labels) → `t()`.
- [ ] No English string literal reaches a user from any bot handler/keyboard.

**P6 · F1 picker — "How does the user choose (and persist) a language after /start?"**
- [ ] An EN/TR/RU inline keyboard shown after /start, **seeded** to highlight the `language_code` default.
- [ ] The choice writes `User.language` (via P1's write path) + updates the bot cache (P4).
- [ ] **Persist-so-don't-re-ask:** a returning user with `User.language` set skips the picker (note: `cmd_start` currently always shows `WELCOME` + `state.clear()` — the picker must precede WELCOME and be conditional on language-unset).
- [ ] Picker copy itself is localized via `t()` (or shown trilingually since language isn't chosen yet).

**P7 · Server-error tier — "Which server errors does the user see, in their language?"** *(T2, stance-gated)*
- [ ] The ~10–20 **user-reachable** `HTTPException` details (the ones surfaced via `friendly_api_error`) rendered through the shared accessor using the request user's `User.language`.
- [ ] NOT all 98 (dev/edge errors stay English).
- [ ] The request→language path defined (a FastAPI dependency resolving the authenticated user's language).

**P8 · Notifications tier — "How are server-rendered notifications localized?"** *(T2, stance-gated)*
- [ ] The `Notification.text` render path resolves `User.language` at render time + uses the shared accessor.
- [ ] Localized once server-side → serves both the bot relay and the web poll.

**P9 · Translations — "Who writes the TR/RU copy, to what quality?"** *(parallel)*
- [ ] TR/RU strings for all catalog keys (~75 now, + F2–F6 later).
- [ ] Sourcing decided (founder TR-native / LLM-draft-then-founder-review / professional); RU quality-checked.
- [ ] Fills P2; does not block structure (EN works alone; TR/RU land as they're written).

**P10 · Deferred graduations (named, NOT build steps now):** fe/ member web (T3); the 98→error-codes refactor (durable decouple); gettext/Babel catalog backend (scale graduation). Verification = "explicitly listed as post-MVP with a trigger," not "built."

---

## 3. Interface Map

| Source | → Target | What flows | Direction |
|---|---|---|---|
| P1 storage | → P4 middleware | the user's language (**via API**, per Hidden Coupling #2) | one-way |
| P1 storage | → P6 picker | the write path (picker persists the choice) | one-way (write) |
| P1 storage | → P7/P8 server | the user's language (DB read, server-side) | one-way |
| P2 catalog | ← P9 translations | the TR/RU copy that fills the keys | one-way (content in) |
| P2 catalog | → P3 accessor | the keyed copy the accessor resolves | one-way |
| P3 accessor | → P5 handlers | `t()` the handlers call | one-way |
| P3 accessor | → P7/P8 server | `t()` the server renderers call (**requires the shared-module location**) | one-way |
| P4 middleware | → P5 handlers | injects `t`/lang into handler `data` | one-way |
| P6 picker | → P1 + P4 | writes `User.language` + invalidates the bot cache | one-way |

**Assumptions-not-data checks (caught):** (a) P7/P8 assume P3 is importable server-side → forces the shared-module location (HC#1); (b) P4 assumes it can get the language → but the bot owns no DB, so the assumption is "the API returns it + I cache it," not "I query it" (HC#2). Both are now explicit interfaces, not hidden.

---

## 4. Dependency Order (the build sequence)

```
P1 storage ──┐
P2 catalog ──┼─→ P3 accessor ─→ P4 middleware ─→ P5 call-site rework ─┐
             │                                  └─→ P6 F1 picker ─────┴─→ [T1 SHIPPABLE: bot fully localized]
P9 translations ── parallel, fills P2 ───────────────────────────────┘         │
                                                                                ▼
                                                    [stance gate] ─→ P7 server errors ─→ P8 notifications   [T2]
                                                                                ▼
                                                                    P10 deferred (fe/, error-codes, gettext)  [T3+]
```

- **Critical path:** P1 + P2 → P3 → P4 → P5 + P6 → **T1 ship** (bot fully localized).
- **Parallel:** P9 (translations) runs alongside the whole structure (EN works without it; TR/RU fill in).
- **P1 + P2** can be built simultaneously (independent: a DB column vs a copy module).
- **Stance-gated (T2):** P7 then P8 — gated by the founder's first-ship scope line (the only thing between T1 and T2).
- **Deferred (T3+):** P10 — not part of this build.
- **Cross-roadmap:** P1–P6 (the mechanism) **precede F2–F6 copy** (build-before-F2–F6) so that copy is authored as keys in 3 langs.

---

## 5. Self-Evaluation

| Dimension | Verdict | Note |
|---|---|---|
| **Independence** | PASS | Each piece answerable alone through defined interfaces; P1∥P2 independent; P9 fully parallel. |
| **Completeness** | PASS | Pieces cover M1 (storage/mechanism/picker/surface/server-tier/content) + the deferred set is named. No aspect of the whole falls through. |
| **Reassembly** | PASS | P1–P6 + interfaces = a fully localized bot (T1); + P7/P8 = localized server surfaces (T2). Determination-mechanism check: the runtime "resolve user language" determination **is** owned by a piece (P4 middleware: API-fetch+cache+`language_code` default) — not presupposed. |
| **Interface clarity** | PASS | All cross-piece flows explicit; the two hidden couplings (shared-module seam, API-mediated language read) surfaced and converted to interfaces. |
| **Balance** | NOTE | P5 (call-site rework ~75 sites) + P9 (translate ~75×2) are the heavy pieces; P1 is light. Expected for an i18n change — the bulk IS the mechanical sweep + the copy. No piece hides 80% of *risk* (the risk concentrates in the two boundary decisions, both resolved). |
| **Confidence** | HIGH | Top-down clusters and bottom-up atoms agree; boundaries cut at low-coupling valleys. |

---

## 6. SETTLED vs OPEN

**SETTLED (the spine — structure the code forces):** storage = `User.language` + API exposure (P1); i18n core = catalog + `t()` accessor in a **neutral shared module** (P2+P3, HC#1); bot language read is **API-mediated + cached**, not a DB query (P4, HC#2); the call-site surface = ~75 strings incl. the tail (P5); the picker is `language_code`-seeded + persists + precedes WELCOME (P6); critical path P1+P2→P3→P4→P5+P6→T1; build-before-F2–F6.

**OPEN (packaging / founder dials — do NOT reopen the spine):** the **first-ship scope line** (T1-only vs T1+P7 vs T1+P7+P8) — the stance; the **catalog backend** (dict now vs gettext later — swappable behind P3, a graduation not a fork); **translation sourcing + RU quality** (P9); **fe/ timing** (P10/T3); whether the picker shows localized-or-trilingual copy at the pre-choice moment (a small UX call inside P6).
