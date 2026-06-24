# Routelister — F1 i18n: onward route-field

## User Input

> territory: this inquiry's artifacts (_branch + the 6 discipline outputs). goal: turn the concluded i18n deep-dive into onward directions — the build pieces as actionable routes, the TIMING reorder (headline), the open founder-decisions, the deferred graduations. [Concluded model + route-field seeds in the invocation.]

**Mode:** root / project-space (breadth) · **Entry:** fresh · **Goal:** the i18n feature ships *correctly* and at the *right time*, and the founder can act on a typed field of moves.

## Map Header

- **Identities (routes):** 14 · **High-priority:** 8 · **Essential (core):** 9 (2 phase-gated: `@invited-pilot`, `@post-dogfood`)

## Route Index

> **Status (2026-06-24):** the **T1 bot-copy build shipped + is live** (bot restarted, 350 tests pass), full TR+RU copy written. Founder decided the **server strings + web app stay English for the pilot** — so every route is now **done or decided**; the i18n track is effectively **closed for the pilot**. Only optional remainder: a founder brand/tone pass on the copy.

| # | Direction | Engage | Pri | Ess | ✓ |
|---|---|---|---|---|---|
| 1 | The timing reorder (loop-first, i18n-gated-to-invited-pilot) | CONSOLIDATE | HIGH | core | ✅ done — adopted (refine1 §7); later **overridden** by founder (build now) |
| 2 | Resolve the pilot-user language profile | TEST | HIGH | core | ✅ done — trilingual TR+EN+RU from day one |
| 3 | The T1 bot-copy build (milestone) | DEVELOP | HIGH | core·@invited-pilot | ✅ done — built + live (@crowdjump_bot on new code) |
| 4 | P1 · `User.language` storage + API exposure | DEVELOP | HIGH | core | ✅ done — column + migration + GET/POST /users/me/language |
| 5 | P2+P3 · the i18n core (catalog + `t()` in a shared module) | DEVELOP | HIGH | core | ✅ done — `src/i18n/` (102 keys × 3) + `t()` |
| 6 | P4 · the language middleware (piggyback, no cache) | DEVELOP | HIGH | core | ✅ done — `LanguageMiddleware` (API + small per-proc cache) |
| 7 | P5 · the call-site rework (~75 strings + the tail) | DEVELOP | MED | supporting | ✅ done — texts proxy + all flows/keyboards/tail |
| 8 | P6 · the F1 picker (+ change-language affordance) | DEVELOP | HIGH | core | ✅ done — /start picker + /lang + 🌐 menu button |
| 9 | P9 · the TR/RU translations (label-style) | DEVELOP | MED | supporting | ✅ done — full TR + RU written (~100 keys each). Optional: your brand/tone call (keep vs translate *Jumper/Launcher*; informal vs formal address) |
| 10 | Verify the user-reachable error subset | TEST | MED | supporting | ✋ not needed — founder decided server strings stay English for the pilot |
| 11 | The T2 server tier (errors + notifications) | DEVELOP | MED | core·@post-dogfood | ✋ decided: **stays English for the pilot** (acceptable — errors/notifications only; localize later if wanted) |
| 12 | The open founder-decisions (the dials) | CONSOLIDATE | MED | supporting | ✅ resolved — build-now · all-3 · explicit picker · dict backend |
| 13 | The deferred graduations (fe/ · error-codes · gettext · P12) | INVESTIGATE-FRONTIER | LOW | peripheral·@scale | ✋ resolved — **P12 done**; fe/ stays English (bot-first); error-codes + gettext = infra, not adopted (no English to fix) |
| 14 | Consolidate the finding | CONSOLIDATE | HIGH | core | ✅ done — finding.md |

---

## Per-route records

**1 · The timing reorder** — `epistemic / CONSOLIDATE`
- Move: adopt the reordered sequence — money-loop **dogfood in English first**, then gate i18n to the first non-English invited pilot.
- Lands: i18n sits at its correct roadmap slot (not now, not post-launch); effort flows to the unrun money loop first.
- WHY: the design is sound but its *slot* was wrong → re-sequencing it is what makes the whole feature serve the launch instead of front-running it — the end goal (ship correctly + on time) gains its single biggest correction here.
- Priority HIGH · Confidence HIGH · Essentiality **core**

**2 · Resolve the pilot-user language profile** — `epistemic / TEST`
- Move: determine whether the first invited pilot users are TR/RU or English.
- Lands: a yes/no on "is T1 i18n needed for the first pilot at all" — the gate on routes 3–9.
- WHY: the entire T1 build is conditional on this one fact; resolving it stops the founder from building i18n the pilot may not need (or skipping i18n the pilot does need) — the goal gains a correctly-scoped first build.
- Priority HIGH · Confidence **LOW** (founder-held, unresolved) · Essentiality **core**
- Guidance · "ask before building route 3" (bc it gates the need)

