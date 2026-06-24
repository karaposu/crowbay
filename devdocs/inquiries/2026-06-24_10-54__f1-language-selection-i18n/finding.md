---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: F1 — language selection & internationalization (i18n) deep-dive

## Question

This inquiry is a deep-dive into one finding ("F1 — Language selection") from the first-run pilot report at `devdocs/scoped/1/refine1/initial.md`. That report watched the founder use the Crowdjump Telegram bot for the first time and noticed there is no language step: `/start` jumps straight to an English welcome screen. F1 proposed adding a language picker (English / Turkish / Russian) as the first screen, persisted per user, with everything afterward shown in the chosen language.

The founder's request: *"let's dive deep into this one — what it implies, what it should change, etc."* — including the one decision F1 named explicitly: **should the chosen language be stored on the backend account (so the bot and the web app agree) or only inside the bot?**

The goal was an analysis-and-design document (not an implementation) that exposes the full blast radius of internationalization, settles the architecture decisions, and does so without losing the reason the feature exists in the first place: the audience is Turkish/Russian-speaking, and the bot is currently English-only.

## Finding Summary

- **The design is sound and the storage question has a clear answer: store the language on the user's account** (a new `language` column on the `User` model). Two facts in the code make this the right home — see the Finding for both.

- **But the single most important conclusion is about *timing*, not design: don't build this yet.** The money-loop pilot — the project's actual priority — has never been run end-to-end. Internationalization is onboarding polish that belongs *after* the core loop is proven, and *just before* the first non-English users are invited. Building it now would be working on the wrong thing.

- **The founder's mental model needed two factual corrections.** First, the bot's copy is *not* all in one file (`texts.py`) — there's a scattered "tail" of English strings (button labels, quick confirmations like "Approved ✅") that the refactor must also catch, or they stay English. Second, "store it on the backend so the bot and web agree" is the right call, but for a sharper reason than stated: some user-facing text is generated on the *server* (error messages, notifications), and the server can't reach anything stored only inside the bot.

- **The mechanism is small and standard:** one lookup function — `t(key, language)` — over a dictionary of keyed strings, plus a piece of bot middleware that figures out the user's language once per message and hands the right text to every screen. The dictionary-vs-translation-library choice is a later, swappable detail; a plain dictionary is enough for three languages.

- **The language picker stays, but gets smarter:** Telegram already tells us each user's phone language (a signal the code currently ignores). Use it to pre-select a sensible default, so the picker becomes a one-tap *confirm* rather than a cold question — while still letting a user override it (important, because a Turkish user may have an English-set phone).

- **The work splits into three tiers, and only the first is needed for a pilot:** (1) translate the bot's own copy; (2) translate the server-generated errors and notifications; (3) translate the member web app. Tier 1 is the pilot need; tiers 2 and 3 are fast-follows. The staff dashboard is out entirely — operators can work in English.

## Finding

### Why this came up, and what "internationalization" actually means here

Crowdjump is a Telegram marketplace where task-posters pay verified people small amounts (in crypto or test-points) to do quick digital tasks, proven by screen-recording. The member-facing product is an aiogram-based Telegram bot. When the founder first walked through it, the bot greeted him in English and never asked what language he wanted. The proposed fix — a language picker — sounds small, but the founder correctly sensed it is "foundational and wide-reaching," because once you support more than one language, *every* piece of user-facing text has to learn which language to render in. This inquiry mapped exactly how wide that reach is, and what the right shape of the change is.

"Internationalization" (often shortened to "i18n") here means: every string a user sees can be produced in English, Turkish, or Russian, chosen per user.

### What the code already is (the starting reality)

Three facts about the current code shaped every conclusion below, so they're worth stating plainly up front:

