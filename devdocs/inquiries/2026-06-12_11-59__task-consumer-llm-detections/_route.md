# _route.md — Persistent Concept-Map Index (routelister)

Within-concept registry only; no process/control-flow state. Loaded and extended by future routelister runs on this territory.

## Identity Registry

| Identity | Depth pointer | Depth-signal | Individuation history | First-seen | Last-touched |
|---|---|---|---|---|---|
| detection-inventory | `devdocs/task_consumer_catalog.md` §4 | DEVELOPED — 19 full schema records (catalog v1.1); case files remain seed-level (see per-detection-case-files) | individuated from sensemaking SV6 classes + innovation T4/T11/T15 content; developed to full schema 2026-06-12 | 2026-06-12 | 2026-06-12 |
| detection-framework-schema | `devdocs/task_consumer_catalog.md` §2 | DEVELOPED — normative contract (catalog v1.2): field table, severity×result routing matrix, executor semantics, short-circuits/suppression, log row | split from inventory (form vs content); developed 2026-06-12 | 2026-06-12 | 2026-06-12 |
| marked-up-draft-card | catalog §5.2–5.4 (spec) + `src/services/clarifier_card.py` (server payload) + `src/routers/clarifier.py` §6 + `src/bot/flows/card.py`+`launch.py` & `fe/app.js` §7 (client rendering) | IMPLEMENTED END-TO-END — server composes the card; bot + web render it with chip/approve/answer/edit/cancel; draft endpoints expose it; capability flag keeps the direct path when off. 78 clarifier tests. Live LLM smoke (§8) + prompt few-shot calibration still pending | consolidation of innovation T2/T3/T5/T6/T9/T16 convergence; developed 2026-06-12 | 2026-06-12 | 2026-06-12 |
| clarifier-component-bom | `devdocs/scoped/be/clarifier/bom.md` | DEVELOPED via full /aMVLwr inquiry (devdocs/inquiries/2026-06-12_13-16__clarifier-component-bom/finding.md); BOM canonical, status NOT STARTED; own route-map: 16 onward identities | from branch Layer Commitment (structural layer); taken up 2026-06-12 | 2026-06-12 | 2026-06-12 |
| tos-posture-decision | `devdocs/inquiries/2026-06-12_14-37__tos-posture-decision/finding.md` | DEVELOPED via full /aMVLwr inquiry — 7-row matrix recommended; RATIFICATION PENDING with user; consumer propagation staged behind it | inherited open parameter (PROJECT.md; both inquiries); taken up 2026-06-12 | 2026-06-12 | 2026-06-12 |
| severity-routed-rendering | `devdocs/task_consumer_catalog.md` §5.1 + §2.3 | largely absorbed: routing tree specified alongside framework matrix and card spec (incl. hold path); residual: wording polish post-prototype | split from card (routing vs content); 4a/4b from critique REFINE | 2026-06-12 | 2026-06-12 |
| output-contract-normalizer | none | — | from sensemaking frame-exit (normalizer role) | 2026-06-12 | 2026-06-12 |
| hybrid-executor-boundary | none | — | from innovation Inherited Frame Audit | 2026-06-12 | 2026-06-12 |
| per-detection-case-files | `src/services/prompts/case_files.py` + `src/tests/test_clarifier_eval.py` | DONE — §4 seeds lifted to a loadable corpus (63 cases / 20 detections, fire/clear/uncertain); wired into the consumer prompt as few-shots; eval harness runs the corpus (mock baseline 39/39, 23 cases flagged needs_llm — the real LLM's job); grows from real misses | innovation T7 | 2026-06-12 | 2026-06-12 |
| prompt-seed-rendering | `src/services/prompts/` (clarification_prompts.py + consumer_prompts.py) | PARTIAL — explicit production prompts (the 11 + channel/composition + PROPOSALS_SECTION for rewrite-and-approve); ConsumerReport now carries proposals/transforms (TaskProposals) at parity with the mock; real backend wired via LangChain with_structured_output; case-file few-shots still pending | UNCERTAIN split from clarifier-bom (kept separate per lean-to-split) | 2026-06-12 | 2026-06-12 |
| thin-submission-scenario | none | — | sensemaking one-card escape hatch | 2026-06-12 | 2026-06-12 |
| policy-floor-entries | none | — | innovation T11 + hold path | 2026-06-12 | 2026-06-12 |
| consumer-red-team | none | — | split from channel entries (validation vs content) | 2026-06-12 | 2026-06-12 |
| approval-semantics | none | — | innovation T9 + binding-pair freeze | 2026-06-12 | 2026-06-12 |
| canon-coupling | none | — | new: two living canons (meta-definition + catalog) need one version rule | 2026-06-12 | 2026-06-12 |
| eval-matrix | none | — | decomposition P7 + acid set | 2026-06-12 | 2026-06-12 |
| threshold-calibration | none | — | split from eval-matrix (numbers vs cases) | 2026-06-12 | 2026-06-12 |
| deferred-ecosystem-hooks | none | — | innovation T12/T13/T14 (gated trio held as one identity by shared deferred status; re-split at revival) | 2026-06-12 | 2026-06-12 |

## Invocation Log

- 2026-06-12_12-35 · root/project-space · fresh · goal: "detections+scenarios catalog for the task-consumer LLM" · 18 identities enumerated (12 teleological / 6 epistemic; 5 HIGH) · verdict PROCEED · route-map: routelister.md (this run; archived to docarchive/ by the runner at CONCLUDE)
