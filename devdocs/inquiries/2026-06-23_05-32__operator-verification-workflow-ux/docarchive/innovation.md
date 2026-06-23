# Innovation — operator verification workflow + UX

## User Input

```text
devdocs/inquiries/2026-06-23_05-32__operator-verification-workflow-ux/_branch.md
CONSUME: sensemaking.md (SV6) + decomposition.md (9 pieces) + surfacing.md. Generate non-obvious
MOVES/REFRAMES on the operator-verification design. Sharpen/harden/right-size, grounded in the
confirmed code (verify_user/reject/player/extraction_worklist/matching/crypto exist; byte-serving/
projection/flag/derived-bond/audit are new). NOT re-opening the schema / at-rest encryption / the
SV6 resolutions. 7 pre-seeded mechanisms M1-M7 (primitive-first / backend-mostly-built / proof-
centric-work / inverted-matching-bond / flag-as-escalation / contrarian-reject / component-spec).
Assembly target: do M1+M2+M3+M7 compose into "the deliverable is a reusable operator-ruling
COMPONENT + a gated byte-access POLICY, wired to mostly-built actions, working per-proof /
navigating per-verification — powering BOTH extraction and task-verdict"?
(Full mechanism briefs + prior-art in the skill invocation.)
```

---

## Seed + Methodology-Mode Consideration

**Seed (type: dissatisfaction + gap):** the design reads as "an extraction screen," which under-states that it's a *reusable operator-ruling component + an access policy* serving two flows, built mostly on existing actions. The gap: the deliverable's real shape (a component-spec + a policy, not a mockup) isn't yet named; and the operator's true work-unit (the proof, not the verification) isn't yet the design's organizing efficiency.

**Methodology-mode consideration (Phase-1 requirement):**
- **Inherited mode:** Standard default (balanced 4G+3F; the seed asks for generic/focused/contrarian across all 7 — elaborate the committed direction).
- **Alternative named:** Contrarian-rethink (Framer-weighted) — challenge the SV6 spine.
- **What follows under the alternative:** a Framer-heavy run would foreground the inversions (store-the-bond, flip-the-browse, two-screens, attributes-vs-verifications) as the main event rather than as one tested-and-rejected mechanism.
- **Decision:** **default (Standard).** `Methodology-mode-alternative-marked-inapplicable: the contrarian-rethink stance is captured as M6 inside the balanced run; the seed's explicit per-mechanism generic/focused/contrarian structure is the Standard-default shape.`

---

## Generate (7 mechanisms × generic / focused / contrarian)

### M1 — Primitive-first (Combination / Lens-shift)
- **Generic:** When two flows share a screen shape, build the shape once as a parameterized component; the second flow becomes a config, not a rebuild.
- **Focused:** The deliverable isn't the extraction screen — it's the **evidence-ruling component** {evidence-pane (byte-source param) + action-pane (fields + submit-fn params) + next-advance}. Extraction is config A (proof → key/value form → `verify_user`); task-verdict is config B (recording → verdict → `rule_jump`). The existing fe-admin verdict preview *retrofits* into config B for ~free.
- **Contrarian:** Isn't "build the abstraction first" premature (YAGNI)? Test → **no**: the user *explicitly* named the second instantiation ("similar view/UX in task verification"), so the second consumer is known, not speculative — the precondition that makes the abstraction earned. Build it.
- **5-test:** Novelty MED; Scrutiny SURVIVES (the second consumer is named, not guessed); Fertility HIGH (sets the assembly); Actionability HIGH (a component contract); Mechanism-independence YES (M7 reaches the same component-as-deliverable). → **ACTIONABLE.**

