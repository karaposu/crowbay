# Routelister — operator verification workflow + UX (onward route-field)

## User Input

```text
territory: devdocs/inquiries/2026-06-23_05-32__operator-verification-workflow-ux/ (the inquiry's
artifacts). goal: "turn the settled operator-verification DESIGN into onward directions — the
build pieces (primitive + byte-serving + projection + actions + screens), the access policy, the
consolidation, and the named activation gate (uploads must land first)."
Concluded model: a 3-grain operation (user-queue → verification-cards → proof 2-pane detail) over
a reusable evidence-ruling PRIMITIVE (2 configs: extract→verify_user / rule-jump→rule_jump), gated
by a phase-aware ACCESS-SCOPING (browse=metadata / extract=bytes, gated+audited, decrypt-on-serve).
SHARPEST FINDING (critique C4): PROOF_UPLOAD_ENABLED=False → the extraction UX is the LAST link —
enable uploads → users upload → THEN extract; the design is ready, the BUILD is gated on uploads.
(Full route-field + RELATES-TO in the skill invocation.)
```

**Mode:** root / project-space (breadth) · **Entry:** fresh. **Goal made explicit:** enumerate the onward directions the settled design offers — the activation gate, the build pieces, the access policy, the consolidation, the deferred clusters — typed and guided, choosing none.

---

