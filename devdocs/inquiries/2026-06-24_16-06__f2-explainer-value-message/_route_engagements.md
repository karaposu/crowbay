# Route Engagements — F2 explainer / value message

> Run-log for this inquiry's routes. Append-only; routelog-owned. The source of truth for
> WHAT was engaged and what came of it. Current state of a route = the last row that mentions it.

| timestamp (UTC) | route | event | status | reason | artifacts | outcome | source |
|---|---|---|---|---|---|---|---|
| 2026-06-24T13:46Z | 1 · choose the copy variant | done | closed | done | finding.md / innovation.md | founder chose **Variant A (full)** as the shipping explainer | — |
| 2026-06-24T13:46Z | 2 · add the EXPLAINER catalog keys | done | closed | done | src/i18n/en.py · tr.py · ru.py | EXPLAINER_INTRO + EXPLAINER_USES + BTN_GOT_IT added in all 3 langs; 105 keys, completeness guard green | — |
| 2026-06-24T13:46Z | 3 · build the F2 screen + onboarding-vs-change gate | done | closed | done | src/bot/flows/start.py · keyboards.py | F2 explainer shows once after the first language pick (had-prior-language gate, no schema); "Got it 🚀" → welcome; 350 tests pass; bot restarted live | — |
| 2026-06-24T13:55Z | 4 · founder TR review + RU check | done | closed | done | src/i18n/tr.py · ru.py | founder (TR-native) reviewed: **good as-is** — TR + RU approved (closes the broader translation-review caveat too) | — |
| 2026-06-24T14:01Z | 6 · review-disclosure operational item | done | closed · phase-gated `@review-tasks` | review tasks don't exist yet (F4–F6 unbuilt) → no live surface to wire; AND disclosure ≠ platform-compliance (Google/Yelp/Trustpilot ban incentivized reviews disclosed-or-not) → "doing this" = prepare the requirement + flag the real risk where F4–F6 will read it | devdocs/scoped/1/refine1/initial.md §8 | wrote "Review-task compliance — PREPARED": the FTC-disclosure copy (EN + TR/RU drafts) + the honest caveat (disclosure necessary-not-sufficient) + recommendation to gate review tasks on the legal review (route 7) & consider deferring them from the first template set | — |
