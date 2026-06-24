# Surfacing — F1 language-selection / i18n blast radius

## User Input

> Deep-dive on F1 (language selection / i18n) from `devdocs/scoped/1/refine1/initial.md`. Territory = the LIVE codebase's i18n blast radius (artifact-case; grounded in real files). Surface widely: the bot string inventory + call sites + the account model (storage-locus anchor) + server-side strings + Telegram's `language_code` signal + the other frontends + keyboards + future copy + middleware + i18n deps. Tag build-state + relevance; preserve openness (storage locus / scope boundary / mechanism / detect-vs-select / stance); flag the frontier for Sensemaking.

**Mode:** artifact · **Entry point:** signal-first · **Territory:** explicit-bounded (the i18n surface of `src/bot/`, `src/db/models/`, `src/routers/`, `src/services/`, the frontends, deps).

---

## Traversal Trace (the surfaced facets)

| # | Region | Item(s) | Build-state | Relevance | Conf | Note (one-line) |
|---|---|---|---|---|---|---|
| 1 | A · bot string inventory | `src/bot/texts.py` | EXISTS-ENGLISH-ONLY | **core** | HIGH | 207 lines, ~51 constants; mix of plain strings + `.format()` templates with placeholders (`{task_id}`,`{budget}`,`{desc}`,`{filters}`,`{audience}`,`{limit}`…). The PRIMARY refactor surface. |
| 2 | B · call sites | `texts.NAME` across 9 bot files | EXISTS-ENGLISH-ONLY | **core** | HIGH | ~61 references; **launch.py 24**, start 7, my_tasks 7, verify 6, submit 5, my_jumps 5, browse 4, middleware 3. Each call must learn the user's language. |
| 3 | C · inline string TAIL | callback answers + prompts NOT in texts.py | EXISTS-ENGLISH-ONLY | **core** | HIGH | "Approved ✅"/"Declined" (my_tasks), "Jumped! 🐦" (browse), "Forfeited" (my_jumps), "Cancelled"/"Starting over", "Type your answer:"/"Reword your task…" (launch), flood notices (middleware). **The "all copy in texts.py" premise is FALSE.** |
| 4 | D · keyboard/button labels | `keyboards.py` + per-flow `options_kb` labels | EXISTS-ENGLISH-ONLY | **core** | HIGH | main_menu's 6 buttons ("🚀 Launch a task"…), "✖️ Cancel", and launch.py's built labels ("18–25","⚡ Auto-accept Jumpers","🚀 Launch it","↩️ Start over","🌍 Anywhere (skip)"). User-facing copy, built not answered. |
| 5 | E · account model | `src/db/models/user.py` → `User` | **ABSENT** (no lang field) | **core** | HIGH | The STORAGE-LOCUS anchor. `User` serves BOTH bot (`telegram_id`) + web (`email/password`). Existing precedent: `notifications_muted` is a per-user pref column → `language String(8)` fits the same pattern. The "backend account" option's natural home. |
| 6 | F · server-side strings | `HTTPException(...)` in routers+services | SERVER-SIDE | **core** | HIGH | **98** raise-sites; many user-facing — the bot relays them via `texts.friendly_api_error` → `"Can't do that: {exc.detail}"`. English, server-generated. The scope-boundary swing item. |
| 7 | G · notifications | `src/db/models/notification.py` → `Notification.text` | SERVER-SIDE | **core** | HIGH | `text String(500)` = "the rendered message, for audit + web polling." Rendered server-side, stored, **polled by the web client too**. If localized, the renderer needs `user.language` → reinforces backend storage + serves bot+web from one render. |
| 8 | H · Telegram signal | `from_user.language_code` | EXTERNAL-SIGNAL · **UNUSED** | sub | HIGH | Available free on every update; **never read anywhere in `src/`**. Enables detect-vs-select (auto-default vs explicit picker vs both). |
| 9 | I · mechanism options | i18n/Babel/gettext/Fluent dep | **ABSENT** | sub | HIGH | No i18n library in the project. Greenfield: (a) hand-rolled dict / `t(key, lang)`, (b) gettext/Babel `.po`, (c) aiogram's built-in `I18n`/Fluent middleware. |
| 10 | J · middleware hook | `src/bot/middleware.py` | EXISTS | sub | HIGH | PrivateChatOnly + FloodGuard already wrap every update. A language-injection middleware (resolve `user.language` once → inject into handler `data`/contextvar) hooks HERE — the aiogram i18n pattern's integration point. |
| 11 | K · future copy | F2/F3 explainer + F4–F6 templates/rules (refine1) | ABSENT (not built) | sub | MEDIUM | The onboarding explainer + template/platform/rules copy will ALSO need i18n. Argues for building the mechanism BEFORE that copy is authored (so it's i18n-native, not retrofitted). |
| 12 | L · other frontends | `fe/` (member web) · `fe-admin/` (staff) | OUT-OF-BOT-SCOPE? | sub | MEDIUM | `fe/` = parallel member surface (IN if members use web); `fe-admin/` = staff/operators (likely OUT — staff can work in English). The whole-product scope question. |
| 13 | M · the F1 feature itself | language picker screen + persist + re-ask logic | **ABSENT** | **core** | HIGH | The new first-screen EN/TR/RU keyboard + a handler writing the chosen language + persist-so-don't-re-ask. Today `start.py:cmd_start` ALWAYS shows `WELCOME` (no memory of a prior choice). |
| 14 | N · translation sourcing | who writes TR/RU copy | ABSENT (process, not code) | side | MEDIUM | ~51 constants + the tail + future copy must be translated to TR/RU. Source = founder (TR native) / professional / LLM-draft-then-review. A cost + quality facet, not a code facet. |

---

## State Summary

- **Territory echo:** the i18n surface — `src/bot/` (texts, call sites, keyboards, middleware, flows), `src/db/models/` (User, Notification), `src/routers/` + `src/services/` (HTTPException strings), the frontends, project deps.
- **Purpose echo:** expose the full blast radius + the load-bearing decisions (storage locus / scope / mechanism / detect-vs-select / stance) for the F1 language-selection deep-dive.
- **Coverage map:**
  - bot copy (A/B/C/D): **confirmed** — texts.py + call sites + inline tail + keyboards all enumerated.
  - storage anchor (E): **confirmed** — User model read; no language field; precedent identified.
  - server strings (F/G): **confirmed** — 98 HTTPException sites counted; Notification render path identified.
  - signal/mechanism/hook (H/I/J): **confirmed** — language_code unused; no i18n dep; middleware hook located.
  - future copy + frontends + sourcing (K/L/N): **scanned-but-shallow** — existence confirmed, depth deferred (in/out scope is Sensemaking's call).
- **Confirmed-absent:** no `language`/`locale`/`lang` field in ANY model; no `language_code` read anywhere; no i18n/Babel/gettext/Fluent dependency.
- **Concept-names:** `texts.py` (string inventory) · `texts.NAME` call-site · inline-string-tail · `friendly_api_error` (server-detail passthrough) · `User.language` (proposed column) · `notifications_muted` (preference precedent) · `Notification.text` (server-rendered) · `from_user.language_code` (unused signal) · language-injection middleware · `t(key, lang)` (proposed accessor) · detect-vs-select · storage-locus · scope-boundary · mechanism-choice.

---

## Frontier — open questions for Sensemaking

- **F-1 (storage locus):** `User.language` column (backend; bot+web+server+notifications agree) vs bot-side FSM/local (bot-only). Regions G (notifications, server-rendered+web-polled) and F (server strings) and L (web) all pull toward **backend**; bot-side suffices only if scope = bot-copy-only.
- **F-2 (scope boundary):** (a) bot `texts.py` only · (b) bot + server strings (F) + notifications (G) · (c) whole product (+ fe/). The 98 HTTPException sites + the notification renderer are the swing — they're the difference between "translate one file" and "thread language through the backend."
- **F-3 (mechanism):** hand-rolled dict / `t(key,lang)` vs gettext-Babel vs aiogram-i18n/Fluent middleware (Region I greenfield; Region J is the hook).
- **F-4 (detect vs select):** Telegram's `language_code` (H, free, unused) as the auto-default + EN/TR/RU picker as override, vs picker-only, vs detect-only. Bears on whether F1 even needs to *ask* on first contact.
- **F-5 (the hidden tail):** the refactor surface is **bigger than texts.py** (Regions C + D). How much of the inline-answer/button-label tail gets pulled into the i18n layer vs left as English islands?
- **F-6 (sequencing):** build the i18n mechanism BEFORE F2–F6 copy is authored (K), so new copy is i18n-native? (Foundational-first vs retrofit.)
- **F-7 (frontends in/out):** `fe-admin/` almost certainly OUT (staff/English); `fe/` member web IN or deferred?
- **F-8 (server strings — i18n or code):** localize the 98 HTTPException details (server reads `user.language`) vs keep them English / convert to error-codes the bot maps to localized copy. Couples F-1 + F-2 + F-3.
- **F-9 (stance):** pilot-minimal (bot-copy-only, dict, fastest EN/TR/RU) vs durable-foundation (account-stored, whole-surface, library) — the stance modulates every answer above.

---

## Telemetry

- Mode: artifact · entry: signal-first
- Cycles: 2 (bot-side sweep; backend+frontend sweep) · items surfaced: 14 regions (A–N) · core: 7 · sub: 5 · side: 1 · umbrella: 0
- Sub-phase (boundary-discovery): not fired (explicit-bounded territory)
- Convergence: territory exhaustively swept at current resolution; no item filtered at uncertain-relevance; shallow-scanned regions (K/L/N) flagged not dropped
- Workspace-overload trigger: not fired
- Failure modes checked: Missed-relevance (mitigated — inline tail + server strings + notifications caught, not just texts.py), Surfaced-irrelevance (low), Territory-mis-binding (none), Recency-bias (n/a — relevance content-driven)
- `items_with_mtime` n/a (sweep via grep, not per-file mtime capture) · all facets content-tagged
- **Self-assessment: PROCEED** — the blast radius is mapped, the storage-locus anchor + scope-boundary deciders + mechanism options are surfaced, and 9 frontier flags are handed to Sensemaking. One correction surfaced for the founder's framing (copy is NOT all in texts.py).
