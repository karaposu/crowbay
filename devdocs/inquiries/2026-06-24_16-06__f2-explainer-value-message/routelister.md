# Routelister — F2 explainer: onward route-field

## User Input

> territory: this inquiry's artifacts (_branch + the 6 discipline outputs). goal: turn the concluded F2 deep-dive into onward directions — the ship-ready copy, the build pieces, the founder decisions, the legal-posture gate. [Concluded model + route-field seeds in the invocation.]

**Mode:** root / project-space (breadth) · **Entry:** fresh · **Goal:** a bold-AND-defensible 3-language explainer that ships for the pilot, with the real public-launch gate (the legal/ToS posture) named.

## Map Header

- **Identities (routes):** 9 · **High-priority:** 5 · **Essential (core):** 6 (2 phase-gated: `@public-launch`, `@review-tasks`)

## Route Index

| # | Direction | Engage | Pri | Ess | ✓ |
|---|---|---|---|---|---|
| 1 | Choose the copy variant (A full vs B punchy) | CONSOLIDATE | HIGH | core | ✅ founder chose **Variant A (full)** |
| 2 | Add the EXPLAINER catalog keys (en/tr/ru) | DEVELOP | HIGH | core | ✅ done — EXPLAINER_INTRO/USES/BTN_GOT_IT × 3 langs (105 keys, guard green) |
| 3 | Build the F2 screen + the onboarding-vs-change gate | DEVELOP | HIGH | core | ✅ done + live — shows once after first language pick; "Got it"→welcome; had-prior-language gate (no schema) |
| 4 | Founder TR review + RU check | DEVELOP | MED | supporting | ✅ founder reviewed — **good as-is** (TR + RU approved) |
| 5 | The optional how-it-works bridge line | CONSOLIDATE | LOW | peripheral | |
| 6 | The review-disclosure operational item | DEVELOP | MED | core·@review-tasks | ✅ prepared — refine1 §8: FTC-disclosure copy (EN/TR/RU) + the honest caveat (disclosure ≠ platform-compliance) + gate-on-legal-review recommendation |
| 7 | The legal/ToS + FTC posture review (the public gate) | INVESTIGATE-FRONTIER | HIGH | core·@public-launch | |
| 8 | The value-bold / violation-silent rule (all copy) | CONSOLIDATE | MED | supporting | |
| 9 | Consolidate the finding | CONSOLIDATE | HIGH | core | |

---

## Per-route records

**1 · Choose the copy variant** — `epistemic / CONSOLIDATE`
- Move: pick **Variant A (full)** or **Variant B (punchy)** as the shipping explainer (both written in `innovation.md`).
- Lands: one chosen copy, ready to become catalog keys.
- WHY: everything downstream (keys, screen, translation) needs *the* text → the goal can't ship without this one founder pick. (Recommended default: A — it sells properly; B if minimal is preferred.)
- Priority HIGH · Confidence HIGH (both ready) · Essentiality **core**

**2 · Add the EXPLAINER catalog keys** — `teleological / DEVELOP`
- Move: add `EXPLAINER_INTRO` + `EXPLAINER_USES` + `BTN_GOT_IT` to `src/i18n/` `en.py`/`tr.py`/`ru.py` with the chosen copy.
- Lands: the copy lives in the catalog; `i18n.missing_keys()` stays empty.
- WHY: the copy must be catalog-native (the F1 i18n decision) for the bot to render it in 3 languages → the goal's 3-language requirement lands here.
- Priority HIGH · Confidence HIGH · Essentiality **core**
- Guidance · "mirror the F1 key pattern" (bc the catalog + completeness guard already exist)

**3 · Build the F2 screen + the onboarding-vs-change gate** — `teleological / DEVELOP`
- Move: a handler that, **after the first language pick**, renders `EXPLAINER_INTRO`+`EXPLAINER_USES` + a "Got it 🚀" button → welcome; the gate (P6) shows it **only** on the first pick via a **had-prior-language check** in the shipped `cb_set_language` (no schema).
- Lands: the explainer appears once at onboarding, never on a `/lang` change or returning `/start`.
- Touches: `start.py:cb_set_language` (the insertion + the gate) · a new "Got it" callback → welcome.
- WHY: without the screen the copy never shows; without the gate it wrongly re-shows on every language change → the goal needs both, plugged into the already-shipped F1 picker flow.
- Priority HIGH · Confidence HIGH · Essentiality **core**

**4 · Founder TR review + RU check** — `teleological / DEVELOP`
- Move: the founder finalizes the **Turkish** marketing copy; a native check on the **Russian** draft.
- Lands: persuasion-quality TR/RU (a higher bar than UI strings).
- WHY: marketing copy is harder to translate than UI strings; the founder owns the TR tone → the goal's 3-language *quality* depends on it. (Parallel — EN ships first; TR/RU fill in.)
- Priority MED · Confidence MED (drafts ready, review pending) · Essentiality **supporting** (parallel)

