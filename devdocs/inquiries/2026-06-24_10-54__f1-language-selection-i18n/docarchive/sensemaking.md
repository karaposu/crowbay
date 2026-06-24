# Sensemaking — F1 language-selection / i18n deep-dive

## User Input

> Deep-dive F1 (language selection / i18n). Consume surfacing.md (14 facets + 9 frontier flags) + articulate_simple.md. Build the stable conceptual structure (SV1–SV6): anchors + relational claims; resolve the 9 frontier flags; land what the code settles, keep open what's a founder/stance call. Deliverable = analysis+design doc, not implementation. [Full grounded substrate in the branch + surfacing.]

---

## SV1 — Baseline understanding

"Add a language picker after /start and translate the bot's strings into EN/TR/RU; decide whether the chosen language lives on the backend account or in the bot." A localization feature with one storage decision.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints (structural limits the code imposes):**
- **C1 — FSM is wiped on every /start.** `start.py:cmd_start` calls `await state.clear()` as its first line ("/start always escapes any flow"). So aiogram FSM/conversation state **cannot** durably hold a language choice — it's gone the next /start. *(This is the structural disproof of "bot-side storage.")*
- **C2 — server-rendered surfaces have no bot context.** `Notification.text` is rendered **server-side** (FastAPI) and the 98 `HTTPException` details are raised in routers/services — none of these run inside aiogram, so none can read bot-side state. To localize them, the renderer needs the user's language **on the shared row**.
- **C3 — copy is NOT all in `texts.py`.** There's an inline tail (callback answers "Approved ✅"/"Jumped! 🐦"/"Forfeited", launch prompts "Type your answer:", flood notices, keyboard labels). The refactor surface ≈ texts.py (~51) + tail (~15) + keyboards (~10) ≈ **~75 bot strings**.
- **C4 — placeholders.** Many strings are `.format()` templates (`{task_id}`, `{budget}`, `{filters}`, `{audience}`…). Any accessor must support kwargs interpolation.

**Key Insights (non-obvious):**
- **K1 — the architectural invariant is an accessor + injection, not a dict.** `t(key, lang, **fmt)` resolving against a keyed catalog, with a **middleware** resolving `user.language` once per update and injecting it — this is constant whether the catalog backend is a hand-rolled dict, gettext, or Fluent. Dict-vs-library is a *swappable backend behind `t()`*.
- **K2 — `language_code` makes F1 a confirm, not a blank ask.** Telegram sends `from_user.language_code` free on every update (currently unused). Map it to a sensible default (tr→TR, ru→RU, else EN) and the F1 picker becomes "we guessed TR — tap to confirm/change," softening first contact while still giving explicit control (handles the English-phone-Turkish-user case).
- **K3 — scope is the real cost driver, not the picker.** The picker + catalog + storage is a bounded ~1–2 day bot job. The *expensive* surface is the server tier: the user-reachable errors + the server-rendered notifications. The half-localized leak (localized prompts → English error) is the UX risk if scope stops at the bot.
- **K4 — build-before-F2–F6.** The unbuilt onboarding explainer (F2/F3) + templates/rules (F4–F6) are *more copy*. Build the i18n mechanism first so that copy is authored i18n-native (3 langs as keys), not English-then-retrofit.

**Structural Points (components + relationships):**
- **S1 — `User` is the shared identity** for bot (`telegram_id`) + web (`email`). `notifications_muted` is an existing **per-user-preference column** → direct precedent for `language String(8) nullable`.
- **S2 — the middleware is the injection seam.** `middleware.py` (PrivateChatOnly + FloodGuard) already wraps every update; a `LanguageMiddleware` resolves `user.language` and injects `t`/lang into handler `data`.
- **S3 — `friendly_api_error`** is the choke point where server `detail` strings reach the bot user (`"Can't do that: {detail}"`) — the single place the server-string-localization question concentrates.