**3 · The T1 bot-copy build (milestone)** — `teleological / DEVELOP`
- Move: ship the bot fully localized (the assembly of routes 4–8 + 9's content).
- Lands: a member can run the whole bot in their language end-to-end.
- WHY: T1 is the smallest shippable i18n that makes a non-English invited pilot honest → the goal's market-reach *why* lands here.
- Priority HIGH · Confidence HIGH · Essentiality **core · @invited-pilot** (gated by routes 1–2)

**4 · P1 · `User.language` storage + API exposure** — `teleological / DEVELOP`
- Move: add `User.language String(8) nullable` + migration; return it on the existing `me`/bridge response; accept a write.
- Lands: every surface can ask "what language is this user?" from the shared row.
- Touches: the `User` model (← `notifications_muted` is the precedent) · the bridge/`me` payload · a language-write path (used by route 8).
- WHY: storage is the root every other route reads/writes → without it nothing localizes coherently; the goal rests on this one column.
- Priority HIGH · Confidence HIGH · Essentiality **core**

**5 · P2+P3 · the i18n core (catalog + `t()` accessor)** — `teleological / DEVELOP`
- Move: a keyed catalog (`key → {en,tr,ru}`) + `t(key, lang, **fmt)` (EN fallback; key-name on miss), in a **neutral shared module** (e.g. `src/i18n/`).
- Lands: one importable accessor both the bot and FastAPI call.
- WHY: the shared-module placement (HC#1) is what lets the server tier (route 11) reuse the same catalog → the goal's cross-surface coherence depends on it living in neutral ground, not in `src/bot/`.
- Priority HIGH · Confidence HIGH · Essentiality **core**
- Meaning-gaps: catalog backend (dict-now vs gettext-later) — low — swappable behind `t()`, defer.

**6 · P4 · the language middleware** — `teleological / DEVELOP`
- Move: a `LanguageMiddleware` that gets the user's language from the **existing `me`/bridge response** (HC#2 — the bot owns no DB) + `language_code` default when unset, injects `t`/lang into handler `data`.
- Lands: every handler renders in the right language with no per-handler plumbing.
- WHY: this is the bot-side resolution seam; piggybacking on the call the bot already makes keeps it a thin wiring, not a caching subsystem → the goal gains localization without latency/infra cost.
- Priority HIGH · Confidence HIGH · Essentiality **core**

**7 · P5 · the call-site rework** — `teleological / DEVELOP`
- Move: `texts.NAME → t("NAME")` across the 9 flow files + the inline tail (callback answers, launch prompts, flood notices) + the keyboard labels.
- Lands: no English literal reaches a user from any bot handler or keyboard.
- WHY: this is the mechanical bulk that actually flips the bot multilingual; missing the inline tail leaves English islands → the goal's "fully localized" claim rests on catching all ~75, not just texts.py.
- Priority MED · Confidence HIGH · Essentiality **supporting** (mechanical, but the volume piece)

**8 · P6 · the F1 picker (+ change-language affordance)** — `teleological / DEVELOP`
- Move: an EN/TR/RU first-screen keyboard (`language_code`-seeded, shown trilingually pre-choice) that writes `User.language`; precede WELCOME; skip when already set; + a Profile "🌐 change language" / `/lang`.
- Lands: the user chooses (or confirms) a language once and can change it anytime.
- WHY: the picker is the founder's named F1 + the change-affordance de-risks a mis-default → the goal's onboarding-UX intent lands here, safely.
- Priority HIGH · Confidence MED (picker-vs-auto-detect is a founder dial) · Essentiality **core**

**9 · P9 · the TR/RU translations** — `teleological / DEVELOP`
- Move: write TR/RU copy for the catalog keys; keep **label-style** (dodge number-prefixed inflected nouns — the RU/TR plural trap).
- Lands: the catalog is filled; EN works without it, TR/RU land as written.
- WHY: parallelizable content that makes the localization real; the label-style guideline keeps the dict viable (no Fluent/ICU needed) → the goal ships correct copy cheaply.
- Priority MED · Confidence MED (sourcing/RU quality open) · Essentiality **supporting** (parallel)
- Meaning-gaps: sourcing (founder / LLM-draft-then-review / pro) — mid — RU quality risk if unreviewed.

**10 · Verify the user-reachable error subset** — `epistemic / TEST`
- Move: enumerate which of the 98 `HTTPException`s actually reach a user via `friendly_api_error` (the user paths: tasks/jump/verdict/submit-proof/faucet).
- Lands: a real count for T2's error-localization cost (vs the unverified "~10–20").
- WHY: route 11's cost is priced on a guess until this runs → the goal gains an honest T2 estimate before committing.
- Priority MED · Confidence HIGH · Essentiality **supporting** (gates route 11)

**11 · The T2 server tier** — `teleological / DEVELOP`
- Move: localize the user-reachable errors + the server-rendered `Notification.text` via the shared accessor reading `User.language`.
- Lands: no jarring English error/notification after a localized bot flow (the half-localized leak closed).
- WHY: closes the coherence gap server-side; once the loop is proven, this is what makes a real-money localized experience whole → core to the goal's full-coherence, but only after the dogfood.
- Priority MED · Confidence HIGH · Essentiality **core · @post-dogfood** (stance-gated; after route 10)

**12 · The open founder-decisions (the dials)** — `epistemic / CONSOLIDATE`
- Move: settle the first-ship scope line (T1-only vs +notifications), picker-vs-auto-detect (lean explicit), catalog backend (dict-now), translation sourcing.
- Lands: the remaining dials resolved so the build has no open forks.
- WHY: these are the only genuine choices left around a settled spine → resolving them lets the build proceed without re-litigation; the goal gains a decision-closed plan.
- Priority MED · Confidence HIGH · Essentiality **supporting**

**13 · The deferred graduations** — `teleological+epistemic / INVESTIGATE-FRONTIER`
- Move: name (not build) fe/ web (T3), the 98→error-codes refactor, the gettext/Babel backend, the P12 catalog-completeness test.
- Lands: a monitored post-MVP list with revival triggers (copy-growth → P12; scale → error-codes/gettext; web pilot → fe/).
- WHY: keeps the scale-tier visible without front-loading it → the goal stays right-sized now while preserving the path.
- Priority LOW · Confidence MED · Essentiality **peripheral · @scale**

**14 · Consolidate the finding** — `epistemic / CONSOLIDATE`
- Move: write `finding.md` — the i18n blueprint (spine) + the timing reorder + the build-piece sequence + the open dials + the refine-1 link + the inherited-commitments re-test.
- Lands: the inquiry's single durable deliverable, ready to act on.
- WHY: the deep-dive's value is only realized when compiled into one actionable finding → the goal (a design doc that settles + unblocks) lands here.
- Priority HIGH · Confidence HIGH · Essentiality **core**

---

## Excluded (candidate-concepts considered, rejected — with reasons)

- **fe-admin (staff dashboard) localization** — staff/operators work in English; not goal-relevant to member-language i18n (critique claim 7).
- **Full 98-error localization** — gold-plating; only the user-reachable subset (route 10) matters; the rest are dev/edge errors.
- **Adopt gettext/Babel/Fluent now** — premature; the dict suffices for ~75 keys × 3 langs (it's a deferred graduation, route 13). Not a now-route.
- **Author F2–F6 copy (explainer + templates/rules)** — that's the build-*after* (the i18n mechanism precedes it); a different inquiry's territory, not an i18n-deep-dive onward route.
- **Per-message adaptive language** — rejected at innovation (L3 over-engineering); language is a stable per-user setting.

## Telemetry

- Mode: root/project-space · entry: fresh
- Identities: 14 · teleological: 8 (DEVELOP 7, INVESTIGATE-FRONTIER 1) · epistemic: 6 (CONSOLIDATE 3, TEST 2, + the frontier's epistemic half) · high-priority: 8 · essential: 9 core (2 phase-gated) / 3 supporting / 1 peripheral / + investigations
- Individuations: build pieces kept split (P1 / P2+P3 / P4 / P5 / P6 / P9 — each a distinct build identity; P2+P3 merged as the one "i18n core" identity); lean-to-split honored. Uncertain individuations: none flagged. Stale: none (fresh).
- Convergence: territory swept at identity resolution; no new identities on re-sweep. Frontier flags: none (route 13 carries the @scale frontier as a route).
- Failure modes checked: not Manifestation-dump (pieces are distinct identities, not artifact-listing); not Over-merge (split-leaned); not Selection-creep (Priority/Essentiality attributive — no winner picked; the timing reorder is a route, not a chosen disposition); not Process-coupling (no control-flow moves; CONSOLIDATE-the-finding is a concept-route, not "conclude the loop").
- **Self-assessment: PROCEED** — 14 typed onward routes; the timing reorder + the language-profile TEST are the two HIGH/core gates; the build pieces are sequenced-but-attributive; deferred graduations parked with triggers.