**5 · The optional how-it-works bridge line** — `epistemic / CONSOLIDATE`
- Move: decide whether to add one closing micro-line hinting the *how* ("Post a task, pick who + how much — the crowd jumps on it.").
- Lands: a value→action bridge on the first screen, or not (F3 covers the how anyway).
- WHY: a small conversion nicety; the goal lands without it (F3 + the launch flow carry the mechanics) → peripheral.
- Priority LOW · Confidence HIGH · Essentiality **peripheral**

**6 · The review-disclosure operational item** — `teleological / DEVELOP`
- Move: add an **incentivized-review material-connection disclosure** (#ad / "compensated") at the review-*task* level.
- Lands: review-type tasks carry the FTC-required disclosure.
- WHY: the copy is FTC-clean but the *service* (paid reviews) needs disclosure → the goal's defensibility on reviews completes here, but only **when review-type tasks actually go live**.
- Priority MED · Confidence HIGH · Essentiality **core · @review-tasks** (phase-gated)

**7 · The legal/ToS + FTC posture review (the public gate)** — `epistemic / INVESTIGATE-FRONTIER`
- Move: a pre-public legal/ToS review of the incentivized-engagement model (IG/TikTok ToS) + the review-disclosure posture.
- Lands: an informed founder risk posture before any *public* launch (the copy maximizes defensibility but can't confer immunity).
- WHY: the critique headline — **the words are done; the legal posture is the real public-launch gate.** The goal's "defensible" caps at copy-defensible; true defensibility is a business/legal call the founder owns.
- Priority HIGH · Confidence MED · Essentiality **core · @public-launch** (genuinely core, phase-deferred to public launch; the pilot is low-exposure)

**8 · The value-bold / violation-silent rule** — `epistemic / CONSOLIDATE`
- Move: adopt the standing copy rule across the website + F4–F6 + all marketing — **bold on value, silent on rule-evasion** (never "evade detection / undetectable / against the rules").
- Lands: a reusable guideline that keeps all future copy bold without documenting ToS-violating intent.
- WHY: the F2 copy threads this; making it a rule protects every later surface → the goal's defensibility generalizes beyond F2.
- Priority MED · Confidence HIGH · Essentiality **supporting · @all-copy**

**9 · Consolidate the finding** — `epistemic / CONSOLIDATE`
- Move: write `finding.md` — the ship-ready copy + the positioning (deliverable↔outcome + legitimacy reframe + "organic"-dropped) + the **copy-vs-legal-posture headline** + the build pieces + the future-copy rule.
- Lands: the inquiry's single durable deliverable.
- WHY: the deep-dive's value is realized only when compiled into one actionable finding → the goal (a positioning-grounded, compliance-passed explainer) lands here.
- Priority HIGH · Confidence HIGH · Essentiality **core**

---

## Excluded (candidate-concepts considered, rejected — with reasons)

- **Re-debating whether to be bold** — settled (founder steer); not a route.
- **A Jumper-facing explainer** — different audience (the worker, "earn money"); a separate future inquiry, not F2.
- **Watering down / re-adding "trick"** — excluded by the founder + the reframe.
- **Mentioning pay/mechanics in depth in F2** — F2 is the value pitch; the *how* is F3 + the launch flow (only the optional bridge line, route 5, touches it).

## Telemetry

- Mode: root/project-space · entry: fresh
- Identities: 9 · teleological: 4 (DEVELOP 3, INVESTIGATE-FRONTIER 1) · epistemic: 5 (CONSOLIDATE 4 + the frontier's epistemic half) · high-priority: 5 · essential: 6 core (2 phase-gated) / 2 supporting / 1 peripheral
- Individuations: the variant-choice (1) kept distinct from the keys (2) and the screen (3) — each a separate move; the legal posture (7) kept distinct from the review-disclosure (6) — one is the public gate, the other an operational @review-tasks item; lean-to-split honored. Uncertain individuations: none. Stale: none (fresh).
- Convergence: territory swept at identity resolution; no new identities on re-sweep. Frontier: route 7 carries the @public-launch legal gate as a route.
- Failure modes checked: not Manifestation-dump (distinct identities, not artifact-listing); not Selection-creep (Priority/Essentiality attributive — no winner picked; the variant-choice is a route, not a chosen disposition); not Process-coupling (no control-flow moves; CONSOLIDATE-the-finding is a concept-route).
- **Self-assessment: PROCEED** — 9 typed onward routes; the two HIGH/core gates that actually block shipping = route 1 (pick the variant) + route 3 (the screen+gate); the legal posture (7) is the named public-launch gate; the copy itself is done.