1. **All bot copy is supposed to live in one file, but doesn't.** The file `src/bot/texts.py` holds about 51 English string constants, used around 61 times across the bot's nine flow files. But a sweep found a *tail* of user-facing English text living outside that file: quick pop-up confirmations ("Approved ✅", "Jumped! 🐦", "Forfeited"), a couple of in-flow prompts, the rate-limit notices, and — importantly — every button label (in `keyboards.py` and built inline in the launch flow). Counting these, the real translation surface is roughly **75 strings, not 51**. The founder's belief that "all copy is in `texts.py`" is the one premise that was factually wrong, and missing the tail would leave visible English islands in an otherwise-translated bot.

2. **The bot cannot read the database — it is a pure API client.** The bot opens no database sessions; it talks to the backend over HTTP. This matters for storage (below): the bot can't simply look up a user's language in the database — it has to receive it over the API.

3. **Some user-facing text is generated on the server, not in the bot.** There are 98 places in the backend that raise errors, and the bot relays many of them to the user verbatim ("Can't do that: insufficient balance…"). Notifications are also rendered on the server and stored, then read by both the bot and the web app. None of this text lives in the bot.

### Where the language should be stored (the named decision: resolved)

**Store it on the user's account — a new `language` column on the `User` model.** This is the right home for two reasons, and the second is the decisive one:

- The `User` record already serves both the bot (via the user's Telegram ID) and the web app (via email/password) — one account, two sign-in methods — and it already carries a per-user preference column (`notifications_muted`), so a `language` column fits an existing pattern exactly.

- More decisively: the server-generated text (errors, notifications) has no way to reach anything stored *only* inside the bot. The moment you want a notification or an error to appear in the user's language, the server must know that language — and the only place the server can read it is the shared account record.

A fair counter-argument was tested: the bot *could* keep language in its own local store (keyed by Telegram ID) and let the server stay English. This survives only if you accept a permanently half-English experience (translated prompts, then an English error) — and even then it's a *needless second copy* of a preference the account can already hold, given the bot is already making API calls to the backend. So the honest precise statement is: **the account is the cheapest and simplest home unconditionally, and it becomes strictly required the moment any server-rendered text needs translating.** ("Forced" — the word an earlier draft used — slightly overstates it; "the right home, and required at tier 2" is exact.)

One consequence of the bot being an API client: the bot learns a user's language by having the backend *include it in a response the bot already requests* (the account-bridge / "who am I" call made at `/start`). No new per-message database lookup, and no separate caching system, is needed at pilot scale.

### How the translation actually works (the mechanism)

The whole thing rests on one small, standard pattern:

- **A keyed catalog.** Every string becomes a named key mapping to its three translations — `key → {en, tr, ru}`.
- **One accessor function**, `t(key, language, **values)`, that looks up the key for the language and fills in any placeholders (many strings have them — "{n} Jumper(s)", "Budget: {amount} USDT"). If a translation is missing it falls back to English; if a key is missing it shows the key name loudly rather than failing silently.
- **One piece of bot middleware** that resolves the user's language once per incoming message and hands the right `t` to every screen, so individual screens don't each have to plumb the language through.

Two placement details matter:

- **The catalog and accessor must live in a neutral shared location** (for example, a new `src/i18n/` module), *not* inside the bot's package — because the server side (tier 2) needs to import and reuse the exact same catalog. Burying it in the bot would make the server unable to reach it cleanly.

- **The dictionary is not the only option, but it's the right one now.** A translation library (gettext/Babel, or aiogram's built-in Fluent support) brings real grammar machinery — notably plural rules — but for ~75 strings in three languages it's overhead. Keep the catalog a plain dictionary behind the `t()` function; the function's signature stays the same if you ever graduate to a library. One real correctness edge exists here and is covered under Open Questions (Russian plural grammar).

### The picker itself

