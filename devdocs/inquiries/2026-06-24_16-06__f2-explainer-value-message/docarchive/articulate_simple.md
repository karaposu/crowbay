# Articulate-Simple — F2 explainer / value message deep-dive

## User Input

> **F2 · Explainer / value message — NEW, the second screen.** [the refine-1 F2 block: the "what Crowdjump is + what you can do" message; the founder's draft copy — "organic, highly targetable digital workforce… overcoming social-media algorithms… realistic reviews… verified organic workforce"; the use-case bullets — targeted IG/TikTok likes by age/city/students, LinkedIn/Reddit reach, app-testing; the compliance flag on "trick the algorithm / Discover / reviews"] + **founder's note:** "these are okay. lets not use trick ofc, but overcome the algorithm etc or feature in discover etc are solid needed. this is the worth of these services." + **"lets dive deeper into this one."**
>
> [Full block + CONTEXT/STEER/SHAPE/WHY/NEGATIVE-SPEC preserved in the branch's Source Input.]

---

## Stage 1 — Itemize

**count = 1**

- **Item I1:** "Deep-dive F2 — the onboarding explainer/value message (the second screen, after the language pick, before welcome): what it should say, how to frame the value, the actual copy, its structure, and the bold-value↔compliance balance — keeping the value claims (algorithm / Discover / reviews / targeted organic engagement), dropping 'trick', and leading with the real-verified-organic-humans legitimacy."

*Keep-together:* "dive deeper" is one exploration with facets (copy / positioning / structure / compliance), not multiple independent work items → one item.

---

## Item I1 — articulation

### Stage 2 — Meta-questions + MQA

**MQ1 (verdict-axis) — "What is the user asking for?"**
*identified-ambiguities-list:*
`[ explainer-COPY (write/finalize the actual message text, in the bot's voice, for the i18n catalog) / POSITIONING-framing (settle the value proposition + the "organic-real-humans = the algorithm rewards real signal" reframe + the bold-vs-honest balance) / STRUCTURE-decision (length · one-screen-vs-expandable "learn more" · which use-cases lead · placement in the /start→language→explainer→welcome flow) / COMPLIANCE-tone-pass (keep every claim, drop "trick", frame organic-not-fake, hedge "may feature in Discover" as possibility not guarantee) / COMBINATION (a full F2: positioning → copy → structure → compliance, authored EN/TR/RU) ]`

**MQ2 (context-need axis) — "What context does the response need that isn't in the statement?"**
*identified-ambiguities-list:*
- **verdict:** the just-built **i18n catalog** (`src/i18n/`, 102 keys — F2 copy lands as keys in EN/TR/RU); the refine-1 **F2 draft + the founder's note**; the **brand decisions** (Jumper/Launcher kept English; informal address); the **product's real deliverable value** (what the service actually does — targeted likes, reach, app-testing — needed to keep claims honest); the **platform-ToS / FTC-fake-review** sensitivity surface; the **onboarding sequence** (where F2 sits).
- **kinds:** copy/voice (bot tone) · positioning (value prop) · product-truth (what's actually deliverable, so claims are honest) · legal/compliance (ToS/FTC) · i18n (3-language catalog copy).
- **stance:** launch-copy (real, shippable) vs draft-exploration; bold-marketing vs conservative-compliance; solo-founder / pre-launch.

**MQ3 (intent-axis, WHAT) — "What is the user trying to accomplish?"**
*identified-ambiguities-list:*
`[ produce-the-SHIPPABLE-copy (endpoint = the message, ready for the catalog) / decide-the-POSITIONING (endpoint = the value-frame the copy then expresses) / explore-COPY-OPTIONS (endpoint = 2–3 variants to choose from) / resolve-the-COMPLIANCE-wording (endpoint = the safe-but-bold phrasing of the existing claims) ]`

**MQ4 (boundary-axis) — "What is the user explicitly excluding?"**
*identified-ambiguities-list:*
`[ excludes: the word "trick"; excludes: watering the claims into vague mush (the bold value MUST stay — the founder's "worth of the service"); excludes: guarantees ("you WILL feature in Discover" — possibility only); excludes: a wall of text (it's a quick onboarding screen); excludes: building F3–F6 (this is F2's content only); excludes: authoring English-only-then-retrofit (must be catalog-native in 3 languages) ]`
*(Routing, Edge 2: "drop trick / keep bold / no guarantees / not a wall / F2-only" are stated in-context → intrinsic exclusions at MQ4.)*

**MQA — reconcile / surface / ALIGNED:**
**reconcile.** MQ1 (copy / positioning / structure / compliance / combo) and MQ3 (produce-copy / decide-positioning / explore / resolve-compliance) fold onto one joint axis: **the F2 deliverable's SCOPE × DEPTH** — scope spanning *positioning → copy → structure → compliance*, depth ranging *decide-the-frame → ship-ready-copy*. The two MQ sets are the same deliverable seen at different scope/depth points. (Given "dive deeper" + the launch-copy stance + the just-built catalog, the field leans toward the **combination at ship-ready depth** — the actual 3-language copy, framed + compliance-passed — but the pipeline holds the depth open.)

### Stage 3 — Deconstruct + MultiDepth

**Deconstruct — tuple `(deliverable, kinds, bounds)`:**
- **deliverable:** the **F2 explainer — content + copy** (a positioning-grounded, compliance-passed onboarding message, ready for the i18n catalog in EN/TR/RU). It is copy/content + the positioning behind it + a structure spec — *not* code (though it lands in the catalog).
- **kinds:** positioning/value-frame · the actual copy (bot voice) · structure (length · lead use-case · expandable?) · compliance-tone (drop "trick" · organic-not-fake · possibility-hedge) · i18n (3-language).
- **bounds:** F2 only (the explainer screen); keep the bold value; drop "trick"; a quick screen (not a wall); 3-language catalog-native; **not** building F3–F6.
- *Late-split check:* positioning + copy + structure + compliance are facets of ONE explainer deliverable → no late-split; count stays 1.

**MultiDepth — literal-statement (non-contaminating):**
"Dive deeper into F2 — the explainer / value message shown as the second onboarding screen (after the language pick, before the welcome): a short 'what Crowdjump is + what you can do here' message; keep the bold value claims (overcome the algorithm, feature in Discover, real reviews, targeted organic engagement) because they're the service's worth, drop 'trick', and the legitimacy is that it's real verified organic humans."

**MultiDepth — identified-purpose-motivation-ambiguities (WHY-axis):**
*identified-ambiguities-list:*
`[ conversion/sell (it's the pitch — the first substantive read; must compel a Launcher to use the product) / honest-expectation-setting (tell the user clearly what they're actually getting) / differentiation (the "real verified organic workforce" is the unique angle vs bot/fake-engagement competitors) / defensibility (keep the bold claims ToS/FTC-safe via the organic-real framing — risk management) / brand-voice (set the product's tone from the very first screen) ]`

### Stage 4 — Rephrase — considered articulations

(Bounded by: deliverable = explainer copy+positioning, 3-lang · aggregated ambiguities = depth(positioning↔copy) + structure + compliance + bold-vs-hedge · NOT-list = no "trick"/no-mush/no-guarantee/no-wall/F2-only · substrate = warm: the project + the just-built i18n catalog + the founder's steer.)

1. **Copy-first (ship the message):** Write the final explainer copy — bot-voice, value-bold, "trick"-free, organic-real-humans framed, ≤ one screen — as EN/TR/RU catalog keys ready to drop in. *(produce-shippable-copy)*
2. **Positioning-first:** Settle the value-frame — "an organic, *verified-human* workforce the algorithm rewards *because the engagement is real*" + the bold-but-honest balance + which use-cases lead — and let the copy express it. *(decide-positioning)*
3. **Options-spread:** Generate 2–3 distinct explainer variants (e.g. punchy-short / benefit-bulleted / story-led) across the bold↔honest space, for the founder to pick. *(explore-copy-options)*
4. **Compliance-pass:** Take the founder's draft and do the safe-but-bold rewrite — keep every value claim, drop "trick", reframe organic-not-fake, hedge Discover as possibility — as the focused deliverable. *(resolve-compliance-wording)*
5. **Structure-led:** Decide the screen's shape — length, lead use-case, one-shot vs an expandable "learn more", and its place in the flow — then fit copy to it. *(structure / stance)*

---

## Statement-level bundle

- **Itemize count:** 1
- **Per-item identifiers:** I1
- **Self-check (LAYER 1, single LIGHT pass):** Mode 1 not-fired · Mode 2 not-fired · Mode 3 not-fired · Mode 4 not-fired · Mode 5 not-fired (MQ2 has verdict+kinds+stance) · Mode 6 not-fired · Mode 7 not-fired (all 2-shape) · Mode 8 not-fired (MQ3 = WHAT endpoints; MultiDepth = WHY motivations; no conflation) · Mode 9 not-fired (variants preserve shape, span ambiguities, exclude NOT-list vocab, within substrate). **Zero fires.**
- **Perceived friction:** low.

## Self-assessment verdict

**HIGH-PROCEED**