**Foundational Principles:**
- **P1 — build the foundation durable, ship the surface minimal.** The storage + accessor + middleware are cheap and avoid the costly retrofit (the founder's own "foundational" instinct) → make them durable regardless of stance. The *scope rolled out now* is the stance dial.

**Meaning-Node:**
- **M1 — the spine:** *store language on `User` (forced by the server-rendered surfaces + the FSM-wipe), localize through a `t()`-accessor over a keyed catalog injected by middleware, seed the choice from `language_code` but let F1 confirm/override, roll scope out incrementally (bot copy → user-reachable errors → notifications → web), and build it before F2–F6 copy.*

### SV2 — Anchor-informed understanding

This is **not** "translate texts.py." It's a **text-layer rework** (`texts.NAME` → `t(key)`) over ~75 bot strings **plus a storage + scope decision that the code largely forces**: because FSM is wiped on /start (C1) and the server renders notifications/errors with no bot context (C2), the language **must** live on `User`. The only genuinely open dial is *how much surface* gets localized now (the stance).

*Meta-inspection (H4/H5): "User.language" and "the inline tail" tested below as load-bearing concepts; the tail is enumerated from real call-sites, not a few examples.*

---

## Phase 2 — Perspective Checking

- **Technical/Logical:** C1+C2 decide storage (User.language); `t()` + middleware is the clean integration (K1/S2); `t()` must take `**fmt` for the `.format` templates (C4). Dict suffices for ~75 keys × 3 langs; gettext/Babel earns its tooling only at larger scale / translator handoff.
- **Human/User:** the half-localized leak (K3) is the real UX defect — a Turkish user gets Turkish prompts then `"Can't do that: insufficient balance…"` in English. `language_code` default (K2) cuts first-contact friction. The picker must survive (explicit override).
- **Strategic/Long-term:** build-before-F2–F6 (K4) avoids a second, larger retrofit. Error-**codes** (server returns `code`+params, clients map to copy) is the durable graduation that serves bot+web uniformly — but it's a 98-site refactor, so it's a *later* move, not pilot work.
- **Risk/Failure:** (a) the inline tail (C3) gets missed → English islands; (b) naively localizing all 98 errors wastes effort on dev/edge errors users never see; (c) TR/RU translation quality — LLM drafts need the founder's review (he's TR-native).
- **Resource/Feasibility:** solo founder. Bot tier (catalog + `t()` + middleware + `User.language` migration + F1 picker) = bounded. Server tier (user-errors + notifications) = the incremental cost. fe/ + fe-admin = out/deferred.
- **Definitional/Internal-consistency:** the founder's "all copy lives in `texts.py`" is **contradicted by the code** (C3) → corrected. The founder's "store on backend account so bot + web/admin agree" is **validated** by C2 — *except* "admin" (`fe-admin`) is staff and out of member-language scope, so it's "bot + web member surfaces agree," not admin.

### SV3 — Multi-perspective understanding

The model sharpens to: **the storage + mechanism are nearly forced (HIGH confidence); the scope + stance are the founder's dial; the picker is a `language_code`-seeded confirm; and the founder's premises need two corrections** (copy isn't all in texts.py; "admin" isn't in member-language scope). No perspective destabilized the spine — they converged on it, with the cost honestly concentrated in the server tier.

---

## Phase 3 — Ambiguity Collapse (resolving the 9 frontier flags)

**A-1 (F-1) · Storage locus.**
*Counter:* keep it bot-side (FSM or a bot-local store) — no migration, the bot owns its own UX.
*Why the counter fails (structural):* C1 — `cmd_start` wipes FSM on every /start, so FSM can't persist it; and C2 — notifications/errors render server-side with no bot context, so any server-localized string needs the language on the shared row. A bot-local store also duplicates identity that `User` already holds.
*Confidence:* **HIGH.** *Resolution:* **`User.language String(8) nullable`** (precedent: `notifications_muted`). *Fixed:* the language is a backend account attribute. *No longer allowed:* bot-only storage. *Depends on this:* the middleware reads it; the server renderers read it.

**A-2 (F-3) · Mechanism.**
*Counter:* adopt aiogram-i18n / gettext / Fluent (the "standard").
*Why the counter is weaker (structural, not precedent):* aiogram-i18n keys off Telegram locale / a getter and lives in the **bot** — but our server-side surfaces (notifications, errors) localize **outside** aiogram. A gettext/Babel catalog *can* be shared into FastAPI, so it's viable — but for ~75 keys × 3 langs with a solo founder, its extraction/`.po`/pluralization tooling is overhead before it pays off. The **invariant** that matters is K1 (accessor + middleware injection), behind which the catalog is swappable.
*Confidence:* **MEDIUM-HIGH.** *Resolution:* **a keyed catalog + `t(key, lang, **fmt)` accessor, injected by a `LanguageMiddleware`; backend = a hand-rolled dict / per-lang module now, gettext/Babel as the graduation path.** *Fixed:* handlers call `t("WELCOME")`, never `texts.WELCOME`. *Depends:* every call site; the catalog structure.