Keep the founder's language picker, but make it a *confirmation* rather than a cold question. Telegram sends each user's phone language on every message (the code currently ignores this entirely). Use it to pre-select the most likely choice, so the first screen reads "we've set you to Turkish — tap to confirm or change." Still show the picker, because a Turkish user may have an English-set phone and we must not silently mis-default them. The picker writes the choice to the account; add a small "change language" entry (a profile button or a `/lang` command) so a wrong guess is always two taps from fixed.

### The headline: this is the right design at the wrong time

The design above is a sound blueprint. The most valuable conclusion of the whole deep-dive, though, is that **it should not be built next.**

The project's stated priority is the money loop — the post-pay-record-verify-settle cycle — and that loop has never been run end-to-end with real users (in the pilot run, the founder's own account had zero points and couldn't even fund a task). Internationalization came out of onboarding-polish observations. Building a 75-string refactor, a database migration, middleware, and a picker *before the core product loop is proven* is the classic pre-launch misordering: polishing the front door of a house whose plumbing isn't connected.

But the timing isn't simply "later" — it splits by pilot phase, and both halves are honest:

- The **first proof of the money loop is a solo dogfood** (the founder playing poster, doer, and operator). He reads English. That step needs **zero** internationalization.
- The **first *invited* pilot** brings in real users who are plausibly Turkish/Russian. An English-only bot could suppress their engagement and muddy the demand signal the pilot exists to read. So the bot-copy translation (tier 1) may genuinely be needed *there* — making it a pilot *enabler*, not polish.

So the right slot for this work is precise: **run the money-loop dogfood in English first; then, just before the first non-English invited pilot, build tier 1 (bot copy); defer the server tier and the web app to after the pilot.** Internationalization is neither "now" nor "post-launch" — it's gated to the moment a non-English user is about to be invited. The one fact that decides whether even tier 1 is needed for the *first* pilot is something only the founder knows: will those first invited users actually be non-English? That question should be answered before any of this is built.

### The build, in order (for when the gate opens)

When the timing gate opens, the build sequence is: add the `language` column and expose it on the account API → build the shared catalog + `t()` accessor → add the language middleware → rewrite the ~75 call sites (including the tail) to use `t()` → add the picker (with the change-language entry folded in). Translating the actual Turkish/Russian copy runs in parallel with all of this (English works without it). That sequence delivers tier 1 — a fully localized bot. The server tier (errors + notifications) and the web app come after, and the staff dashboard never.

## Next Actions

### MUST

- **What:** Treat this finding as a design blueprint that is *parked*, not a build order. Do not start the internationalization build now.
  **Who:** founder.
  **Gate:** condition-bound — remains parked until the money-loop dogfood has been run end-to-end.
  **Why:** prevents spending pre-launch effort on onboarding polish before the core product loop is proven; keeps priority on the money loop.

- **What:** Before building tier 1, confirm whether the first *invited* pilot users will actually be non-English (Turkish/Russian).
  **Who:** founder.
  **Gate:** condition-bound — answer before the invited-pilot step begins.
  **Why:** this single fact decides whether tier-1 internationalization is needed for the first pilot at all; building it for an English pilot would be wasted, skipping it for a Turkish pilot would distort the demand signal.

### COULD

