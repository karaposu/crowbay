# Refine 1 — Initial findings (first-run pilot: bot onboarding + task creation)

**Source:** first live run of `@crowdjump_bot` (native mode), founder walking the **Launcher** path
(`/start` → Launch a task → confirm). Evidence: 8 interaction screenshots in `debug_ss/`
(`IMG_0247`–`IMG_0254`).
**Nature:** a findings + product-spec report — *not* an implementation. Scope = the **Launcher
onboarding** and the **task-creation front-end** in the Telegram bot.
**Grounded against code:** `src/bot/flows/start.py` (entry), `src/bot/flows/launch.py` (the 6-step
launch flow), `src/bot/texts.py` (copy).

---

## 1. What the run actually showed (current state)

- **`/start` jumps straight to the menu.** `cmd_start` → `ensure_account` → `texts.WELCOME` +
  `keyboards.main_menu()`. There is **no language step and no explainer** — the very first screen is
  "Welcome to Crowdjump! Launch a task — the crowd jumps on it…" (`IMG_0247`).
- **The launch flow is fully free-form.** Six steps (`launch.py`): 1·Description (free text) →
  2·Money (budget/pay/jumpers) → 3·Filters (location/age/gender) → 4·Deadline → 5·Approval →
  6·Confirm. Step 1 is a bare prompt: *"What should Jumpers do? Describe the task in your own words."*
  — **no examples, no templates** (`IMG_0247`). The founder typed `Follow my instagram page` and
  `Only from antalya` as raw text.
- **The flow itself admits the free-form weakness.** The confirm card warned:
  *"⚠️ Location is free text only — it won't constrain matching until parsed"* (`IMG_0253`).
- **(Expected, out of scope)** Launch blocked at the end: *"insufficient balance: owner 7 has 0
  POINTS, needs 20.0"* (`IMG_0254`) — the bridged Telegram account (user id 7) has no points yet;
  it needs the operator **faucet**. Noted only; not part of this refine.

> Positive note: the bot↔backend bridge **works** — `/start` created a real account (id 7) and the
> whole 6-step flow ran end-to-end up to funding.

---

## 2. Findings & desired behavior

### Phase I — Onboarding after `/start` (three screens, two are new)

**F1 · Language selection — NEW, the first screen after `/start`.**
- Inline quick options: **🇬🇧 English · 🇹🇷 Türkçe · 🇷🇺 Русский**. One tap.
- Persist per user; everything after is shown in the chosen language.
- *Implication:* this introduces **i18n**. Every user-facing string (`texts.py`) becomes keyed
  per-language, and the chosen language must be stored. Foundational and wide-reaching — touches all
  copy. **Decision needed:** store language on the **backend account** (so bot + web/admin agree) or
  bot-side only.

**F2 · Explainer / value message — NEW, the second screen.**
- After the language pick, a short "what Crowdjump is + what you can do here" message.
- **Founder's draft copy (lightly tidied; intent preserved):**

  > **Crowdjump is your way to access an organic, highly targetable digital workforce** — for
  > overcoming social-media algorithms and getting realistic reviews. It works because **Jumpers
  > (the task-doers) upload task-related verifications** (ID, diploma, Instagram follower count,
  > their photo), and **task approval is done from each Jumper's screen-recording, checked by AI.**
  > That verified, organic workforce is what makes Crowdjump unique.
  >
  > **With Crowdjump you can:**
  > - Get likes for Instagram / TikTok from a specific group — e.g. **ages 18–25, only your city,
  >   only university students.** Targeted, organic engagement that the algorithm reads as real.
  > - Give a LinkedIn or Reddit post real reach and traction.
  > - Let real people **test your app** — and if they like it, they might keep using it.
  > - …and a lot more.

- *Flag (honest, not blocking):* claims like "trick the algorithm / feature in Discover" and
  "get reviews" touch **platform-ToS and fake-review/FTC** sensitivities. Keep the founder's intent,
  but worth a tone/compliance pass on the exact wording before launch.
  My note: these are okay. lets not use trick ofc, but overcome the algorithm etc or feature in discover etc are solid needed. this is the worth of these services. 

**F3 · Welcome + menu — EXISTS, becomes the third screen.**
- Today's `WELCOME` + `main_menu()` simply moves to *after* F1+F2. Minor re-order.

