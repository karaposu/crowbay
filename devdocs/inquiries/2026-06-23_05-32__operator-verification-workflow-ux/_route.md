# _route.md — concept-map index (operator verification workflow + UX)

> Persistent identity-set for this inquiry's onward route-field. Within-concept only:
> identities + their own depth-signal / individuation history / timestamps. No process or
> control-flow state. Routelisting loads → integrates → persists this on each run.

## Territory + Goal
- **Territory:** `devdocs/inquiries/2026-06-23_05-32__operator-verification-workflow-ux/` (the inquiry's artifacts).
- **Goal:** turn the settled operator-verification DESIGN into onward directions (build pieces · access policy · consolidation · the activation gate).

## Identity Set

| id | Identity | engagement-type | Priority · Essentiality | depth-signal | first-seen / last-touched |
|---|---|---|---|---|---|
| R1 | land the upload path (the activation gate) | DEVELOP | HIGH · core | PROOF_UPLOAD_ENABLED=False + stubbed upload component; gates the operation's usefulness; user-mental-model/code mismatch | 2026-06-23 / 2026-06-23 |
| R2 | the evidence-ruling primitive | DEVELOP | HIGH · core | reusable component; config A (extract) now, config B (verdict, R9) later; reuses fetch-to-blob player | 2026-06-23 / 2026-06-23 |
| R3 | byte-serving endpoint + proof-view audit | DEVELOP | HIGH · core | recording_for pattern + ADDED crypto.decrypt; extract_attribute-gated; AUDIT now-essential | 2026-06-23 / 2026-06-23 |
| R4 | the per-verification projection | DEVELOP | MED · core · @uploads | the proof↔verification↔attribute fold (VerificationProofRequirement AND/OR + services.attributes) | 2026-06-23 / 2026-06-23 |
| R5 | the actions (wire save/reject + add flag) | DEVELOP | MED · supporting | save/reject built (wiring); flag NEW (flagged status+queue+reason); editor batches per-proof key(s) | 2026-06-23 / 2026-06-23 |
| R6 | the derived task-bond | DEVELOP | LOW · supporting | inverted matching over Task.filters; basic-filter cases only, omit-where-unmappable; link reuses /admin/tasks/{id} | 2026-06-23 / 2026-06-23 |
| R7 | the extraction screens (card-list + 2-pane detail) | DEVELOP | HIGH · core · @uploads | headline UX; detail = R2 config A; in the user-detail gated extraction section | 2026-06-23 / 2026-06-23 |
| R8 | consolidate the finding | CONSOLIDATE | HIGH · core | the CONCLUDE deliverable; component-spec + access-policy + build-sequence + ASCII; fold 5 critique corrections; lead with the activation gate | 2026-06-23 / 2026-06-23 |
| R9 | the verdict-UI retrofit (primitive config B) | DEVELOP | LOW · core · @task-verdict | rule_jump over R2; retrofits the existing verdict preview; the reuse payoff, deferred | 2026-06-23 / 2026-06-23 |
| R10 | the niche verification-type definition path | INVESTIGATE-FRONTIER | LOW · peripheral | who defines new VerificationType/ProofType/attribute (driver-licence); O-2, outside core | 2026-06-23 / 2026-06-23 |
| R11 | AI-flagging (flag's other direction) | INVESTIGATE-FRONTIER | LOW · peripheral | the AI extractor flags low-confidence cases to a human (AI→human); reuses R5's flag primitive; AI-takeover phase | 2026-06-23 / 2026-06-23 |
| R12 | the view_kyc_proof capability refinement | REFINE | LOW · peripheral | finer KYC-byte access grain split from extract_attribute; O-4, graduation when staff differentiate | 2026-06-23 / 2026-06-23 |

## Individuation History
- **R1 the activation gate kept as its own identity:** the upload path (PROOF_UPLOAD_ENABLED + the upload component) is a distinct concept (upstream of the extraction operation), surfaced by critique C4 as the gating precondition. Not merged into the build routes — it's the trigger the others wait on (carried as @uploads on R4/R7, not an edge).
- **R7 card-UI + detail-UI kept TOGETHER** as "the extraction screens" (uncertain individuation, flagged): the detail-UI IS R2's config-A instantiation, so splitting it from the card-list would over-split (the detail is covered by R2's depth-link). The card-list (the new screen) + the detail (the primitive instance) form one coherent UX build.
- **R11 AI-flagging vs R5 flag:** kept SEPARATE — R5 is the now-build (human→senior); R11 is the deferred AI-phase direction (AI→human) of the same flag primitive. Goal-relative split (different phase, different agent); R11's depth-link points back to R5 (same concept, later manifestation).
- No merges. No stale entries (fresh index).

## Invocation Log
- 2026-06-23_05-5x — root/project-space breadth run, fresh entry. Swept the concluded inquiry's artifacts; individuated 12 onward identities; framed each as a typed route. Convergence reached; PROCEED. (Routelister exhaust step of the /traverse loop; CONCLUDE next.)