### M2 — The backend is mostly already built (Absence-recognition / Lens-shift)
- **Generic:** Before estimating a feature's cost, inventory what already exists; "let users do X" often = wire built actions to a new surface.
- **Focused (patch-level absence):** save=`verify_user`, reject, the fetch-to-blob player, the write-target schema, `extraction_worklist`, `crypto.decrypt`, `/admin/tasks/{id}` (the bond link) all EXIST. The genuinely-new backend = a byte-serving endpoint (mirror `recording_for` + decrypt) + a projection query + a flag status + a derived bond + a proof-view audit. The UX (card list + 2-pane component) is the bulk; the backend is small.
- **Redesign-level + "already-present-in-different-form":** the byte-serving is `recording_for` *for a different proof table* — the project already serves auth'd encrypted-ish bytes for jump recordings; KYC byte-serving is the same pattern over `UserProof`.
- **Contrarian:** Does "mostly built" under-rate the integration (wiring + tests + the audit)? Test → it's a cost-shape claim, not zero-effort; the audit + flag + projection are real adds. Holds as "the backend delta is small relative to the UX," with the caveat that near-copies still need wiring+tests.
- **5-test:** Novelty MED; Scrutiny SURVIVES; Fertility MED; Actionability HIGH (right-sizes the estimate); Mechanism-independence YES. → **ACTIONABLE.**