## Map Header
- **Identities enumerated:** 12
- **High-Priority (loud now):** 5 (R1 upload-path · R2 primitive · R3 byte-serving+audit · R7 screens · R8 finding)
- **Essential-count (`core` routes):** 7 — R1 (core, gates all) · R2 (core) · R3 (core) · R4 (core · @uploads) · R7 (core · @uploads) · R8 (core now) · R9 (core · @task-verdict)
- **Build status (2026-06-23):** ✅ R1 (confirmed-built + dev-seed) · R2 · R3 · R4 · R5 · R6 · R7 **BUILT + tested** (full suite 343 pass); R8 **consolidated** into `finding.md` (Implementation Status). Remaining: R9 (verdict-retrofit), R10/R11/R12 (frontier). The watch-and-fill operator workflow is functional end-to-end, pending real member uploads (R1's activation gate = the Telegram gateway).

## Route Index

| # | Direction | engagement-type | Priority | Essentiality | ✓ |
|---|---|---|---|---|---|
| R1 | land the upload path (the activation gate) | DEVELOP | HIGH | core (gates the operation) | |
| R2 | the evidence-ruling primitive (the reusable component) | DEVELOP | HIGH | core | |
| R3 | the byte-serving endpoint + proof-view audit | DEVELOP | HIGH | core | |
| R4 | the per-verification projection | DEVELOP | MED | core · @uploads | |
| R5 | the actions (wire save/reject + add flag) | DEVELOP | MED | supporting | |
| R6 | the derived task-bond (inverted matching) | DEVELOP | LOW | supporting | |
| R7 | the extraction screens (card-list + 2-pane detail) | DEVELOP | HIGH | core · @uploads | |
| R8 | consolidate the finding (component-spec + access-policy) | CONSOLIDATE | HIGH | core | |
| R9 | the verdict-UI retrofit (primitive config B) | DEVELOP | LOW | core · @task-verdict | |
| R10 | the niche verification-type definition path | INVESTIGATE-FRONTIER | LOW | peripheral | |
| R11 | AI-flagging (flag's other direction) | INVESTIGATE-FRONTIER | LOW | peripheral | |
| R12 | the view_kyc_proof capability refinement | REFINE | LOW | peripheral | |

---

## Per-Route Records

### R1 — Land the upload path (the activation gate)
- **Goal:** the extraction operation has real proofs to act on · **engagement-type:** DEVELOP (teleological, project-space)
- **Move:** enable the verification upload path — flip `PROOF_UPLOAD_ENABLED` + build/land the upload component so users can upload KYC proofs.
- **Lands:** users have uploaded proofs; the extraction queue is non-empty; the operator has work.
- **Touches:** `config.PROOF_UPLOAD_ENABLED` · the (stubbed) verification upload component · the `UserProof` write path.
- **WHY:** the entire extraction UX is the LAST link in a chain (uploads → proofs exist → extract); without uploaded proofs the operator screens render an empty queue, so the end goal (operators doing extraction) **cannot land until this does** — it is the headline gating precondition the critique (C4) surfaced.
- **Priority:** HIGH **Confidence:** MED **Essentiality:** core
- **Guidance Mode:** compact
  · "this gates the operation's USEFULNESS, not the component's existence" (bc R2/R3/R5 can be built ahead; R4/R7 need real proofs)
  · "the user's mental model assumes proofs are coming in — the code (PROOF_UPLOAD_ENABLED=False) doesn't yet; reconcile this first" (bc the critique flagged the mismatch)
- **Depth-link:** none (the upload component is a separate, stubbed concept).

### R2 — The evidence-ruling primitive (the reusable component)
- **Goal:** one operator-ruling component serving two flows · **engagement-type:** DEVELOP (teleological, project-space)
- **Move:** build the parameterized component {evidence-pane (auth'd bytes→blob→player/img) + action-pane (fields + buttons) + next-advance}; config A (extract) first.
- **Lands:** a reusable fe-admin component the extraction detail instantiates now and task-verdict instantiates later.
- **Touches:** a new fe-admin component · the params (byte-source / action-fields / submit-fn) · the fetch-to-blob player (reused as the evidence-pane).
- **WHY:** the user explicitly named the cross-flow reuse ("similar view/UX in task verification"), so building the shell once means the end goal gains a 2-flow asset (extraction now + task-verdict retrofit later), not a single screen — the strategic payoff a "build the extraction screen" reading misses.
- **Priority:** HIGH **Confidence:** HIGH **Essentiality:** core
- **Guidance Mode:** compact
  · "build the contract first; the detail-UI (R7) is its first instantiation, the verdict-UI (R9) its second" (bc a bespoke detail screen can't be reused)
  · "reuse the fetch-to-blob player as the evidence-pane" (bc it's built + seekable)
- **Depth-link:** none.

### R3 — The byte-serving endpoint + the proof-view audit
- **Goal:** operators can view decrypted KYC proofs, safely · **engagement-type:** DEVELOP (teleological, project-space)
- **Move:** a new operator proof-byte endpoint (`blobstore.read → crypto.decrypt → stream`), `extract_attribute`-gated, with a who-viewed-whose-proof AUDIT; + a thumbnail/poster variant.
- **Lands:** the operator (and later the AI) reads proof bytes through one gated, audited path; bytes stay encrypted at rest.
- **Touches:** a new `GET …/proofs/{id}/bytes` endpoint · `crypto.decrypt` + `blobstore.read` (reused) · `require_capability(extract_attribute)` · a proof-view audit row (extend `VerificationHistory` or new).
- **WHY:** the byte access is the highest-PII surface; serving it gated + AUDITED (the now-essential part, per critique C3) is what makes the corrected data-minimization safe, so the end goal gains operator extraction without a privacy hole.
- **Priority:** HIGH **Confidence:** HIGH **Essentiality:** core
- **Guidance Mode:** compact
  · "byte-serving = recording_for's auth+stream PATTERN + an ADDED crypto.decrypt (recording_for doesn't decrypt)" (bc KYC bytes are Fernet ciphertext)
  · "the AUDIT earns its keep now (even solo); the gate is a no-op-now-correct-later" (bc the founder holds all caps)
- **Depth-link:** none.

### R4 — The per-verification projection
- **Goal:** the cards group a user's proofs by satisfiable verification · **engagement-type:** DEVELOP (teleological, project-space)
- **Move:** compute, for a user, the fold: each uploaded proof → the verifications its proof-type can satisfy (`VerificationProofRequirement` AND/OR) → the attribute key(s) to fill (`services.attributes`).
- **Lands:** a per-verification card model (verification + satisfying proofs + attribute-keys + the bond) the card-UI renders.
- **Touches:** `VerificationProofRequirement` · `services.attributes` · `extraction_worklist` (the per-user queue it drills into).
- **WHY:** the projection IS the proof↔verification↔attribute determination — without it the cards + the editor don't know which verifications/keys to show; so the end goal's card view depends on it — but its coreness only activates once real proofs exist (@uploads).
- **Priority:** MED **Confidence:** HIGH **Essentiality:** core · @uploads
- **Guidance Mode:** compact
  · "a proof satisfying N verifications appears under N cards (the many-to-many fold)" (bc one id → age+gender+country)
- **Depth-link:** none.

### R5 — The actions (wire save/reject + add flag)
- **Goal:** the detail's save/flag/reject write correctly · **engagement-type:** DEVELOP (teleological, project-space)
- **Move:** wire SAVE=`verify_user({the proof's key(s)})` (batched) + REJECT=the built reject path; ADD flag = a `flagged` `UserProof.status` + a reason + a flagged sub-queue.
- **Lands:** the operator's three buttons land on the schema (save writes attributes + flips verifications + consumes proofs; reject marks the proof; flag parks it).
- **Touches:** `verify_user` (reused) · the reject path (reused) · a new `UserProof.status='flagged'` value + a reason field + the flagged sub-queue.
- **WHY:** save/reject already exist, so this is mostly wiring + ONE new write (flag); naming flag as the durable escalation channel (human→senior now, AI→human later) means the end goal's hold-action survives the AI takeover rather than being rebuilt.
- **Priority:** MED **Confidence:** HIGH **Essentiality:** supporting
- **Guidance Mode:** compact
  · "the editor batches the key(s) the SELECTED PROOF yields — single-key (a marriage cert → is_married, the user's sketch) or multi-key (an id)" (bc verify_user takes a dict)
  · "build flag minimal now (status+queue+reason); AI-flagging is R11" (bc don't over-build the future)
- **Depth-link:** none.

### R6 — The derived task-bond (inverted matching)
- **Goal:** the card shows which open tasks need this verification · **engagement-type:** DEVELOP (teleological, project-space)
- **Move:** invert the matching read — "which open tasks' filters require this verification's attribute" (over `Task.filters`); show the clickable task id(s) → `/admin/tasks/{id}` (built).
- **Lands:** the card carries soft motivational context (extract this — task #N waits on it) for the mappable cases.
- **Touches:** `services.matching` (inverted) · `Task.filters` · `/admin/tasks/{id}` (reused link).
- **WHY:** deriving (not storing) keeps the bond true to `Task.filters` (single source); the end goal gains operator motivation context — but only for basic-filter cases (advanced filters are deferred), so the line of sight is partial: a soft signal, not a guarantee.
- **Priority:** LOW **Confidence:** MED **Essentiality:** supporting
- **Guidance Mode:** compact
  · "basic-filter cases only; omit the bond where unmappable — don't show a false 'no task needs this'" (bc advanced filters deferred; the filter→verification map is fuzzy, O-1)
- **Depth-link:** none.

### R7 — The extraction screens (card-list + 2-pane detail)
- **Goal:** the operator's extraction UX, live · **engagement-type:** DEVELOP (teleological, project-space)
- **Move:** build the per-verification card list (name/status + the clickable bond + proof thumbnails) in the user-detail gated extraction section; the 2-pane detail IS the primitive (R2) config A.
- **Lands:** the operator navigates per-verification, works per-proof (watch left, fill right, save/flag/reject, next).
- **Touches:** a new fe-admin extraction section in user-detail · the card renderer (over R4) · the detail = R2 config A (player ← R3, keys ← R4, buttons ← R5).
- **WHY:** this is the headline UX the user sketched; the end goal (operators doing extraction in-browser) lands here — but its referent is uploaded proofs, so its coreness activates @uploads.
- **Priority:** HIGH **Confidence:** HIGH **Essentiality:** core · @uploads
- **Guidance Mode:** compact
  · "the detail is NOT a bespoke screen — it's R2 config A" (bc reuse-across-two-flows)
  · "lives in the gated extraction section, not the metadata browse pane" (bc the access-scoping)
- **Depth-link:** R2 (the primitive it instantiates).

### R8 — Consolidate the finding (component-spec + access-policy + build-sequence + ASCII)
- **Goal:** the inquiry's deliverable, consolidated · **engagement-type:** CONSOLIDATE (epistemic, project-space)
- **Move:** consolidate into the finding: (a) the evidence-ruling component contract; (b) the access-scoping policy; (c) the build sequence (the pieces ordered, gated on R1); (d) an ASCII of the card-list + 2-pane detail — folding in the 5 critique corrections.
- **Lands:** a single finding answering "how operators do verification" + "see the proofs" with the corrections applied.
- **Touches:** the CONCLUDE `finding.md` · the 5 corrections (editor key-grain; THE ACTIVATION TRIGGER; cost-scope; audit-now/gate-later; bond-bounded).
- **WHY:** the loop's whole output is this design; consolidating it (with the activation gate front-and-center) is what makes the end goal land as a usable artifact + an honest sequencing (uploads-first).
- **Priority:** HIGH **Confidence:** HIGH **Essentiality:** core
- **Guidance Mode:** compact
  · "lead with the activation gate (R1) — the design is ready, the build waits on uploads" (bc the critique's sharpest finding)
  · "deliver the component-spec + policy + ASCII, not a bare mockup" (bc the reusable parts are the asset)
- **Depth-link:** this is the CONCLUDE step (next in the loop).

### R9 — The verdict-UI retrofit (primitive config B)
- **Goal:** task-verdict adopts the shared primitive · **engagement-type:** DEVELOP (teleological, project-space)
- **Move:** instantiate R2 as config B (evidence=jump recording, action=verdict, submit=`rule_jump`) — retrofit the existing fe-admin verdict preview onto the primitive.
- **Lands:** task-verdict + extraction share one component; the verdict UX upgrades from a preview to the full 2-pane ruling view.
- **Touches:** R2 (config B params) · `services.verdict.rule_jump` · the existing verdict worklist + recording player.
- **WHY:** this is the reuse payoff the user named; the end goal's strategic value (one primitive, two flows) lands here — deferred until the extraction primitive ships + proves out.
- **Priority:** LOW **Confidence:** MED **Essentiality:** core · @task-verdict
- **Guidance Mode:** compact
  · "free-ish once R2 exists — it's a second config, not a rebuild" (bc the shared shell)
- **Depth-link:** R2.

### R10 — The niche verification-type definition path
- **Goal:** new task-specific verification types can be defined · **engagement-type:** INVESTIGATE-FRONTIER (teleological, project-space)
- **Move:** open the question — who creates a new `VerificationType` + `ProofType` + canonical attribute (e.g. "driver licence") when a task requires it (admin? launcher-at-task-creation?).
- **Lands:** a path for the verification vocabulary to extend beyond the canonical attributes.
- **WHY:** the user's "has driver licence" example needs a definition mechanism the schema doesn't provide; the end goal gains extensible niche verifications — but indirectly, a later-phase concern (O-2, outside this design's core).
- **Priority:** LOW **Confidence:** LOW **Essentiality:** peripheral
- **Guidance Mode:** none
- **Depth-link:** none.

### R11 — AI-flagging (flag's other direction)
- **Goal:** the AI extractor escalates low-confidence cases to a human · **engagement-type:** INVESTIGATE-FRONTIER (teleological, project-space)
- **Move:** when AI takes over extraction, have it FLAG low-confidence cases into the same flagged sub-queue (AI→human) that humans use (human→senior).
- **Lands:** the escalation channel runs both directions across the AI-takeover phase.
- **WHY:** flag (R5) is designed as the durable escalation primitive precisely so the AI phase reuses it; the end goal's human-in-the-loop hatch survives the takeover — a deferred-meta direction (the AI phase).
- **Priority:** LOW **Confidence:** LOW **Essentiality:** peripheral
- **Guidance Mode:** none
- **Depth-link:** R5 (the flag primitive it extends — same concept, later direction).

### R12 — The view_kyc_proof capability refinement
- **Goal:** finer-grained KYC-byte access control · **engagement-type:** REFINE (epistemic, project-space)
- **Move:** split a dedicated `view_kyc_proof` capability from `extract_attribute` so byte-viewing can be gated separately from extraction.
- **Lands:** a finer access grain (a viewer who isn't an extractor, or vice versa).
- **WHY:** at solo scale `extract_attribute` suffices (the founder holds all caps); the end goal gains finer control only when staff differentiate — a graduation (O-4).
- **Priority:** LOW **Confidence:** MED **Essentiality:** peripheral
- **Guidance Mode:** compact
  · "graduation only when a non-extract operator exists" (bc no referent at solo scale)
- **Depth-link:** none.

---

## Excluded (candidate-concepts considered + rejected, with reasons)

- **Store a task↔verification edge** — NOT a route: tested-and-rejected in innovation/critique (drifts from `Task.filters`; violates single-source-of-truth). A rejected design option, not a direction.
- **Flip the user-detail browse pane open (bytes there)** — NOT a route: rejected (leaks KYC to the casual browse; the gated extraction surface is correct).
- **Two bespoke screens (extraction + verdict separately)** — NOT a route: rejected (duplicates the shared shell the user flagged to avoid; R2+R9 supersede it).
- **Re-open the at-rest encryption / the verification schema meaning** — NOT a route: settled priors this inquiry consolidates, not directions (the negative spec).

---

## Telemetry
- **Mode:** root / project-space (breadth) · **Entry:** fresh
- **Identities enumerated:** 12 · **Routes by kind:** teleological 9 (R1-R7, R9, R10, R11 — minus the epistemic) / epistemic 3 (R8 CONSOLIDATE, R12 REFINE). (Recount: teleological = R1/R2/R3/R4/R5/R6/R7/R9/R10/R11 = 10; epistemic = R8/R12 = 2.)
- **High-Priority:** 5 (R1, R2, R3, R7, R8) · **Essential-count:** 7 core (R1/R2/R3/R8 now-ish; R4/R7 @uploads; R9 @task-verdict) · supporting 2 (R5, R6) · peripheral 3 (R10, R11, R12).
- **Individuations made:** 12 · **Uncertain individuations:** 1 (R7 card-UI + detail-UI kept together as "the screens" — the detail is R2's instantiation, so splitting it from the card-list would over-split; flagged). **Stale entries:** 0 (fresh).
- **Convergence:** reached (territory swept at identity resolution; no new identities on re-sweep; uncertain identities included).
- **Frontier flags:** none (the territory is one concluded inquiry).
- **Type-misassignment guard:** the deferred build routes (R9) typed **DEVELOP** (a designed config to build), NOT INVESTIGATE-FRONTIER — its deferral is carried by `Priority LOW` + `Essentiality core · @task-verdict`; R10/R11 typed INVESTIGATE-FRONTIER (genuinely unentered concepts — a definition path / an AI-phase behavior). R1 (the activation gate) typed DEVELOP (build/enable the upload path), with its gating-precondition role carried by WHY + the @uploads qualifier on R4/R7.
- **Failure modes checked:** Over-merge (none — leaned-to-split; R7 the one near-merge, flagged); Under-coverage (none — all onward directions swept); Wrong-grain (none — identities not manifestations); Goal-loss (none — every route climbs to the build/gate/consolidate goal); Type-misassignment (guarded — see above); Selection-creep [L2] (none — attributive Priority/Essentiality only, no winner picked); Process-coupling [L2] (none — no loop/control-flow moves; `_route.md` holds only the concept-map).

**Self-assessment: PROCEED** — the onward field is enumerated at identity resolution, typed + guided, with the activation gate (R1) + the build pieces (R2-R7) + the consolidation (R8) + the deferred clusters (R9-R12) all surfaced and none chosen. Ready for CONCLUDE.
