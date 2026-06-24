# State: F1 — language-selection / i18n deep-dive

## Flow-type
articulated-surfacing-routed

## Pipeline
A → Su → S → D → I → C → R (always)

## Progress
- [x] Articulate-Simple
- [x] Surfacing
- [x] Sensemaking
- [x] Decomposition
- [x] Innovation
- [x] Critique
- [x] Routelister

## Iteration
1

## Status
COMPLETE

## Next Discipline
—

## Relationships
- CONTINUES FROM: devdocs/scoped/1/refine1/initial.md (the refine-1 pilot findings; this dives F1)

## History
- 2026-06-24_10-58: Created. Question: deep-dive F1 (language selection / i18n) — implications + what-should-change + the backend-vs-bot-side storage decision. Articulation: HIGH-PROCEED (Itemize count = 1; flagged: none).
- 2026-06-24_11-03: Surfacing complete. 14 facets (A–N; 7 core/5 sub/1 side) grounded in live code. Key: NO language field on User (precedent=notifications_muted); language_code UNUSED; 98 server-side HTTPException strings + server-rendered Notification.text; copy is NOT all in texts.py (inline tail C/D); no i18n dep. 9 frontier flags. Structural: 6/6 manual PASS (no checker). Self-assessment PROCEED. Next: Sensemaking.
- 2026-06-24_11-08: Sensemaking complete. SV1→SV6. Spine M1: code FORCES User.language storage (C1 FSM-wipe-on-/start + C2 server-rendered notifications/errors); localize via t(key,lang) accessor + LanguageMiddleware over a swappable keyed catalog; refactor surface ~75 bot strings (texts.py + inline tail + keyboards); F1 = language_code-seeded confirm/override; build-before-F2–F6; fe-admin OUT. 9 frontier flags resolved (7 HIGH/MED-HIGH; scope + stance = bounded founder dials). 2 founder premises corrected. Structural: manual PASS. PROCEED. Next: Decomposition.
- 2026-06-24_11-11: Decomposition complete. 10 pieces (P1 storage → P2 catalog → P3 accessor → P4 middleware → P5 call-site rework + P6 picker → T1 ship; P7/P8 server tier stance-gated; P9 translations parallel; P10 deferred). 2 HIDDEN COUPLINGS caught: (HC#1) i18n core must live in a NEUTRAL shared module both bot+FastAPI import; (HC#2) bot is a pure API client → middleware reads language via API+cache, NOT a DB query. Coupling map + question tree + interface map + dependency order + self-eval (6/6 PASS, determination-mechanism owned by P4). Structural: manual PASS. Next: Innovation.
- 2026-06-24_11-15: Innovation complete (Framer-weighted; spine stress-tested NOT reopened). 6 candidates: I1 RU/TR plural-grammar trap (ACTIONABLE — dict stays viable BECAUSE copy is label-style; dodge number-prefixed inflected nouns); I2 zero-friction inversion (DEFERRED-to-founder — explicit picker has trust merit for TR/RU-on-English-phones); I3 missing change-path + completeness guard (ACTIONABLE → +P11 change-language affordance, +P12 catalog-completeness test); I4 unified render (REFINED → core t(key,lang) + thin server render(key,user) wrapper); I5 N-lang extensibility (CONFIRMS spine); I6 copy-rot (reinforces P12). Emergent: P11 de-risks the I2 inversion. 4G+3F coverage. Structural: manual PASS. PROCEED. Next: Critique.
- 2026-06-24_11-25: CONCLUDE. finding.md compiled; 6 upstream outputs archived to docarchive/ (routelister.md + _route.md kept in root). ANSWER: the i18n design is sound — store language on User.account (cheapest home + required once server-rendered text is translated); localize via a t(key,lang) accessor over a keyed catalog injected by middleware; picker stays but is language_code-seeded; refactor surface ~75 strings incl. the inline tail. The HEADLINE is timing: park the build — run the money-loop dogfood in English first, gate tier-1 bot-copy i18n to the first non-English invited pilot, defer server tier + web. Status COMPLETE.
- 2026-06-24_11-22: Routelister (exhaust) complete. 14 typed onward routes written to routelister.md + _route.md (both stay in inquiry root, NOT archived). 8 high-priority, 9 core (2 phase-gated @invited-pilot/@post-dogfood). The two HIGH/core gates = R1 timing-reorder + R2 pilot-user-language-profile (TEST, founder-held). Build pieces R4–R9 sequenced-but-attributive; R13 deferred graduations parked with revival triggers. Excluded: fe-admin l10n, full-98-error l10n, gettext-now, F2–F6 copy, per-message-adaptive. Structural: manual PASS. PROCEED. ALL 7 DISCIPLINES COMPLETE → CONCLUDE.
- 2026-06-24_11-19: Critique complete. HEADLINE: spine SURVIVES (storage/mechanism/picker), but TIMING = REFINE (high-severity reorder) — "right design, wrong slot": run money-loop dogfood in English FIRST, gate T1 bot-copy i18n to the first NON-ENGLISH invited pilot, defer server tiers+web post-pilot. Sharpenings: claim-1 "forced"→conditional (User.language = cheapest home + forced at T2); HC#2 = piggyback language on existing me/bridge call, NOT a cache layer; FLAG the ~10-20 user-reachable-error count (unverified — enumerate before T2); P12 defer (earns keep as copy grows); P11 merge into picker; lean explicit-picker for the audience. RU-plural SURVIVE (scoped+defused, copy guideline not architecture). No KILLs. Fitness landscape + 7 verdicts + coverage (1 UNEXPLORED: pilot-user language profile) + telemetry STRONG/CHANGED. Structural: manual PASS. Signal PROCEED. Next: Routelister (exhaust).