### M3 — The proof-centric work inversion (Inversion — sharpest)
- **Generic inversion:** the user organizes by VERIFICATION (the goal); invert to organize the WORK by PROOF (the evidence) — Level-1.
- **System-level (depth-check):** Level-2 — the operator's irreducible unit is *one viewing of one proof*, which yields *many* attributes satisfying *many* verifications. So the system-level shape is: **the detail view batches ALL attributes a proof yields in one viewing**, while the verification cards stay the navigation/goal grain. Re-watching the same id photo under three verification cards is the waste the per-verification-only reading creates.
- **Focused:** `verify_user` already takes a **dict** (`{birth_date, gender, country}`) — so the per-proof batch save is *free*; the editor-right shows all keys a proof yields, one save flips all the verifications. card = navigate-by-goal; detail = work-by-proof.
- **Contrarian:** doesn't batching confuse the operator (too many keys)? Test → no: it matches the document (an id literally shows name+DOB+sex+nationality together); filling them together is *more* natural than artificially splitting by verification. The single-key sketch is the simple case; the batch is the general case.
- **5-test:** Novelty HIGH (inverts the user's stated organization without contradicting the goal); Scrutiny SURVIVES (grounded in the `verify_user` dict + the document reality); Fertility HIGH (the core efficiency); Actionability HIGH; Mechanism-independence YES (sensemaking reached it via the many-to-many fold). → **ACTIONABLE** (re-test trigger: this *refines* the user's per-verification UX — keep the cards as navigation, make the detail batch per-proof; flag for Critique to confirm it honors the user's card sketch).

### M4 — The task-bond as an inverted matching read (Domain-transfer / Constraint-manipulation)
- **Generic:** A reverse relationship is often the existing forward query, run inverted — don't model a new edge.
- **Focused:** matching already answers "which users match this task's filters" (`user_matches`/`audience_query`). The bond is the **inverse**: "which open tasks' filters does this verification's attribute satisfy." Reuse the matching/filter engine inverted; no new bond model.
- **Constraint ADD:** add "the bond must reflect current filters" → forces the derived read (a stored edge couldn't).
- **Constraint REMOVE:** remove "filters cleanly name verifications" → exposes the one fuzzy part (O-1): filters are attribute-based, the verification↔attribute map is indirect; the bond is approximate, flag the fuzzy cases.
- **Contrarian:** is inverting the matching query expensive (scan all open tasks)? Test → at points-scale (≤250 tasks, `BROWSE_SCAN_LIMIT=200`) it's cheap; a graduation (an index) only if task volume grows. Holds.
- **5-test:** Novelty MED; Scrutiny SURVIVES; Fertility MED; Actionability HIGH; Mechanism-independence YES. → **ACTIONABLE.**

### M5 — Flag as the bidirectional escalation primitive (Absence-recognition / Extrapolation)
- **Generic:** A "hold" action is really an escalation channel — "I'm not the right judge, route this elsewhere."
- **Focused:** flag isn't reject-lite; it's the human-in-the-loop ESCAPE HATCH: this case needs a senior / more info / a specialist. It parks the proof in a flagged sub-queue with a reason; it decides nothing.
- **Extrapolation (the AI phase):** when the AI takes over extraction, the AI will FLAG low-confidence cases to a human (AI→human) — the *same* primitive, inverted direction. So flag is the escalation channel that *survives the AI takeover*: human→senior now, AI→human later. Design it as the durable escalation primitive, not a throwaway.
- **Contrarian:** is "design flag for the AI phase" over-engineering now? Test → keep the *now* minimal (a flagged status + reason + sub-queue), but NAME it as the escalation channel so the AI phase reuses it rather than inventing a parallel one. Don't build AI-flagging now; don't model flag as disposable either.
- **5-test:** Novelty MED-HIGH (reframes the one new action as durable infrastructure); Scrutiny SURVIVES; Fertility HIGH (one primitive, two phases); Actionability HIGH (minimal-now, named-for-later); Mechanism-independence YES. → **ACTIONABLE** (the now-build is minimal; AI-flagging is RESEARCH-FRONTIER).

### M6 — Contrarian-to-test-and-reject (Inversion — the frame-challenge)
- **(a) STORE the task-bond** (a task↔verification table): Test → **reject**: a stored edge duplicates `Task.filters` (the requirement truth) and drifts when a launcher edits filters. Single-source-of-truth forbids it; derive.
- **(b) FLIP the user-detail browse pane open** (serve bytes there): Test → **reject**: leaks KYC documents into the casual browse view (the privacy hole); the gated+audited extraction surface is the correct shape (browse=metadata / extract=bytes).
- **(c) TWO BESPOKE SCREENS** (extraction + verdict separately): Test → **reject**: duplicates the shared evidence+action shell the user *explicitly* flagged to avoid ("similar view/UX in task verification").
- **(d) System-level inversion (the SV6 spine):** the operator extracts ATTRIBUTES, not verifications — `verify_user` *derives* the verification from the attributes. So the card "Verification for X" is the goal label; the operator's act writes attribute values. This IS the spine; stated here as the inversion that generated it.
- **5-test (on d):** Novelty MED (names the spine's origin); Scrutiny SURVIVES (grounded in `verify_user`'s derive-and-flip); Fertility HIGH; Actionability HIGH; Mechanism-independence YES. → **ACTIONABLE** (a/b/c recorded tested-and-rejected; d confirms the spine).

### M7 — The deliverable is a component-spec + access-policy, not a screen mockup (Absence-recognition)
- **Generic:** A deliverable should foreground its *reusable* parts; a screen mockup is the instance, the component + the policy are the assets.
- **Focused (patch-level absence):** the finding should deliver (a) the **evidence-ruling component contract** (params: byte-source / action-fields / submit-fn); (b) the **access-scoping policy** (browse=metadata / extract=bytes-gated-audited / encrypted-at-rest); (c) the **build sequence** (the 9 pieces ordered); (d) an **ASCII** of the card-list + the 2-pane detail as the *instance* — clearly the instance, not the asset.
- **Redesign-level + "already-present":** the project already has fe-admin components (the fetch-to-blob player, the read-view panes); the evidence-ruling component formalizes the pattern those gesture at into a named, parameterized asset.
- **Contrarian:** is a component-spec over-formal for a UX discussion the user opened casually? Test → no: the user named the cross-flow reuse, which *is* a component contract; co-locating the component + the policy + the ASCII serves their "let's discuss" better than a bare mockup. Minimal shape that carries the two-flow ask.
- **5-test:** Novelty MED; Scrutiny SURVIVES; Fertility HIGH (the finding's shape); Actionability HIGH; Mechanism-independence YES (M1's primitive-first implies the same deliverable shape). → **ACTIONABLE.**

---

## Inherited Frame Audit

- **Seed's central assumption:** the SV6 spine (the 3-grain operation + the evidence-ruling primitive + the access-scoping).
- **Challenge scan:** does any candidate explicitly challenge it? **YES** — M6 (store-the-bond / flip-the-browse / two-screens / attributes-vs-verifications) inverts the spine's load-bearing commitments and each survives the test.
- **Firing condition:** the audit does **NOT fire** (the inherited frame has explicit challenges in the candidate set, each tested). Proceed to assembly.

---

## Assembly Check — the emergent architecture

Combining the ACTIONABLE survivors **M1 + M2 + M3 + M7**:

> **The deliverable is a reusable operator-ruling COMPONENT + a gated byte-access POLICY, wired to mostly-built actions — working per-proof, navigating per-verification — that powers BOTH KYC extraction and task-verdict.**

The composition:
- **M1** names the component (evidence-pane + action-pane + next, two configs).
- **M2** shows the actions + player + write-target + queue already exist — the new backend is small (byte-serving + projection + flag + bond + audit).
- **M3** sets the work efficiency: the detail batches all of a proof's attributes (one viewing), while the cards navigate by verification (goal).
- **M7** packages it as a component-spec + an access-policy + a build sequence + an ASCII-instance.

**Emergent value:** this reframes the user's "let's discuss how operators verify" from "design an extraction screen" to **"build a two-flow operator-ruling primitive + a byte-access policy, mostly by wiring existing actions, organized so the operator never re-watches the same proof."** The strategic payoff — task-verdict retrofits onto the same component — is invisible to a "build the extraction screen" reading. The genuinely-new, genuinely-hard surface shrinks to: the byte-serving endpoint (gated+audited), the projection (the proof↔verification↔attribute fold), the flag escalation primitive, and the 2-pane component itself.

**Re-test trigger (M3 → the user's per-verification card sketch):** M3 *refines* the user's UX — keep the per-verification cards as the navigation/goal grain, but make the per-proof detail BATCH all the attributes a proof yields (not one key per verification). Flagged for Critique to confirm this honors the user's "Verification for X" card model while removing the re-watch waste.

---

## Telemetry
- **Generators applied:** 4/4 (Combination M1 · Absence-recognition M2/M5/M7 · Domain-transfer M4 · Extrapolation M5).
- **Framers applied:** 3/3 (Lens-shift M1/M2 · Constraint-manipulation M4 [both ADD+REMOVE] · Inversion M3/M6 [depth-iterated to system-level at M3 + M6d]).
- **Convergence:** YES — M1+M2+M3+M7 converge on the component+policy two-flow architecture (4 mechanisms → high confidence).
- **Survivors tested:** 7/7 mechanisms 5-tested; dispositions assigned (7 ACTIONABLE; M5's AI-flagging is RESEARCH-FRONTIER; M4's index is a graduation).
- **Constraint-manipulation both-direction:** satisfied (M4 ADD=reflect-current-filters→derive; REMOVE=filters-don't-name-verifications→the fuzzy O-1).
- **Absence-recognition both-levels:** satisfied (M2/M7 carry patch + redesign + already-present-in-different-form).
- **Inversion depth-check:** satisfied (M3 iterated to the one-viewing-yields-many-attributes system level; M6d to attributes-not-verifications).
- **Inherited Frame Audit:** did not fire (frame challenged by M6 + survived).
- **Failure modes observed:** none (generate-then-test separated; 7 mechanisms; M6 challenged the frame after M1-M5; every move cites confirmed code; 7 ACTIONABLE; the uncomfortable M3/M6 tested with extra care).
- **Overall: PROCEED** — full coverage + strong convergence + all survivors tested + one re-test trigger flagged for Critique (M3 → the user's card sketch).