**A-3 (F-4) · Detect vs select.**
*Counter:* picker-only (ignore `language_code`, it's unreliable).
*Why the counter fails:* `language_code` is a free, already-present signal (K2); using it as a *default seed* has no downside — the explicit picker still overrides it, covering the unreliable case. Discarding it just makes first contact a blank ask.
*Confidence:* **HIGH.** *Resolution:* **`language_code` → default selection; F1 picker confirms/overrides and writes `User.language`.** *Fixed:* F1 stays but is a confirm. *No longer allowed:* a blank-slate language ask.

**A-4 (F-2) · Scope boundary.** *(the genuine swing — collapsed to a tiered commitment, not a single point)*
*Counter:* bot-copy-only is enough for the pilot.
*Why the counter is partial (structural):* C2/S3 — bot-copy-only leaves the user-reachable errors (via `friendly_api_error`) and server-rendered notifications in English → the half-localized leak (K3). But localizing **all** 98 errors is wasteful (most are dev/edge, never user-seen).
*Confidence:* **MEDIUM** (a cost/stance call). *Resolution:* **three tiers, architected as one but shipped in order — (T1) bot copy (~75 strings); (T2) the ~10–20 *user-reachable* errors + server-rendered notifications; (T3) `fe/` member web.** Localize T1 + the user-reachable T2 errors first; notifications + the rest as fast-follow; T3 deferred. *Fixed:* the tiering + that "scope" ≠ "all 98 errors." *Depends:* the stance (A-9) sets where the first ship stops.

**A-5 (F-5) · The refactor surface (the inline tail).**
*Counter:* it's just `texts.py`.
*Why the counter fails:* C3 — enumerated inline strings exist outside texts.py (callback answers, launch prompts, keyboards). Missing them = English islands.
*Confidence:* **HIGH.** *Resolution:* **the refactor surface = texts.py (~51) + inline tail (~15) + keyboard labels (~10) ≈ ~75 bot keys**; all move into the catalog. *Fixed:* the surface count. *Depends:* the effort estimate.

**A-6 (F-6) · Sequencing.**
*Counter:* build F2–F6 first (they're the visible features), retrofit i18n later.
*Why the counter fails:* K4 — F2–F6 are *more copy*; authoring them in English then retrofitting doubles the localization pass over a bigger surface.
*Confidence:* **HIGH.** *Resolution:* **build the i18n mechanism (catalog + `t()` + middleware + `User.language` + F1 picker) BEFORE F2–F6 copy is authored.** *Fixed:* the build order. *Depends:* the refine-1 roadmap sequencing.

**A-7 (F-7) · Frontends in/out.**
*Counter:* localize everything including the staff dashboard.
*Why the counter fails:* `fe-admin/` is **staff/operators** — they can work in English; member-language doesn't apply. `fe/` is a member surface (in-principle in), but the bot is the pilot's primary surface.
*Confidence:* **HIGH** (fe-admin) / **MEDIUM** (fe/). *Resolution:* **`fe-admin` OUT; `fe/` deferred to T3 (in-principle in).**

**A-8 (F-8) · Server strings — i18n-in-place vs error-codes.**
*Counter:* convert all 98 sites to error-codes now (clean separation).
*Why the counter is premature:* it's a 98-site refactor; the user-reachable subset is small. In-place localization is cheap given `User.language` is already stored and the catalog is shared.
*Confidence:* **MEDIUM.** *Resolution:* **localize-in-place the ~10–20 user-reachable errors now (server reads `User.language`); error-codes is the durable graduation when the server-string surface matures.** *Fixed:* not all 98; in-place-first.

**A-9 (F-9) · Stance.** *(the genuine founder call — preserved with a recommended default)*
*Counter:* go fully minimal (bot-copy-only, throwaway).
*Why a pure-minimal counter is risky:* it still requires storage (C1/C2 force `User.language`), so "throwaway bot-side" isn't actually cheaper — and it leaves the leak (K3).
*Confidence:* **HIGH on architecture, OPEN on rollout.** *Resolution:* **durable foundation (storage + accessor + middleware + catalog — these are cheap and forced), minimal first rollout (T1 bot copy + the user-reachable errors + the `language_code`-seeded F1 picker), with notifications/web/error-codes as named fast-follows.** *Fixed:* the foundation is durable regardless. *Open:* exactly where the first ship stops — the founder's dial.

### SV4 — Clarified understanding

Seven of nine flags land at HIGH/MEDIUM-HIGH and **converge on M1**; only A-4 (scope) and A-9 (stance) remain genuine dials, and even those are bounded (architect-for-T2, ship-T1-first). Two founder premises were corrected (copy ⊄ texts.py; "admin" ∉ member-scope). The storage and mechanism are effectively *decided by the code*, not chosen.

---

## Phase 4 — Degrees-of-Freedom Reduction

**Now fixed:** storage = `User.language` (A-1); integration = `t()`-accessor + `LanguageMiddleware` (A-2); F1 = `language_code`-seeded confirm/override (A-3); refactor surface ≈ 75 bot keys (A-5); build-before-F2–F6 (A-6); fe-admin out (A-7); not-all-98-errors (A-8).

**Eliminated:** bot-side-only storage; picker-only-no-detect; "it's just texts.py"; localize-all-98; library-first.

**Remaining viable (the founder's dials):** (i) the catalog backend (dict now vs gettext later) — a graduation, not a fork; (ii) the first-ship scope line (T1-only vs T1+notifications) — the stance; (iii) translation sourcing (founder/LLM-draft-then-founder-review/professional); (iv) `fe/` timing (T3 now or later).

### SV5 — Constrained understanding

The solution space has collapsed from "a localization feature with one decision" to **one architecture (M1) with three founder dials, none of which reopen the architecture.** The deep-dive's job is done at the design layer: the implementable shape is fixed; only rollout scope + translation logistics remain to the founder.

---

## Phase 5 — Conceptual Stabilization

### SV6 — Stabilized model

**The i18n change is a text-layer rework forced into a specific shape by two code facts.** Because `/start` wipes FSM (C1) and the server renders notifications/errors with no bot context (C2), the chosen language **must** live on `User` (`language String(8) nullable`, mirroring `notifications_muted`). Localization runs through a single invariant — a **`t(key, lang, **fmt)` accessor over a keyed catalog, injected by a `LanguageMiddleware`** that resolves `User.language` once per update — behind which the catalog backend (hand-rolled dict now, gettext/Babel later) is swappable. The **refactor surface is ~75 bot strings** (texts.py + the inline tail + keyboard labels — *not* just texts.py), and it should be built **before** the F2–F6 copy so that copy is authored i18n-native. **F1 survives but softens**: `language_code` seeds a default; the picker confirms/overrides and writes `User.language`. **Scope is the cost, and it's tiered**: ship T1 (bot copy) + the ~10–20 user-reachable server errors first, with server-rendered notifications, `fe/` web, and an error-code refactor as named fast-follows; `fe-admin` is out (staff). The architecture is durable regardless of stance because it's cheap and code-forced; only the **first-ship scope line + translation sourcing** remain the founder's dials.

**How SV6 differs from SV1:** SV1 saw "translate texts.py + one storage decision." SV6 shows (1) the storage decision is **made by the code**, not chosen (FSM-wipe + server-render forbid bot-side); (2) the surface is **~75 strings across a tail**, not one file; (3) the real cost + real openness is **scope/stance**, not storage; (4) the picker is a **detect-seeded confirm**, not a blank ask; (5) two founder premises were **factually corrected**; and (6) the whole thing should be **built before F2–F6**, reframing it from a feature into a foundation.

---

## Telemetry

- **Anchors:** 4 constraints, 4 insights, 3 structural points, 1 principle, 1 meaning-node — multi-type, multi-perspective. **Anchor dominance check:** removing any single anchor (e.g., C1) doesn't collapse the model — C2 independently forces backend storage; the spine is multi-pillared (PASS).
- **Perspective saturation:** 6 perspectives; the last (Definitional) produced *new* anchors (the two premise corrections) — not yet saturated, but converged.
- **Ambiguity resolution ratio:** 9/9 flags addressed; 7 resolved HIGH/MED-HIGH, 2 (scope, stance) deliberately preserved as bounded founder dials (explicitly OPEN, not dropped).
- **SV delta:** large (SV1 "translate a file + pick storage" → SV6 "code-forced storage + 75-string tail + scope-is-the-real-call + build-before-F2–F6"). Healthy.
- **Failure modes checked:** Status-quo (corrected the founder's two premises rather than protecting them); Premature-stabilization (the FSM-wipe disproof was sought, not assumed); Anchor-dominance (multi-pillar, checked); Clean-resolution (each flag has a tested structural counter); Perspective-blindness (the uncomfortable Definitional perspective surfaced the corrections).
- **Self-assessment: PROCEED** — stabilized model centered on M1; 2 bounded dials handed to Decomposition/Critique; load-bearing concepts (`User.language`, the accessor pattern, the inline tail) tested against the code, not asserted.