- **What:** Enumerate which of the 98 backend error sites actually reach a user (via the bot's error relay), to get a real cost for the server tier instead of the current estimate ("~10–20").
  **Who:** whoever scopes tier 2.
  **Gate:** condition-bound — before pricing/committing the server tier.
  **Why:** the server-tier cost is currently a guess; a 20-minute grep of the user-facing paths (post-task, jump, verdict, submit-proof, faucet) turns it into a real number.
  **Depends-on:** MUST item "park the build." This COULD is GATED — do not act until the timing gate opens.

### DEFERRED

- **What:** Build the server tier (translate user-reachable errors + server-rendered notifications) and, later, the member web app.
  **Gate:** observable — after the money-loop pilot has run; server tier before real-money launch, web app when the web client enters a pilot.
  **Why (if revived):** closes the "half-translated" gap (translated bot, English error) for a coherent real-money experience.

- **What:** Add a catalog-completeness check (a test asserting every key exists in every language) and consider a translation library (gettext/Fluent) for plural grammar.
  **Gate:** condition-bound — the completeness check when the copy surface grows past the onboarding set (the explainer + task templates from the same pilot report) or a second translator joins; the library when count-heavy grammar becomes unavoidable.
  **Why (if revived):** prevents silent English islands as copy grows; the library earns its keep only when plural/grammar correctness can't be dodged by copy style.

## Reasoning

The design spine **survived** adversarial review intact: storing language on the account, the catalog-plus-accessor mechanism, the middleware injection, and the smarter picker all held. Nothing in the spine was killed.

Several claims were **refined** rather than accepted as-is:

- The claim that account-storage is "forced" was sharpened to "the cheapest home unconditionally, and strictly required once any server-rendered text is translated." The strongest counter (a bot-local store with an English server) was taken seriously and shown to survive only in a bot-copy-only world, and even there to be a pointless duplicate.

- The original middleware design proposed a per-message language fetch plus a cache. Review simplified this: since the bot already makes an account call at `/start`, the language can ride along on that existing response — no new call, no caching system, at pilot scale.

- The cost estimates split. The ~75-string surface is grounded (it came from an actual code sweep). The "~10–20 user-reachable errors" is an unverified estimate and was flagged for a quick enumeration before the server tier is priced.

The **most consequential move** was the timing reorder, which came from prosecuting a premise the design itself never questioned: *should this be built at all, right now?* Grounding that in the project reality (the money loop is the priority and hasn't been run; the pilot account had zero points) revealed the design answers *how* but dodged *when*. The honest resolution wasn't "do it later" — it was the phase-split: dogfood needs no translation; the invited pilot might. That reorder advances the founder's own goal (reach Turkish/Russian users) better than the original "build it now" framing did, because it spends the effort exactly when it produces a real signal.

Two founder premises were **factually corrected**, not as criticism but because the design depended on them: copy is not all in one file (there's a tail), and "so the bot and admin agree" is the right instinct for a slightly different reason (the server, not the admin dashboard, is what needs the shared language — the staff dashboard is out of scope entirely).

## Open Questions

### Blocked

- **Is tier-1 internationalization needed for the *first* invited pilot?** Cannot be answered until the founder decides who the first invited users are (their language). This gates the entire build.

### Monitoring

- **The Russian/Turkish plural-grammar edge.** A plain dictionary with simple placeholder-filling produces grammatically wrong counts in Russian (which has three numeric plural forms) and, differently, in Turkish. In practice the current copy is mostly "label-style" ("Budget: {n} USDT") which sidesteps grammatical agreement, so this is a copy-writing *guideline* (keep Turkish/Russian copy label-style; avoid "{n} <noun>" constructions) rather than an architecture problem — observable when count-bearing strings are translated and reviewed.

### Refinement Triggers

- **The dictionary-vs-library decision re-opens** if and when the copy grows count-heavy enough that label-style phrasing can no longer dodge plural grammar — at that point a translation library (gettext/Fluent) with real plural rules becomes worth its overhead.
- **The "park the build" decision re-opens** the moment the money-loop dogfood has been run and the next step is a non-English invited pilot.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
Phase I — Onboarding after /start (three screens, two are new)
F1 · Language selection — NEW, the first screen after /start.

Inline quick options: 🇬🇧 English · 🇹🇷 Türkçe · 🇷🇺 Русский. One tap.
Persist per user; everything after is shown in the chosen language.
Implication: this introduces i18n. Every user-facing string (texts.py) becomes keyed per-language, and the chosen language must be stored. Foundational and wide-reaching — touches all copy. Decision needed: store language on the backend account (so bot + web/admin agree) or bot-side only.

lets dive deep into this one, what it implies, what it should change etc.
```

</details>
