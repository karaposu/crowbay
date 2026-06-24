# Surfacing — F2 explainer / value message design space

## User Input

> Deep-dive F2 (the onboarding explainer/value message). Possibility-case (the explainer design space) + artifact grounding (the product's real value, the built i18n catalog, the refine-1 draft, the compliance surface). Territory: product-truth · value-claims+compliance · the legitimacy reframe · the differentiator · copy structure · i18n landing · UX sequence · audience. Keep the bold value, drop "trick", lead with real-verified-organic-humans. Tag + flag the frontier for Sensemaking.

**Mode:** possibility (design-space) + artifact-grounded · **Entry:** signal-first · **Territory:** explicit-bounded (the 8 regions of the F2 explainer).

---

## Traversal Trace (the surfaced facets)

| # | Region | Facet | Kind | Relevance | Conf | Note |
|---|---|---|---|---|---|---|
| 1 | A · product value | targeted demographic engagement (likes/follows/views, filtered by age/city/gender/affiliation via the matching engine) | PRODUCT-TRUTH | **core** | HIGH | the headline deliverable — real targeted people do real actions. This is genuinely deliverable. |
| 2 | A · product value | reach/traction for posts (LinkedIn, Reddit) | PRODUCT-TRUTH | sub | HIGH | deliverable; a second use-case. |
| 3 | A · product value | real-user app-testing (real people try your app, give feedback, may retain) | PRODUCT-TRUTH | **core** | HIGH | the **most legitimate** use-case — genuinely valuable, lowest compliance risk; a strong "safe hero". |
| 4 | A · product value | reviews (Google Maps / Trustpilot per F4–F6 templates) | PRODUCT-TRUTH | sub | MED | deliverable but the **highest compliance risk** (see facet 8). |
| 5 | A · product value | the deliverable↔outcome line: the *engagement* is deliverable (real people act); the *outcome* (algo boost / Discover) is a downstream **possibility**, not Crowdjump-guaranteed | PRODUCT-TRUTH | **core** | HIGH | the honesty fulcrum — sell the input boldly, hedge the outcome. |
| 6 | B · value claims | "overcome the algorithm" | VALUE-CLAIM | **core** | HIGH | KEEP (founder). Defensible via organic framing: real targeted engagement = real positive signal → reach. |
| 7 | B · value claims | "feature in Discover" | VALUE-CLAIM | **core** | HIGH | KEEP but **possibility, not guarantee** — "you may even feature in Discover". |
| 8 | B · value claims | "real / realistic reviews" | VALUE-CLAIM + COMPLIANCE | **core** | HIGH | KEEP but **SPICIEST**: the FTC 2024 fake-review rule + incentivized-review disclosure. Safe framing = *real users who actually try the thing, honest feedback* — NOT "buy 5-star reviews". |
| 9 | B · value claims | "targeted organic engagement" | VALUE-CLAIM | **core** | HIGH | KEEP — the core differentiator phrase. |
| 10 | B · value claims | "trick" | VALUE-CLAIM | **core** | HIGH | **DROP** (founder's explicit cut). Replaced by the legitimacy reframe. |
| 11 | B · compliance | the surface itself: IG/TikTok ToS restrict **incentivized/paid engagement**; FTC bans **fake/undisclosed-incentivized reviews** | COMPLIANCE-SURFACE | **core** | HIGH | real, and the founder owns the risk. The copy's job: as defensible as possible **while keeping the value bold** — not to overrule the founder. |
| 12 | C · positioning | **the legitimacy reframe (load-bearing):** real *verified organic humans*, not bots → genuine engagement → the algorithm *legitimately* rewards real signal | POSITIONING | **core** | HIGH | the spine — what makes the bold claims honest AND the differentiator. Replaces "trick" with "it's real, so it works". |
| 13 | C · positioning | the honest nuance: it's still **incentivized** (paid). "Real humans" makes it organic-*looking* + effective + more defensible, but paid-engagement stays ToS-gray — the reframe doesn't make it ToS-*clean* | POSITIONING + COMPLIANCE | **core** | HIGH | Sensemaking must land the **safest bold framing** (real/targeted/honest), not pretend the gray away. |
| 14 | C · positioning | the **verification mechanism** (Jumpers upload ID/diploma/follower-count/photo + screen-recording proof checked by AI) — the legitimacy + the differentiator | POSITIONING | sub | HIGH | how much to put in F2: a compact "real, verified people; proven by recording" line vs the full ID/diploma list (which can read surveillance-y/complex). |
| 15 | D · differentiator | verified + organic + targetable + proof-by-recording **vs** bot-farms / fake-engagement | POSITIONING | **core** | HIGH | the "why unique" — real humans, real proof. |
| 16 | E · copy structure | the founder's draft shape (hook → mechanism → use-case bullets) | COPY-STRUCTURE | **core** | HIGH | works; slightly long; a solid base to tighten. |
| 17 | E · copy structure | alternatives: punchy-short · story-led · benefit-first | COPY-STRUCTURE | sub | MED | the structure spread Innovation can explore. |
| 18 | E · copy structure | length — a Telegram onboarding screen, **not a wall** (~hook + 3–4 bullets) | COPY-STRUCTURE | **core** | HIGH | bounds the copy. |
| 19 | E · copy structure | lead use-case ordering: likes/targeting (the hero) vs app-testing (the safe-strong) vs reviews (careful — **probably not the lead**) | COPY-STRUCTURE | **core** | MED | a real ordering decision for Sensemaking. |
| 20 | E · copy structure | bot voice + brand (Jumper/Launcher kept English, informal address — from the F1 i18n decisions) | COPY-STRUCTURE | sub | HIGH | consistency with the shipped WELCOME tone. |
| 21 | F · i18n landing | F2 = catalog keys in EN/TR/RU (the built `src/i18n/`, 102 keys) | i18n | **core** | HIGH | how many keys: one `EXPLAINER` block vs `EXPLAINER_INTRO` + `EXPLAINER_USES` (split aids translation + reuse). |
| 22 | F · i18n landing | marketing copy is **harder to translate** (tone/idiom/persuasion) than UI strings | i18n | sub | HIGH | the founder (TR-native) should own TR; RU careful — a different bar than the UI strings. |
| 23 | G · UX sequence | /start → F1 language → **F2 explainer** → F3 welcome+menu | UX-SEQUENCE | **core** | HIGH | the placement (already decided in refine-1). |
| 24 | G · UX sequence | shown **once** (first contact, after language), not re-shown every /start; + a **"Got it / Let's go 🚀"** button → welcome; maybe a "Tell me more" expand | UX-SEQUENCE | **core** | HIGH | skippable, non-blocking; gated on a seen-flag or first-language-set. |
| 25 | H · audience | F2 is **Launcher-facing** (the buyer/payer) — the pitch is to the task-poster | AUDIENCE | **core** | HIGH | a Jumper-side explainer (earn money) is a *separate, future* thing — F2 is buyer copy. |

---

## State Summary

- **Territory echo:** the F2 explainer design space — product-truth, value-claims+compliance, the legitimacy reframe, the differentiator, copy structure, the i18n landing, the UX sequence, the audience.
- **Purpose echo:** surface the facets that let Sensemaking settle the explainer's positioning + copy + structure + the bold↔defensible balance, 3-language-native.
- **Coverage map:** product value (A) confirmed; value-claims+compliance (B) confirmed incl. the FTC/ToS surface; positioning/reframe (C) confirmed incl. the honest nuance; differentiator (D) confirmed; copy structure (E) confirmed; i18n (F) confirmed; UX (G) confirmed; audience (H) confirmed.
- **Confirmed-absent / not-in-F2:** a Jumper-facing explainer (different audience, future); F3–F6 content; any guarantee-of-outcome claim.
- **Concept-names:** the legitimacy-reframe (real-verified-organic→algo-rewards-real) · the deliverable↔outcome line (input bold, outcome hedged) · the compliance surface (ToS/FTC) · the safe-bold framing · the verification-mechanism line · lead-use-case ordering · the seen-once gate · Launcher-facing pitch · EXPLAINER catalog key(s).

---

## Frontier — open questions for Sensemaking

- **F-1 (per-claim boldness):** which claims stay fully bold (overcome-the-algorithm, targeted-organic, the engagement itself) vs which take a **possibility-hedge** (Discover, the algo *outcome*) vs which need **careful wording** (reviews — the FTC-spiciest)?
- **F-2 (the central tension — the safe-bold framing):** is "organic" honestly defensible for *paid/incentivized* engagement, and what is the **boldest still-defensible** wording? (lead with real-verified-targeted-humans + honest "real people genuinely engage" — sell the realness, hedge the outcome, careful on reviews.)
- **F-3 (structure):** copy structure + length + skippable + the "Got it" button + shown-once?
- **F-4 (lead use-case):** which use-case is the hero — likes/targeting (headline), app-testing (safest-strong), and where do reviews sit (careful, probably not lead)?
- **F-5 (i18n shape):** one `EXPLAINER` key vs split intro+uses; who writes/owns the TR/RU marketing copy?
- **F-6 (mechanism depth):** how much of the verification mechanism to surface (a compact legitimacy line vs the full ID/diploma/proof list)?
- **F-7 (deliverable depth):** does the dive end at positioning, or produce the **actual ship-ready copy** (lean: produce the copy + the positioning behind it, 3-lang)?

---

## Telemetry

- Mode: possibility + artifact-grounded · entry: signal-first
- Cycles: 1 (the 8-region sweep) · items surfaced: 25 facets · core: 17 · sub: 7 · side: 0 · umbrella: 0
- Sub-phase (boundary-discovery): not fired (explicit-bounded territory)
- Convergence: territory swept at facet resolution; no item filtered at uncertain-relevance; the compliance surface surfaced honestly (not suppressed despite the founder's keep-it-bold steer — the asymmetric-failure call: surface the risk so the copy can be both bold AND defensible).
- Workspace-overload: not fired
- Failure modes checked: Missed-relevance (mitigated — the FTC/ToS surface + the incentivized-engagement nuance + the audience-is-the-buyer facet caught, not just the copy); Surfaced-irrelevance (low); Territory-mis-binding (none).
- **Self-assessment: PROCEED** — the explainer design space is mapped: the product-truth grounds honest claims, the legitimacy reframe is the spine, the compliance surface is surfaced (bold↔defensible is the central tension), and 7 frontier flags + the lead-toward-ship-ready-copy are handed to Sensemaking.