**Desired onboarding sequence:** `/start` → **F1 language** → **F2 explainer** → **F3 welcome+menu**.

---

### Phase II — Task creation: from free-text to guided templates (launch Step 1)

**F4 · Step 1 becomes a template chooser (with examples).**
- Replace the bare free-text prompt with **examples + 4 ready templates** as the first choice:
  1. 📱 **Social media interaction**
  2. 📍 **Google Maps reviews**
  3. 🧪 **Test my app**
  4. ✍️ **Other short digital task** — free-text (today's path, kept as the escape hatch)
- (4) preserves the current free-form flow for anything that doesn't fit a template.

**F5 · Drill-down — "Social media interaction".**
- → platform list: **Instagram · TikTok · X · Reddit · LinkedIn · Other**.
- → on a platform pick, show that platform's **RULES screen** (allowed / not allowed) *before* the
  Launcher composes the task.

**F6 · The RULES (per template / platform) — the guardrails.**
- A bounded "what's allowed / not allowed" the Launcher must work within. Founder's examples for
  **Instagram**:
  - **One account per task** (a task targets a single page/account).
  - **Total work ≤ ~1.5 minutes.**
  - **≤ 10 steps.**
  - **Volume cap:** liking ~5 posts is OK; ~10 is **not**.
  - **Organic warm-up allowed/encouraged:** *"open my page, scroll, look at the photos/stories,
    then like them"* — so the action reads as human, not botty.
- **Google Maps reviews:** similar — **one place per task** (+ likely review-authenticity rules,
  TBD).
- These numbers are not decoration — they keep each job **short, cheap, and verifiable**, keep the
  action **organic/policy-safe**, and define **exactly what the verdict checks**.

---

## 3. The through-line (why these findings cohere)

The run exposed the product as **fully free-form**, and the flow itself flagged the cost ("location
is free text… won't constrain matching"). Free-form tasks are hard to **match**, hard to **price**,
hard to **verify**, and easy to make **policy-violating**.

The **templates + per-platform rules** convert free-form intent into **bounded, known, verifiable
task shapes**, which directly serves four things at once:
- **Matching** — a structured target (platform + account) instead of raw text.
- **Pricing** — bounded effort (≤1.5 min / ≤10 steps) → a sane per-Jumper price.
- **Verification** — the rules *are* the observable criterion the screen-recording is checked
  against (ties to the proof-verdict / observable-criterion design).
- **Platform-safety** — the volume/step caps keep paid actions looking organic.

It also reduces what the **clarifier** (`CLARIFIER_BACKEND`, `LaunchFlow.clarify`) must fix: a
templated task arrives already constrained, so there's less ambiguity to clarify after the fact.

---

## 4. Where each finding lands (pointers for later)

| Finding | Code surface |
|---|---|
| F1 language | `start.py:cmd_start` (insert language step first); new language keyboard; `texts.py` → i18n-keyed; a stored `language` (backend account field vs bot-side) |
| F2 explainer | new copy in the i18n layer (×3 languages); shown between language + welcome |
| F3 welcome | re-order in `start.py` |
| F4–F6 templates | `launch.py` — the `LaunchFlow.desc` step expands into template-pick → platform-pick → rules-ack sub-states; a **new task-templates/rules module** (per-platform policy as data); `texts.py` |
| backend | likely a task **template/type + structured fields** (platform, target, action) so the choice persists past the bot for matching/verification — today `desc` is just free text |

---

## 5. Open questions (for you to decide)

1. **Language storage:** on the backend account (shared with web/admin) or bot-only? Ship EN/TR/RU
   as the first three (confirmed)?
2. **Templates:** are these 4 the launch set? Keep "Other short digital task" always available as
   the free-text escape?
3. **Rules — hard vs soft:** are the numbers (1.5 min, 10 steps, 5 likes, one account) **enforced
   limits** or **shown guidance**? Who owns/tunes them?
4. **Rule coverage:** ship Instagram + Google Maps rule-sets first and stub the rest (TikTok / X /
   Reddit / LinkedIn)?
5. **Explainer claims:** keep "trick the algorithm / feature in Discover" as-is, or soften for
   platform-ToS / fake-review exposure?
6. **Refine-1 scope:** spec only, or implement **onboarding (F1–F3)** first as the smaller piece,
   then **templates (F4–F6)**?

---

## 6. Explicitly out of scope for refine-1

- The points **faucet** / "0 POINTS" funding (operator grants points — a separate M1 step).
- The **verification/criterion engine** itself (templates *feed* it; building it is downstream).
- Any change to the money / filters / confirm steps (2–6), which ran correctly in the pilot.

---

## 7. Sequencing decision — ADOPTED (the timing reorder)

> Engaged from the F1 deep-dive's onward route-field (route 1, "the timing reorder"), `devdocs/inquiries/2026-06-24_10-54__f1-language-selection-i18n/routelister.md`. This section **governs the whole onboarding track above** — it places F1–F6 (and the i18n build) in the real project sequence relative to the money loop.

The F1 deep-dive (`devdocs/inquiries/2026-06-24_10-54__f1-language-selection-i18n/finding.md`) concluded the i18n design is the *right blueprint at the wrong time*. Generalized, that places this **entire onboarding/i18n track behind the money loop**. The adopted order:

1. **NOW — prove the money loop in English (solo dogfood). Not onboarding, not i18n.** The founder runs the full loop alone (poster + doer + operator). The first blocker is funding: grant points to the launcher via the operator faucet (the "owner 7 has 0 POINTS" wall from the pilot screenshots), then post a task → claim it → submit a recording → rule the verdict → confirm points settle exactly-once. This proves the loop end-to-end at zero money.

2. **AFTER the loop is proven — line up the invited pilot.** Decide the launch stance; pick the first invited users; **answer the one gating question: are those first users non-English (Turkish/Russian)?**

3. **JUST BEFORE the first non-English invited pilot — build onboarding + i18n tier-1.** This is where F1–F6 and the i18n mechanism (bot-copy translation) belong. Build the i18n mechanism *first*, then author the F2 explainer / F3 welcome / F4–F6 templates as keys in three languages (not English-then-retrofit). **If the first invited users are English, this whole step waits.**

4. **FOR controlled real-money launch — i18n tier-2** (server-rendered errors + notifications).

5. **DEFERRED** — the member web app's i18n, the error-code refactor, the catalog-completeness test (revival triggers live in the F1 finding).

**Gate RESOLVED (route 2, 2026-06-24):** the founder confirmed the user base is **trilingual (Turkish + English + Russian) from the very first invited users.** So the step-2 gating question is answered **yes** — i18n **tier-1 (all three languages) is a confirmed prerequisite for the first invited pilot**, not a maybe (the "if the first users are English, this step waits" branch in step 3 is now dead). The dogfood (step 1, solo, English) is unaffected and still comes first. One refinement this triggers: because the pilot is trilingual, consider pulling the handful of **most user-visible server errors** into tier-1 as well (so the English-error leak isn't jarring across three languages); the full server tier + web app stay fast-follow / deferred.

**OVERRIDE (2026-06-24):** the founder elected to **build i18n tier-1 NOW** — wanting all three languages usable immediately (including for their own testing), not parked behind the dogfood. This reverses the step-1-first ordering for i18n specifically: the trilingual bot is being built now, ahead of / in parallel with the dogfood. (The money loop is still the priority for *launch*; this is the founder's explicit call to have the product trilingual from the very start.) Build proceeds per the F1 finding's blueprint.

**PROGRESS (2026-06-24):**
- ✅ **Step 1 (the money-loop dogfood) — DONE.** `src/scripts/dogfood_money_loop.py` ran faucet→fund→claim→submit→verdict→settle through the real routes: exactly-once + conserved (100 = 90 + 9 + 1) across the payout *and* refund paths. The settlement engine is proven live. **Not yet covered:** the proof-capture file-flow (real recording upload → SUBMITTED — the script shortcuts it) + the real multi-user invited pilot.
- ✅ **i18n tier-1 — DONE + live** (trilingual TR/EN/RU bot; full build per the F1 finding).
- ▶ **Next:** the proof-capture file-flow check (a real recording through the bot), then the invited trilingual pilot.

**What this resolves for refine-1:** the open question in §5 ("spec only, or start implementing — onboarding first?") is now answered — **neither yet.** The onboarding track (F1–F6) is *parked* behind the money-loop dogfood and *gated* to the invited pilot. This report stands as the design spec; the build waits for its slot. The immediate next move is **the money-loop dogfood (step 1 above)**, not anything in this report.

---

## 8. Review-task compliance — PREPARED (for the F4–F6 build)

> Engaged from the F2 deep-dive's onward route-field (route 6, "the review-disclosure operational item"), `devdocs/inquiries/2026-06-24_16-06__f2-explainer-value-message/routelister.md`. Recorded here, not in the bot, because **review-type tasks don't exist yet** — F4 (template chooser) and F6 (per-platform rules) are *specs in this report*, not code. This bakes the requirement in **before** the template is built, so it isn't retrofitted afterward. The F2 explainer copy already handles reviews carefully (careful wording, never the lead); this is the operational backing for that.

**The headline the founder should see: reviews are the single highest-compliance-risk template — riskier than engagement or app-testing.** Two *separate* problems stack on review tasks, and only one of them is fixable with copy:

| Problem | Who | Disclosure fixes it? |
|---|---|---|
| **Undisclosed material connection** (paid, didn't say so) | FTC (US law, 2024 fake-review rule) | ✅ **Yes** — the disclosure below satisfies this. |
| **Incentivized reviews banned outright** | Google / Yelp / Trustpilot **platform policy** | ❌ **No** — these prohibit paid/incentivized reviews *disclosed or not*. A correctly-disclosed paid review **still violates Google's policy.** |

So the disclosure is **necessary but not sufficient.** It makes a review task *FTC-honest*; it does **not** make it *platform-compliant*. This is the same shape as the F2 critique headline (the words can maximize defensibility but can't confer immunity) — here it's sharper, because for reviews the platform ban is categorical, not gray.

**(a) The gate — only when review tasks go live.** This requirement and copy activate **only if/when** the F4 "Google Maps reviews" template (and any other review template) is actually built. Until then it's a prepared spec, not an active obligation.

**(b) The FTC disclosure requirement.** When a review template ships, the review-*task* must carry a material-connection disclosure that the Jumper applies to the review itself (#ad / "I was compensated"), plus an honesty constraint (the review must reflect genuine experience — never "leave 5 stars"). Drafted copy, ready to become catalog keys (`REVIEW_DISCLOSURE_*`) when the template is built:

- **EN:** `⚠️ This is a paid task. If you leave a review, you must clearly state you were compensated (e.g. add "#ad" or "I received compensation for this review"). Reviews must be honest and based on genuine experience — never post a rating you don't mean.`
- **TR (draft):** `⚠️ Bu ücretli bir görevdir. Bir değerlendirme bırakırsan, karşılığında ödeme aldığını açıkça belirtmelisin (örn. "#reklam" ekle veya "Bu değerlendirme için ödeme aldım" yaz). Değerlendirmeler dürüst ve gerçek deneyime dayalı olmalı — hissetmediğin bir puanı asla verme.`
- **RU (draft):** `⚠️ Это оплачиваемое задание. Если вы оставляете отзыв, вы обязаны прямо указать, что получили вознаграждение (напр. добавьте "#реклама" или «Я получил вознаграждение за этот отзыв»). Отзывы должны быть честными и основанными на реальном опыте — никогда не ставьте оценку, которой не считаете.`

  (TR/RU are drafts — founder-owned final pass, same as all marketing copy.)

**(c) The honest caveat + recommendation.** Because disclosure ≠ platform-compliance, **do not treat the disclosure copy as clearing review tasks to launch.** Recommendation:
  1. **Gate review tasks on the legal/ToS review** (the F2 route 7 public-launch gate, and §5 open-question 5 here) — they cannot ship on copy alone.
  2. **Consider deferring or de-scoping review templates** from the *first* launch template set. F4's other options (social engagement, app-testing) are materially lower-risk; engagement/app-testing can lead while reviews wait for the legal call.
  3. If review tasks do ship, the disclosure above is **mandatory**, not optional — it's the floor, not the ceiling.

**Status:** prepared / phase-gated `@review-tasks`. No code, no active obligation today; this is the requirement + the risk flag, sitting where the F4–F6 build will read it.
