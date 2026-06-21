# State: The Proof Verdict — design deep-dive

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
- RELATED: devdocs/inquiries/2026-06-20_01-32__project-progress-gaps-priorities/ (dives into gap #2 — the proof verdict)
- RELATED: devdocs/inquiries/2026-06-12_11-59__task-consumer-llm-detections/ + 2026-06-12_10-43__crowdjump-task-meta-definition/ (the clarifier / task-structure work)

## History
- 2026-06-20_02-23: CONCLUDE. finding.md compiled; 6 upstream outputs archived to docarchive/; routelister.md + _route.md kept in root. Status COMPLETE. One-sentence answer: the proof verdict should NOT judge an arbitrary task at verdict-time — it should check the recording against an observable "definition of done" the clarifier captured + FROZE at post-time (relocating the hard problem to post-time, where failure is cheap), keeping the BASIS (frozen criterion — settled) orthogonal to the AUTHORITY (who judges — operator at launch, swappable to AI), with flexibility from criterion-as-data + a general judge + a capability envelope (never per-task code); the criterion form ladders observable-statement→checklist; the load-bearing dependency is the clarifier's criterion-quality.
- 2026-06-20_02-19: Critique complete. Verdict PROCEED. Clean SURVIVE: the design RELOCATES arbitrary-work judgment from verdict-time to POST-time (gate/clarify-or-reject before work) — the correct architecture (cheap before-the-fact clarify vs expensive after-the-fact dispute). Load-bearing dependency NAMED: verdict quality is capped by the clarifier's criterion-generation quality (relocate ≠ solve → strengthens "build the clarifier well"). Corrections: C2 checklist REFINE (it's the clarifier's NEW load-bearing work, not free; right-size — launch=explicit-observable-frozen criterion, full multi-item checklist=graduation; criterion-as-prose is itself an anti-pattern). C4 AI-drafts SURVIVE-caveat (automation-bias → flag-low-confidence + spot-audit; full-auto=measured-threshold graduation). C5 proof-modality SURVIVE-caveat (per-modality failure modes: deletion/faking/ToS). C8 dispute SURVIVE-REFINE (no independent neutral at launch — one operator; re-check vs the same frozen bar). Frozen-criterion rigidity cost named. 6 dims STRONG, external-anchored. Next: Routelister.
- 2026-06-20_02-17: Innovation complete. 7 mechanisms, 8 ACTIONABLE survivors converging on the ACCEPTANCE CHECKLIST spine: the clarifier captures the per-task criterion (frozen, at post-time) as a structured checklist of observable items + the required proof modality, in a first-class `acceptance_spec` field. One artifact delivers fairness (Jumper sees each item) + consistency (judges check the same boxes — citeability risk dissolves) + flexibility (per-task data, general judge, scales to multi-step as more boxes) + swappable authority (operator → AI-DRAFTS-checks/human-confirms → auto-above-threshold; dispute=appeal tier). Per-item proof modality (recording/URL/API) → some items machine-checkable with no human. Reuse story: verdict = clarifier's mirror (C1); checklist = extraction_capabilities pattern (C6c). NEW anti-pattern: criterion-as-prose. DEFERRED: C3 Jumper-asserts. Next: Critique.
- 2026-06-20_02-15: Decomposition complete. 5 clusters (A basis / B verdict-function / C authority / D consequences / E envelope), pieces P1–P5. The B│C judge-role seam = the basis⟂authority orthogonality (clean cut). Settled-vs-open order: P1 basis (settled, rides clarifier) → P2 verdict-function (the core, authority-AGNOSTIC) → P3 authority (the OPEN knob; launch=operator) + P4 (P4a settlement=prior engine, P4b dispute=NEW); P5 envelope cross-cuts. Hidden-coupling flagged: P1b→P2 must freeze a CITEABLE (observable/specific) criterion or P2 can't produce a defensible reason. Self-eval 7/7 PASS, confidence HIGH. Next: Innovation.
- 2026-06-20_02-13: Sensemaking complete. SV1→SV6 large delta (hard-judgment-problem → check-against-a-frozen-criterion-via-a-chain). SV6 model: the verdict = a general judge checking a recording against the clarifier's FROZEN per-task observable criterion (NOT verdict-time judgment). Spine = 4-link chain post→jump→proof→verdict→settle. TWO ORTHOGONAL AXES: basis (frozen criterion — SETTLED) vs authority (who judges — OPEN fork; launch=operator-neutral + Launcher-input + dispute-backstop; never a sole self-interested judge; swappable to AI because basis fixed). Flexibility = criterion-as-data + general-judge + verification-capability-envelope bound (no per-task code). Anti-patterns = structured negations of the should-be principles. A2 carries OPEN: the authority progression over time. Structural 7/7. Next: Decomposition.
- 2026-06-20_02-10: Surfacing complete (dual mode). ~15 items (11 core). KEY DISCOVERY: the per-task "definition of done" is NOT greenfield — it's the task-meta-definition's `[observable end-state]` / completion-criterion slot (CJ-I4) + the verifiable-in-principle GATE (CJ-K4), captured + FROZEN by the clarifier at post-time in `normalized_slots`. 4 frontier flags: F1 (verdict consumes a frozen criterion, doesn't invent one), F2 (the spine = post→jump→proof→verdict against the frozen criterion), F3 (authority vs basis are orthogonal — basis settled, authority is the open fork), F4 (verification-capability-envelope bounds flexibility + couples to the post-gate). Schema already anticipates `launcher_review`; R3 operator pattern reusable. PROCEED. Next: Sensemaking.
- 2026-06-20_02-07: Created. Question: deep-dive the proof-verdict design (how it should/shouldn't be + flexibility for dynamic tasks). Articulation: HIGH-PROCEED (Itemize count = 1; flagged: none; carried note = the load-bearing axis is "where the per-task definition-of-done comes from"; anti-patterns are a first-class deliverable).
