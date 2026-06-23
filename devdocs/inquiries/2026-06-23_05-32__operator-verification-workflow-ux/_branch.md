# Branch: operator verification workflow + UX

## Source Input

```text
]Data minimization. An operator browsing users to do their job needs to know "is this person age-verified, what country" — they almost
  never need to look at someone's actual passport scan

hmm, but at current stage we admins and operators to this extraction, so we need to see all these.. it is part of the workflow which AI will take over but for starters we will be doing it . so in dashboard , users, we should be able to see all verikficaiton proof they uploaded.

and lets discuss how this verification can be done by operators, i think the list should be like cards, Verification for (like "age"or "is_married" or "has university diplome" etc, ), verificaion task bond (shows this verfication is niche one for example one task requires "has driver licence" and it shows that task id, which should be clickable by the way ),  there shold be mini thumbnail of uploaded proofs each in new line (still inside the card view) , each of them when clicked shows a page where operator can watch the uploaded video/ photo and on the right side there is editor view, it shows the key "is_married": and value part is empty. Operator can fill that and click save. or it can click flag. it can click reject.

refining this operation view and UX is important because we will have similar view/UX  in task verification as well
```

(Full context — the correction to the just-built metadata-only stance, the verification schema + extraction worklist + fetch-to-blob player, the task-verification generalization, the negative spec — is in `articulate_simple.md`'s User Input.)

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-23_05-32__operator-verification-workflow-ux/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** `I1` (the operator verification workflow + UX)
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none — load-bearing openness preserved: the *deliverable-center* (access-correction / UX / workflow / reusable-template), the *save/flag/reject semantics + editor write-target*, and the *task-verification generalization scope*.

## Question

**Literal statement (I1):** "At the current stage operators do the extraction by hand, so the dashboard Users view should show all verification proofs they uploaded; and let's discuss how operators do this verification — a card list (Verification for X; a clickable task-bond showing the task id when the verification is task-specific; mini thumbnails of the uploaded proofs each on a new line), where clicking a thumbnail opens a watch-left / edit-right page (fill the attribute value, then save / flag / reject); refining this matters because task-verification will reuse the same view."

**What KIND of ask this carries (MQ1, preserved as ambiguities):**
- `the-deliverable-blend` — a CORRECTION (operators see the raw proofs, overriding metadata-only) + a UX DESIGN (the card list + the 2-pane detail) + a WORKFLOW (watch → fill value → save/flag/reject) + the BACKEND surface (serve proof bytes to operators; the verification↔task bond; the write-actions). Which is the center is open.
- `design-vs-discuss` — produce the design vs discuss+decide the open calls in it (the user says "lets discuss").
- `grain` — a buildable design vs a design-sketch (shape + decisions, enough to build later).

**What action-endpoint is sought (MQ3, WHAT-axis, preserved as ambiguities):**
- `enable-human-extraction-now` vs `design-the-reusable-operation-UX` vs `correct-the-access-model` — all three carried; the primary endpoint is open.
- `the-save/flag/reject-semantics` — what each button DOES to the proof / verification / attribute (save = write value + grant? reject = mark proof invalid? flag = escalate/hold?).
- `the-editor-write-target` — what saving `is_married: yes` writes (a `VerificationData` row? a granted `UserVerification`? both? does it consume the `UserProof`?).

## Goal

**Deliverable shape (Deconstruct):** a DESIGN of the operator verification (extraction) workflow + UX — the card-list screen + the watch-left/act-right detail screen + the operator's step-workflow + the backend surface it needs + the data-minimization refinement + the task-verification generalization. **Kinds:** the UX layout (card list + 2-pane detail) · the workflow (operator steps + save/flag/reject semantics + write-target) · the backend surface (serve proof bytes to operators; the verification↔task bond; the write-actions over `verify_user`) · the access-model refinement (data-minimization scoped by reader + phase) · the generalization (the shared template with task-verification). **Bounds:** the operator verification operation's design + the access correction; excludes building now, re-opening at-rest encryption, abandoning data-minimization, UI-skin-only.

**Motivations a good answer might serve (WHY-axis, preserved as ambiguities):**
- `unblock-launch-now` — humans must do extraction to operate before the AI extractor exists; the metadata-only block is a launch blocker.
- `build-the-reusable-operation-primitive` — the watch-left/act-right "operator rules on evidence" view is reused across attribute-extraction AND task-verification; invest once.
- `correct-a-design-mistake` — the metadata-only stance mis-modeled the operator (the operator IS the extractor, not a casual browser); fix the access model.

**Context the answer needs (MQ2, preserved as ambiguities):**
- **verdict (priors/system):** the verification schema (`UserProof` / `UserVerification` / `VerificationData` / `ProofType` / `VerificationProofRequirement` AND/OR proof logic); the extraction worklist (`extraction_worklist` / `extraction_proofs` / `verify_user`); the data-minimization stance being corrected (the user-detail "metadata only" note + the KYC-PII-tier roles finding); the fetch-to-blob player pattern; the task-verification verdict flow (`rule_jump`).
- **kinds:** the UX layout · the workflow + action-semantics · the backend surface · the access-model refinement · the generalization.
- **stance:** design-not-build; CORRECT the metadata-only stance (operators-as-extractors get byte access) but PRESERVE data-minimization as a scoped principle; the watch-left/act-right view is a reusable template; honest about NEW vs reuse.

**Negative spec — what would FAIL the ask (MQ4 exclusions):**
- Re-opening the KYC at-rest encryption (bytes stay Fernet-encrypted at rest; this is operator ACCESS during extraction, not storage).
- Building it now (this is design + discuss).
- Abandoning data-minimization as a principle (refine WHEN/where it applies — operators-as-extractors get access; it still governs non-extraction browsing, the AI takeover, exposure beyond operators).
- Treating it as ONLY a UI skin (it carries a workflow + a backend access change + a two-flow template).

## Considered Articulations

**Item I1 — the operator verification workflow + UX:**
1. **The superset:** the full design — the access correction (operators see raw proofs) + the card-list surface (Verification-for-X, the clickable task-bond, the proof thumbnails) + the watch-left/act-right detail (fill value → save/flag/reject) + the backend surface (serve bytes; the bond; the write-actions) + the data-minimization refinement + the task-verification generalization.
2. **Center the UX layout:** the two screens (card list + 2-pane detail), their components + states (loading proof, empty value, saved, flagged, rejected), as the primary deliverable; workflow + backend supporting.
3. **Center the workflow + action-semantics:** the operator's step sequence + what SAVE / FLAG / REJECT each do (to the proof, the attribute row, the granted verification) + the editor write-target, as the heart; the UX renders it.
4. **Center the access-model correction:** refine WHEN data-minimization applies (operators-as-extractors get bytes now; the principle still governs other readers + the AI phase + exposure beyond operators), as the load-bearing decision; the UX follows.
5. **Center the reusable template:** extract the watch-left/act-right "operator rules on evidence" pattern as a shared primitive used by BOTH attribute-extraction and task-verification, designed once with the two instantiations (extract-an-attribute vs rule-a-jump) as parameters.

## Scope Check

**Question covers goal.** The Question (the operator verification workflow + UX, with the access correction) maps onto the Goal's deliverable (a design of the operation: surface + workflow + backend + access-refinement + generalization) within the bounds. MQ4 exclusions honored (no building, no at-rest re-open, no data-minimization-abandon, no UI-skin-only).

**Specific-vs-pattern check:** the ask names a specific UX (the card list + the 2-pane detail) for a specific operation (attribute extraction) BUT explicitly flags the broader pattern ("similar view/UX in task verification as well"). Default applied: address the SPECIFIC operator-verification design AS the primary deliverable, AND surface the reusable-template generalization (the user named it) as a load-bearing facet — not a full generalization to all operator operations, but the two named instantiations (extract-attribute + rule-jump).

## Synthesis Trigger

This inquiry CORRECTS and consolidates prior commitments — it rests on (and re-tests against):
- `devdocs/inquiries/2026-06-22_20-41__dashboard-pending-backends-shape/finding.md` (Build-Card 2 — user-detail) — commits to "verifications/attributes are metadata only; the encrypted KYC proof bytes are never served." **This inquiry CORRECTS that commitment** for the operator-as-extractor phase: the re-test must establish where the metadata-only rule still holds vs where operators get byte access.
- The verification schema design (`src/db/models/verification.py` + `devdocs/verification_table_clarification.md`) — commits to the `UserProof` (encrypted bytes) / `UserVerification` / `VerificationData` (queryable attributes) / `VerificationProofRequirement` (AND/OR proof logic) structure. The workflow's write-target + the card's verification↔proof mapping consolidate this; re-test that the save/flag/reject actions land correctly on this schema.
- The extraction worklist + `verify_user` action (`src/services/admin.py` `extraction_worklist`/`extraction_proofs` + `src/services/verification.py` `verify_user`) — commits to the per-user grouped extraction queue + the attribute-writing action. The card-list + the save action consolidate this; re-test what the design reuses vs adds (byte-serving; the per-verification card grain vs the per-user grain).
- The KYC data-minimization / PII-tier decision (the proof-uploading + roles findings) — commits to encrypted-at-rest + restricted access. Re-test that operator byte-access during extraction is consistent with at-rest encryption + the scoped principle (it refines WHEN, not the storage).

CONCLUDE will require an `## Inherited Commitments Re-test` section: the metadata-only stance re-tested (corrected → scoped), the schema re-tested (the write-target lands correctly), the extraction-worklist reuse re-tested (card-grain vs user-grain), and the data-minimization principle re-tested (operator-access-during-extraction vs at-rest-encryption are distinct layers). Sensemaking + Critique must do the re-testing against the real code + the prior findings.
