# Branch: F2 — explainer / value message deep-dive

## Source Input

```text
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

lets dive deeper into this one.
```

(Full CONTEXT / FOUNDER'S STEER / REAL SHAPE / WHY / NEGATIVE SPEC were passed to articulate_simple and live in `articulate_simple.md`.)

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-24_16-06__f2-explainer-value-message/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** I1
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none

## Question

**Item I1 (literal-statement, non-contaminating):** Dive deeper into F2 — the explainer / value message shown as the second onboarding screen (after the language pick, before the welcome): a short "what Crowdjump is + what you can do here" message; keep the bold value claims (overcome the algorithm, feature in Discover, real reviews, targeted organic engagement) because they're the service's worth, drop "trick", and the legitimacy is that it's real verified organic humans.

**What kind of ask this carries (MQ1 verdict-axis — preserved as ambiguities, not chosen):**
- the **explainer COPY** (write/finalize the message text, in the bot's voice, for the i18n catalog), and/or
- the **POSITIONING-framing** (the value proposition + the "organic-real-humans → the algorithm rewards real signal" reframe + the bold-vs-honest balance), and/or
- a **STRUCTURE-decision** (length · one-screen-vs-expandable · which use-cases lead · placement in the /start→language→explainer→welcome flow), and/or
- a **COMPLIANCE-tone-pass** (keep every claim, drop "trick", frame organic-not-fake, hedge "may feature in Discover" as possibility), and/or
- a **COMBINATION** (a full F2: positioning → copy → structure → compliance, authored EN/TR/RU).

**What action-endpoint is plausible (MQ3 intent-axis, WHAT — preserved as ambiguities):**
- **produce-the-shippable-copy** (the message, ready for the catalog), or
- **decide-the-positioning** (the value-frame the copy then expresses), or
- **explore-copy-options** (2–3 variants to choose from), or
- **resolve-the-compliance-wording** (the safe-but-bold phrasing of the existing claims).

*(MQA reconcile: MQ1 and MQ3 fold onto one joint axis — the deliverable's **scope × depth** (scope = positioning→copy→structure→compliance; depth = decide-frame → ship-ready-copy). The pipeline holds the depth open but should lean toward the **combination at ship-ready depth** — the actual 3-language copy, framed + compliance-passed — which "dive deeper" + the just-built catalog imply.)*

## Goal

**Deliverable shape (Deconstruct tuple):** the **F2 explainer — content + copy** (a positioning-grounded, compliance-passed onboarding message, ready for the i18n catalog in EN/TR/RU). Kinds: positioning/value-frame · the actual copy (bot voice) · structure (length · lead use-case · expandable?) · compliance-tone (drop "trick" · organic-not-fake · possibility-hedge) · i18n (3-language). Bounds: **F2 only**; keep the bold value; drop "trick"; a quick screen (not a wall); 3-language catalog-native; *not* building F3–F6.

**Motivations a good answer might serve (MultiDepth WHY-axis — preserved as ambiguities, not chosen):**
- **conversion / sell** — it's the pitch; the first substantive read; must compel a Launcher to use the product.
- **honest expectation-setting** — tell the user clearly what they're actually getting.
- **differentiation** — the "real verified organic workforce" is the unique angle vs bot/fake-engagement competitors.
- **defensibility** — keep the bold claims ToS/FTC-safe via the organic-real framing (risk management).
- **brand-voice** — set the product's tone from the very first screen.

A strong answer should serve **conversion + differentiation** (sell the real worth boldly) *and* **defensibility** (keep it ToS/FTC-safe) at once — the founder's steer is that these are not in tension because the engagement is genuinely real/organic.

**Context the answer needs that isn't in the raw input (MQ2 context-need — preserved as ambiguities):**
- **verdict:** the just-built **i18n catalog** (`src/i18n/`, 102 keys — F2 lands as keys in EN/TR/RU); the refine-1 F2 draft + the founder's note; the **brand decisions** (Jumper/Launcher kept English; informal address); the **product's real deliverable value** (targeted likes / reach / app-testing — to keep claims honest); the **platform-ToS / FTC-fake-review** surface; the onboarding sequence.
- **kinds:** copy-voice · positioning · product-truth · compliance · i18n.
- **stance:** launch-copy (shippable) vs draft-exploration; bold-marketing vs conservative-compliance; solo-founder / pre-launch.

**Negative spec — what would explicitly fail (MQ4 boundary exclusions):**
- excludes **the word "trick"**;
- excludes **watering the claims into vague mush** (the bold value MUST stay — the founder's "worth of the service");
- excludes **guarantees** ("you WILL feature in Discover" — possibility only);
- excludes **a wall of text** (it's a quick onboarding screen);
- excludes **building F3–F6** (this is F2's content only);
- excludes **authoring English-only-then-retrofit** (must be catalog-native in EN/TR/RU).

## Considered Articulations

**Item I1 — the F2 explainer deep-dive:**
1. **Copy-first (ship the message)** — Write the final explainer copy: bot-voice, value-bold, "trick"-free, organic-real-humans framed, ≤ one screen, as EN/TR/RU catalog keys ready to drop in. *(produce-shippable-copy)*
2. **Positioning-first** — Settle the value-frame ("an organic, *verified-human* workforce the algorithm rewards *because the engagement is real*" + the bold-but-honest balance + which use-cases lead) and let the copy express it. *(decide-positioning)*
3. **Options-spread** — Generate 2–3 distinct explainer variants (punchy-short / benefit-bulleted / story-led) across the bold↔honest space, for the founder to pick. *(explore-copy-options)*
4. **Compliance-pass** — Take the founder's draft and do the safe-but-bold rewrite: keep every claim, drop "trick", reframe organic-not-fake, hedge Discover as possibility. *(resolve-compliance-wording)*
5. **Structure-led** — Decide the screen's shape (length, lead use-case, one-shot vs expandable "learn more", placement in the flow), then fit copy to it. *(structure / stance)*

## Scope Check

**Question covers goal: YES.** The question (deep-dive F2 — copy + positioning + structure + compliance, keeping bold value, dropping "trick", 3-language) maps onto the goal's bounds (the explainer content+copy, F2-only, catalog-native, bold-but-defensible). IN-scope (Deconstruct bounds): the positioning/value-frame, the actual copy, the structure, the compliance wording, the 3-language rendering. OUT-of-scope (MQ4): "trick", watered-down claims, guarantees, walls of text, building F3–F6.

**Specific-vs-pattern check:** the user scoped to "this one" (F2). The inquiry addresses **F2's explainer as the unit** — but note that *within* F2, the load-bearing move is a reusable **positioning principle** ("real verified organic humans = the algorithm legitimately rewards real engagement"), which also informs F4–F6 template copy and the broader brand voice; the dive treats the positioning at that principle level while keeping the *deliverable* bounded to the F2 screen. Not widened to F3–F6.

*(Layer Commitment: omitted — F2 is a product feature's content/copy, not a discipline / protocol / framework artifact for from-scratch redefinition. Synthesis Trigger: omitted — the dive deepens one finding (refine-1 F2) using the F1 i18n context, not a roll-up of 2+ prior inquiry outputs.)*
