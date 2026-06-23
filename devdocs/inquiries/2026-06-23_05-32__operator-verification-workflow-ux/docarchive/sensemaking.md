# Sensemaking — operator verification workflow + UX

## User Input

```text
devdocs/inquiries/2026-06-23_05-32__operator-verification-workflow-ux/_branch.md
CONSUME (same folder): surfacing.md (50 facets + frontier F-1…F-6) + articulate_simple.md.
STRUCTURAL + PROCESS layer — build the stable conceptual structure for the operator
verification (extraction) workflow + UX. Job: (1) anchors (grain / operation / access-scoping /
reusable-primitive / backend surface), (2) relational claims (the grain nesting + the
many-to-many fold; reuse-vs-add; two-views; the primitive's shared-shell/differing-params),
(3) resolve F-1…F-6, (4) the Inherited Commitments re-test. NOT building, NOT re-opening priors.
(Full confirmed code facts + settled-priors list are in the skill invocation + _branch.md.)
```

---

## SV1 — Baseline Understanding

The operator needs to see uploaded KYC proofs (overriding the metadata-only pane) and do the attribute extraction by hand, via a card UI: per-verification cards with proof thumbnails, click a thumbnail → a watch-left/edit-right page → fill the value → save/flag/reject. The naive read: "build a card screen + a 2-pane editor + let operators see the proof bytes." The less-naive read (from surfacing): most of the *actions* already exist (save=`verify_user`, reject built), the real new work is serving the encrypted bytes + a per-verification projection + defining flag + a derived task-bond, and the screen is actually a *reusable primitive* shared with task-verification — and the data-minimization "override" is really a *scoping* (a second reader), not an abandonment.

---

## Phase 1 — Cognitive Anchor Extraction

### Constraints
- **C1** — Bytes stay **Fernet-encrypted at rest** (`UserProofBlob` ciphertext); operator access = decrypt-**on-serve**, not decrypt-at-rest. Access ≠ storage.
- **C2** — SAVE is fixed: `verify_user(user, attributes: dict, identity_confirmed: bool)` writes `VerificationData` + flips the satisfied `UserVerification`s + consumes the `UserProof`s + audits. The editor's key/value feeds the `attributes` dict.
- **C3** — Attribute names are **canonical + lowercased** (`services.attributes`: birth_date/city/country/gender). The editor key must map to a canonical name (or define a new one).
- **C4** — A verification is satisfied by proof TYPES via `VerificationProofRequirement` (AND/OR through `alternative_group`); attributes are extracted FROM proofs and SATISFY verifications. The operator's real input is **attributes**; the verification is the derived consequence.
- **C5** — No `task_id` in the verification schema; task requirements live in `Task.filters` (attribute-based, via `matching`). Any task-bond is derived, not stored.
- **C6** — Serving KYC bytes needs **gating + audit** (a who-viewed-whose-proof trail) the metadata browse never needed.

### Key Insights
- **KI1 — The operator's true unit of work is the PROOF, not the verification.** They watch one proof (an id photo) and extract every attribute it carries (birth_date, gender, country), which may satisfy several verifications at once. The user's "per-verification card" is the GOAL view; the "per-proof detail" is the WORK view. The card and the detail are *different grains by design*, bridged by a many-to-many fold.
- **KI2 — The data-minimization "correction" is a SCOPING, not a reversal.** "Metadata-only" was correct for the casual *browse* reader (the built user-detail pane); the operator-*extractor* is a different reader doing a different job and is granted bytes (gated + audited). The principle holds; it gains a per-reader axis. Two views, two access levels — not one view flipped open.
- **KI3 — The new backend is small and localized; the new UX is the bulk.** SAVE + REJECT + the player + the write-target + the task-link target + the queue all REUSE built code. The genuinely-new backend is: a byte-serving endpoint (decrypt-on-serve), a per-verification projection, the FLAG action, the derived task-bond query, and a proof-view audit. The hard, novel surface is the 2-pane UX + the projection — not the actions.
- **KI4 — The screen is a reusable PRIMITIVE.** "Evidence-pane (left) + action-pane (right) + next-advance" is one component with two parameterizations: extract-attribute (evidence=KYC proof; action=key/value form → `verify_user`) and rule-jump (evidence=jump recording; action=verdict → `rule_jump`). Designing it once is the strategic payoff the user named.
- **KI5 — "Task-specific verification" is a reframe, not a schema concept.** Verifications are user-level KYC. "This verification is niche, task #N requires it" = "this verification grants an attribute that (few) open tasks' filters require." Niche = derived rarity; the bond = motivational context, computed on read.

### Structural Points
- **SP1** — The GRAIN spine: global queue (per-USER, = `extraction_worklist`) → a user's per-VERIFICATION cards (new projection) → per-PROOF detail (the 2-pane work view). Three grains, nested, not aligned.
- **SP2** — The many-to-many fold: a proof → many attributes; a verification ← many proof-types (AND/OR); an attribute → satisfies a verification. The card groups by verification (goal); the detail works by proof (evidence).
- **SP3** — The reuse-vs-add ledger (KI3) is the cost backbone.
- **SP4** — Two views (browse-metadata vs extract-bytes) realize the access-scoping (KI2).
- **SP5** — The reusable primitive (KI4) is the shared shell; extract-attribute and rule-jump are its two configs.

### Foundational Principles
- **FP1 — Single source of truth for requirements:** a task's requirements ARE its `filters`; don't store a redundant task↔verification edge that can drift — derive the bond.
- **FP2 — Cheapest-correct:** where an action exists (save/reject), WIRE it; don't rebuild. The new work is only what has no referent (byte-serving, flag, projection, audit, bond-query).
- **FP3 — Access is per-reader+per-purpose, gated+audited:** data-minimization governs WHO sees WHAT for WHICH job, not a global withhold.

### Meaning-Nodes
- **MN1** — grain (user / verification / proof) — the organizing axis.
- **MN2** — the evidence-ruling primitive — the reusable component.
- **MN3** — access-scoping (browse vs extract) — the corrected data-minimization.
- **MN4** — derived task-bond — motivational context computed over `Task.filters`.
- **MN5** — flag = the held middle state (the one new action).

### SV2 — Anchor-Informed Understanding
The design is not "a card screen." It's a **grain-nested operation** (per-user queue → per-verification cards → per-proof 2-pane detail) whose *actions mostly already exist*, expressed through a **reusable evidence-ruling primitive** also used by task-verification, gated by a **corrected access-scoping** (the operator-extractor is a second, byte-authorized reader on top of the metadata browser), with the genuinely-new backend localized to byte-serving + a projection + flag + a derived bond + an audit. The user's per-verification card and per-proof detail are *deliberately different grains* bridged by the proof↔verification↔attribute fold.

*Meta-Inspection (post-SV2): H4 (concept names) — "evidence-ruling primitive", "access-scoping", "derived task-bond" are loop-coined; tested in Phase 3. H5 (motivating examples) — the card/2-pane sketch is one instance; the specific-vs-pattern cue (does it generalize to task-verdict?) is the user's own ask, tested in Phase 3.*

---

## Phase 2 — Perspective Checking

**Technical / Logical.** SAVE=`verify_user(attributes dict)` — the editor can save *multiple* keys at once (a proof's full yield), not just one; the user's single-key is the simple case. Byte-serving = `blobstore.read → crypto.decrypt → stream`, mirroring `recording_for`. The projection (user's proofs → satisfiable verifications → attributes) is a query over `VerificationProofRequirement` + `services.attributes`. → anchor **A-tech**: every action+evidence path maps to a named existing function except flag, byte-serving, and the projection.

**Human / User (the operator, currently the founder).** The operator wants to clear a queue: see who has pending proofs, open a proof, read the value off it (the birth date on the ID), type it, save, next. The per-verification card matches how the *requirement* is framed ("we need age-verified users"); the per-proof detail matches the *act* (read the ID). The operator benefits from filling all of a proof's attributes in one viewing. → **A-human**: the work-efficient grain is per-proof; the goal-legible grain is per-verification; the design must serve both.

**Strategic / Long-term.** The AI takes over extraction later — and the AI calls the *same* `verify_user` with bytes it reads via the *same* byte-serving path. So the byte-access + the write are phase-invariant; only the extractor changes (human→AI). And the 2-pane primitive is reused by task-verdict. Investing in the primitive + the byte-path pays across phases and flows. → **A-strat**: design the byte-path + the write as extractor-agnostic; design the screen as a primitive.

**Risk / Failure.** (a) Serving KYC bytes is the highest-PII surface — it MUST be gated + audited (who saw whose passport, when), or it's a privacy hole. (b) FLAG, undefined, could become a dumping ground (everything flagged, nothing resolved) — it needs a clear meaning + a path out. (c) The derived task-bond's filter→verification mapping is fuzzy (filters are attribute-based; "age≥18" ↔ age_verification is indirect) — the bond may be approximate. (d) "has driver licence" is a NEW verification type+attribute — niche requirements need a *definition* path (who creates the VerificationType/ProofType?). → anchors **A-risk-a..d** (each → an ambiguity-collapse or a flagged open).

**Resource / Feasibility.** Solo operator, finite time. The byte-serving endpoint + the projection + the player-reuse are an afternoon-ish each; flag is a status+queue; the 2-pane component is the real build. The backend is small; the UX is the investment. → confirms KI3/FP2.

**Ethical / Systemic.** KYC bytes are maximally sensitive. The corrected access is ethically defensible *only* with the gate + audit (C6) + the at-rest encryption (C1) intact. The principle isn't abandoned; it's enforced at a finer grain. → fixes C1+C6 as non-negotiable.

**Definitional / Internal Consistency.** Does "the operator extracts a verification" hold? No — the operator extracts ATTRIBUTES; the verification is *derived* (`verify_user` flips it from the attributes). So the card "Verification for X" is the *goal label*; the operator's act writes attributes. Consistent once we say: card = goal; detail-save = attributes; verification = derived. No contradiction, but a needed precision (the user's "fill the verification's value" is really "fill the attribute the verification needs").

**Definitional / Frame-exit Completeness.** *Gating: FIRES* — the inquiry inherits multi-value terms used across distinct values: "verification" (KYC attribute-verification HERE vs task-proof-VERDICT via `rule_jump`), "proof" (KYC UserProof vs jump recording Proof), "evidence-ruling" (extraction vs verdict). Applying the meta-categories:
  1. **Existence Enumeration.** "Verification" project-wide: (i) KYC attribute-verification (this inquiry); (ii) the task-jump proof-verdict (`rule_jump` — did the jumper do the task?). "Proof" project-wide: (i) `UserProof` (KYC document/biometric); (ii) `Proof` (a jump's screen recording). Two referent-families.
  2. **Role Assessment.** The task-verdict referent is OUTSIDE the extraction frame, BUT the user explicitly bonds them ("similar view/UX in task verification"). Is the design's coherence preserved if task-verdict is ignored? Partially — the extraction design stands alone, but the user's *strategic* ask (the reusable primitive) needs both. → Re-locate: design the extraction primarily; lift the shared UX into a *primitive* parameterized for both (the reusable-primitive anchor IS this relocation).
  3. **Verdict Rigor.** The "extraction and task-verdict share one UX primitive" claim — strongest counter: they differ enough (key/value form vs 2-button verdict; KYC sensitivity vs task recording) that forcing one component over-couples them. Structural test: the SHARED part (auth'd-bytes→blob→media-pane + an action-panel + next) is genuinely identical; the DIFFERING part (the action-panel's fields + the write fn) is cleanly parameterizable. The counter fails — the shared shell is real, the difference is a config. Verdict HOLDS (one primitive, two configs).
  4. **Residual.** Any frame-exit concern uncaptured? The AI-phase reader (future) — captured in the strategic perspective (extractor-agnostic byte-path). No further residual; terminate.

**Phase / Calibration-State.** *Required + FIRES:* the human-extraction-NOW vs AI-extraction-LATER phase. The byte-access + the write (`verify_user`) are phase-invariant (the AI uses the same paths); only the extractor changes. The access-scoping must be phase-aware: human-now gets bytes (gated); AI-later gets bytes (programmatically) — and in BOTH, bytes don't leak to the general browse. The design is phase-honest: it builds the human path on extractor-agnostic primitives. The early default (human operator, gated by `extract_attribute`) is correct now; the AI phase reuses, doesn't rebuild.

### SV3 — Multi-Perspective Understanding
The model sharpens into **a grain-nested operation over a reusable primitive, gated by a phase-aware access-scoping**, with three precisions: (1) the operator's real input is ATTRIBUTES (verification is derived) — the card is the goal, the detail-save is attributes; (2) "verification" + "proof" have two project-wide referents (KYC vs task-verdict), and the user's strategic ask is exactly to share the UX *primitive* across them; (3) the byte-path + write are *extractor-agnostic* (human-now / AI-later both use them), so the access-scoping is phase-aware. The risk perspective seeded four checks (byte-audit, flag-definition, fuzzy-bond, niche-type-definition) now entering ambiguity collapse.

*Meta-Inspection (post-SV3): H1 (candidate set) — are the three grains really distinct? user-queue vs verification-card vs proof-detail are distinct units (distinct entities + distinct ops) — distinct. H2/H7 handled by Frame-exit + Phase/Calibration above. H3 (question framing) — "make operators see proofs" correctly broadened to "design the extraction operation" (the user's own scope).*

---

## Phase 3 — Ambiguity Collapse

### AC-1 (F-1) — The grain nesting + the per-verification projection
**Ambiguity:** How do the three grains nest, and where does the per-verification card list live?
**Strongest counter-interpretation:** Organize purely per-PROOF (here are the user's proofs; extract each) — simpler, matches the operator's actual viewing unit, avoids the projection.
**Why the counter fails (structural grounds):** The user explicitly wants per-VERIFICATION cards ("Verification for age/is_married"), because that's how the *requirement* reads and how the task-bond attaches (a task requires a *verification*, not a *proof*). A pure per-proof view loses the verification framing + the bond. But the counter has a real kernel: the operator works per-proof. So the resolution is BOTH grains, nested: per-verification card (goal) → per-proof detail (work), bridged by the fold.
**Confidence:** HIGH.
**Resolution:** **Three nested grains.** Global queue (per-USER, = `extraction_worklist`) → a user's per-VERIFICATION cards (a NEW projection: for each pending verification the user could earn, list the satisfying proofs they uploaded + the attribute(s) to fill) → per-PROOF 2-pane detail (watch one proof, fill ALL attributes it yields — possibly across several verifications). The card list lives in the **user-detail context** (a gated "verifications / extraction" section), reached from the global queue.
**What is now fixed?** The nesting; the card-grain=verification, detail-grain=proof; the projection is new; the card list extends user-detail.
**What is no longer allowed?** A flat per-proof-only view (loses the verification framing + bond); a card list as a top-level entity divorced from the user.
**What now depends on this?** The byte-serving placement, the task-bond attachment (per-card), the workflow.
**What changed in the model?** KI1 sharpened — goal-grain (card) vs work-grain (detail), bridged by the fold.

### AC-2 (F-2) — The task-bond: derive vs store + the niche reframe
**Ambiguity:** Is "task #N requires this verification" a derived query or a new stored edge? And what is a "niche/task-specific verification"?
**Strongest counter-interpretation:** STORE a task↔verification edge — explicit, fast to read, no fuzzy filter-mapping.
**Why the counter fails (structural grounds):** A task's requirements ALREADY live in `Task.filters` (the single source of truth, evaluated by `matching`). A stored edge would DUPLICATE that and DRIFT from it (a launcher edits filters; the edge goes stale). FP1 (single source of truth) forbids the redundant edge. So DERIVE: the bond = a query mapping the verification's granted-attribute(s) to the open tasks whose filters require that attribute.
**Confidence:** HIGH (the drift argument is structural).
**Resolution:** **DERIVE the bond** — a read over `Task.filters` (which open tasks require the attribute this verification grants). The clickable task id REUSES `GET /admin/tasks/{id}`. **Reframe "niche verification":** there is no task-owned verification; "niche/task-specific" = "a verification whose granted attribute (few) open tasks' filters require" — derived rarity, not ownership. The card's bond is *motivational context* (extract this because task #N waits on it), computed on read.
**What is now fixed?** The bond is derived, not stored; niche = derived rarity; the link reuses the task read-view.
**What is no longer allowed?** A stored task↔verification edge; treating "task-specific verification" as a schema entity.
**What now depends on this?** The card's bond component; a new derived-bond query; the fuzzy filter→attribute→verification mapping (flagged as approximate — see Open).
**What changed in the model?** KI5 confirmed; the bond is a read, not a model.
*Caveat (A-risk-c):* the filter→verification mapping is indirect (filters are attribute-based); the bond is approximate. *Caveat (A-risk-d):* a *new* niche verification (e.g. "driver licence") needs a definition path (a new `VerificationType`+`ProofType`+attribute) — admin/launcher-driven, out of this design's core but flagged.

### AC-3 (F-3) — The action semantics + grain
**Ambiguity:** What do SAVE / REJECT / FLAG do, and at what grain?
**Strongest counter-interpretation:** All three are per-verification (grant/deny a verification).
**Why the counter fails (structural grounds):** `verify_user` takes an *attributes dict* (per-attribute, batchable) and DERIVES the verifications — so SAVE is per-attribute(s), not per-verification. REJECT targets a PROOF (`UserProof.status` has a `rejected` value — a proof can be fraudulent/illegible/wrong-type) — per-proof, not per-verification. So the grains differ by action.
**Confidence:** HIGH (grounded in the `verify_user` dict + the `UserProof.status` enum).
**Resolution:**
- **SAVE** = `verify_user({attrs})` — the editor's filled key/value(s) → writes `VerificationData` + flips the satisfied verifications + consumes the proofs + audits. Per-attribute input, batched per-proof (fill all a proof yields). Optionally exposes `identity_confirmed`.
- **REJECT** = mark the **PROOF** `rejected` + a reason (it's fraudulent/illegible/wrong-type); no attributes written; the verification stays pending until a valid proof arrives. Per-proof.
- **FLAG** (NEW) = a **non-terminal HOLD**: set the proof/extraction to a `flagged` status + a reason, parking it in a flagged sub-queue for a second reviewer (or the founder) — "escalate, don't decide." Per-proof. It writes no attributes and rejects nothing.
**What is now fixed?** Save=per-attribute(batched)→verify_user; reject=per-proof→status rejected+reason; flag=per-proof→held status+reason+sub-queue.
**What is no longer allowed?** Treating save as per-verification; flag as a terminal decision; reject as silent (it carries a reason).
**What now depends on this?** The editor's action panel; the new flag status+queue; the proof status lifecycle (uploaded→verified/rejected/flagged).
**What changed in the model?** MN5 defined (flag = the held middle state, the one genuinely-new action).

### AC-4 (F-4) — The access-scoping + placement + audit
**Ambiguity:** Where does byte-access live, and how is it gated/audited?
**Strongest counter-interpretation:** Flip the user-detail pane to serve bytes (the user said "in dashboard, users, see all proofs").
**Why the counter fails (structural grounds):** The user-detail BROWSE (metadata) and the EXTRACTION (bytes) are different readers/jobs (KI2). Flipping the browse pane open exposes KYC bytes to every casual user-view — the privacy hole the risk perspective named. The correct shape: a SEPARATE, gated extraction surface *within* the user context.
**Confidence:** HIGH.
**Resolution:** **Two views, two access levels.** The user-detail pane keeps its metadata summary (browse). A **gated "Verifications / Extraction" section** (in user-detail, or a sub-view reached from the global queue) shows the proofs with BYTE access + the per-verification cards — gated on the **`extract_attribute` capability** (the operator who extracts is the one who sees bytes; a finer `view_kyc_proof` capability is a future graduation) — and **audited** (a who-viewed-whose-proof trail, extending `VerificationHistory` or a new proof-view log). Bytes stay encrypted at rest; the endpoint decrypts on serve.
**What is now fixed?** Browse=metadata (unchanged), extract=bytes (gated `extract_attribute` + audited); the byte-access is a separate surface, not the browse pane flipped.
**What is no longer allowed?** Serving KYC bytes in the general user-detail browse; un-audited byte access.
**What now depends on this?** The byte-serving endpoint's gate+audit; the proof-view audit (new); the capability grain.
**What changed in the model?** KI2/FP3 confirmed — per-reader access, gated+audited.

### AC-5 (F-5) — The reusable primitive
**Ambiguity:** Is the watch-left/act-right view one shared component or two bespoke screens?
**Strongest counter-interpretation:** Two bespoke screens — extraction and task-verdict differ enough (KYC vs recording; key/value vs verdict) to not share.
**Why the counter fails (structural grounds — Clean-Resolution-Trap guard):** The SHARED structure is genuinely identical: load auth'd bytes → Blob → a media pane (player for video / img for photo), beside an action panel, with next-advance. The DIFFERING structure is cleanly a config: the action panel's fields (a key/value form vs a 2-button verdict) + the submit fn (`verify_user` vs `rule_jump`). Two bespoke screens would duplicate the shared shell — exactly what the user flagged to avoid.
**Confidence:** HIGH.
**Resolution:** **One primitive, two configs.** The **operator evidence-ruling view** = {evidence-pane (auth'd-bytes→blob→player/img) + action-pane (parameterized fields + buttons) + next-advance}. Config A (extract-attribute): evidence=KYC proof; action=key/value form + [save/flag/reject]; write=`verify_user`. Config B (rule-jump): evidence=jump recording; action=verdict + [verified/rejected]; write=`rule_jump`. The finding names the component + its two parameterizations.
**What is now fixed?** The shared shell; the two configs as parameters; the deliverable names a primitive, not two screens.
**What is no longer allowed?** Two bespoke un-shared screens.
**What now depends on this?** The component's parameter contract; the eventual task-verdict UX retrofit.
**What changed in the model?** KI4/MN2 confirmed — the strategic payoff.

### AC-6 (F-6) — The byte-serving access-control + audit
**Ambiguity:** How is the byte-serving endpoint controlled?
**Resolution (folds into AC-4):** the endpoint = `blobstore.read → crypto.decrypt → stream`, `require_capability(extract_attribute)`-gated, audited (who-viewed-whose-proof). A thumbnail/poster variant (downscale/poster) is the same path, smaller payload. A finer `view_kyc_proof` capability is a future graduation (at solo scale the admin holds all caps). **Confidence:** HIGH. *(Listed for completeness; the substance is in AC-4.)*

### AC-7 (load-bearing concept test) — "evidence-ruling primitive" / "access-scoping" / "derived task-bond"
**Ambiguity:** Loop-coined neologisms or real structural distinctions?
**Why the counter fails (structural grounds):** Each names a distinct, code-grounded structure: the *primitive* = a real shared shell with two cleanly-parameterized configs (`verify_user` vs `rule_jump`); *access-scoping* = a real per-reader gate (browse-metadata vs extract-bytes, the latter `extract_attribute`-gated + audited); *derived task-bond* = a real query over `Task.filters` (not a stored edge). All three predict concrete code; none is decorative. (User-language: the user said "card / watch / fill / save-flag-reject / similar view in task verification" — the primitive names exactly their "similar view," the access-scoping their "we need to see proofs," the bond their "task bond.")
**Confidence:** HIGH. **Resolution:** keep the three as the finding's vocabulary.

### AC-8 (specific-vs-pattern cue) — extraction-only, or the general operator-ruling pattern?
**Ambiguity:** Is the deliverable scoped to KYC extraction, or a general operator-ruling design?
**Why the counter fails:** the `_branch.md` Scope Check settled it: the SPECIFIC operator-verification design is primary; the reusable-template generalization is a *named* facet (the user's own "similar view in task verification"), bounded to the two instantiations (extract-attribute + rule-jump) — NOT a generalization to all operator operations.
**Confidence:** HIGH. **Resolution:** scope to extraction primarily; name the primitive + its two configs; don't over-generalize.

### SV4 — Clarified Understanding
All six frontier flags resolved HIGH-confidence. The design is: **a three-grain operation** (per-user queue → per-verification cards [new projection] → per-proof 2-pane detail), built on the **evidence-ruling primitive** (one component, two configs), gated by a **phase-aware access-scoping** (browse=metadata unchanged; extract=bytes, `extract_attribute`-gated + audited; bytes encrypted at rest), with actions **save**=`verify_user`(per-attribute batched), **reject**=per-proof status+reason, **flag**=new per-proof held state+sub-queue, and a **derived task-bond** (a read over `Task.filters`, reusing the task read-view). No longer viable: a flat per-proof view, a stored task-bond, flipping the browse pane open, two bespoke screens, flag-as-terminal.

---

## Phase 4 — Degrees-of-Freedom Reduction

**Now fixed:**
- The three-grain nesting + the per-verification projection (goal-grain) + per-proof detail (work-grain).
- The evidence-ruling primitive (shared shell + two configs).
- The access-scoping (browse-metadata vs extract-bytes, gated `extract_attribute` + audited; encrypted at rest).
- The actions: save=`verify_user` (per-attribute batched, optional `identity_confirmed`); reject=per-proof status+reason; flag=new per-proof held+sub-queue.
- The task-bond derived over `Task.filters`; the link reuses `/admin/tasks/{id}`.
- The reuse-vs-add ledger (reuse: save/reject/player/write-target/task-link/queue/decrypt; add: byte-serving/projection/flag/derived-bond/proof-audit/2-pane component).

**Eliminated:** flat per-proof-only view; stored task-bond; flipping the browse pane open; two bespoke screens; flag-as-terminal-decision; save-as-per-verification.

**Remaining viable (genuinely open, flagged — not collapsed):**
- **O-1** — The fuzzy filter→attribute→verification mapping for the derived bond (filters are attribute-based; the verification↔attribute map needs a small lookup). Approximate; refine at build.
- **O-2** — The definition path for NEW niche verification types ("driver licence") — who creates the `VerificationType`/`ProofType`/attribute (admin? launcher-at-task-creation?). Out of this design's core; flagged.
- **O-3** — The exact flag semantics beyond "held + sub-queue" (does it notify? auto-expire? who resolves?) — minimal now (held status + reason), elaborated when a second reviewer exists.
- **O-4** — A finer `view_kyc_proof` capability vs gating on `extract_attribute` — deferred; `extract_attribute` suffices at solo scale.

### SV5 — Constrained Understanding
The solution space reduces to a single coherent design: the three-grain operation over the evidence-ruling primitive, gated by the phase-aware access-scoping, with the actions wired to built code (save/reject) + one new action (flag) + a localized new backend (byte-serving/projection/derived-bond/audit). The only genuinely-open items are build-time refinements (the fuzzy bond mapping, the niche-type definition path, the flag elaboration, the capability grain) — not model instability.

---

## Phase 5 — Conceptual Stabilization

### Inherited Commitments Re-test (Synthesis Trigger — required)

**IC-1 — the pending-backends user-detail metadata-only stance.** *Re-tested.* The just-built user-detail pane serves `UserDetail` (metadata: verification names + attribute values, no bytes). The correction does NOT refute this — it ADDS a second reader (the operator-extractor) on a separate, gated, byte-serving surface. **RE-TESTED — commitment confirmed but frame revised:** metadata-only holds for its actual scope (the casual *browse*); the frame is revised from "global withhold" to "per-reader access" (browse=metadata / extract=bytes-gated). Evidence: `UserDetail` schema (metadata) + the new extraction surface is distinct + `extract_attribute`-gated.

**IC-2 — save/flag/reject lands on `verify_user` + reject + the schema.** *Re-tested against real code.* SAVE=`verify_user(attributes dict)` → `VerificationData` + flips `UserVerification` + consumes `UserProof` + audits ✓. REJECT=the built reject path → `UserProof.status='rejected'` + reason ✓. FLAG=NEW — `UserProof.status` enum (uploaded/verified/rejected) has no `flagged` value yet; flag ADDS a status + a sub-queue. **RE-TESTED — confirmed for save/reject; flag flagged as the one genuinely-new action** (no built referent; a clean additive: a status value + a reason + a queue). Evidence: `verify_user` signature + `_consume_proofs` + the reject path + the `UserProof.status` enum.

**IC-3 — the derived task-bond consolidates `Task.filters`.** *Re-tested.* No `task_id` in any verification model; `Task.filters` (JSON) + `services.matching` are the requirement truth. The bond = a query mapping the verification's attribute to open tasks' filters. **RE-TESTED — commitment confirmed:** the bond is derived, not stored; storing an edge would violate single-source-of-truth (FP1). Evidence: the verification models carry no task FK; `Task.filters` + `matching.user_matches`. *Caveat:* the filter→verification mapping is indirect (O-1).

**IC-4 — operator byte-access vs at-rest encryption (distinct layers).** *Re-tested against real code.* Bytes are Fernet ciphertext at rest (`UserProofBlob` + `crypto`); the byte-serving endpoint decrypts ON SERVE to a gated+audited operator (mirroring `recording_for`). **RE-TESTED — commitment confirmed:** access (decrypt-on-serve, gated, audited) and storage (encrypted-at-rest) are distinct layers; the at-rest encryption commitment is untouched. Evidence: `crypto.decrypt` + `blobstore` + the serve-time decrypt path; the bytes never stored decrypted.

All four inherited commitments **re-tested with cited evidence**; IC-1 frame-revised (per-reader), IC-2 confirmed-with-one-new-action (flag), IC-3/IC-4 confirmed. None inherited-without-re-test.

### SV6 — Stabilized Model

**The operator verification (extraction) workflow + UX = a three-grain operation over a reusable evidence-ruling primitive, gated by a phase-aware access-scoping.**

**The spine (three nested grains):**
- **Queue (per-USER)** — `extraction_worklist` (built): users with pending uploaded proofs.
- **Cards (per-VERIFICATION)** — a NEW projection under a user: for each pending verification, the satisfying uploaded proofs (thumbnails) + the attribute(s) to fill + the **derived task-bond** (which open tasks require it, clickable → `/admin/tasks/{id}`). The *goal* grain.
- **Detail (per-PROOF)** — the **evidence-ruling primitive**: watch-left (the proof, via byte-serving + the fetch-to-blob player/img), edit-right (the attribute key(s), empty value(s)) + [save / flag / reject]. The *work* grain. The many-to-many fold means one proof may fill several attributes across several verifications.

**The actions:**
- **SAVE** = `verify_user({attrs})` (built) — writes `VerificationData` + flips the satisfied `UserVerification`s + consumes the proofs + audits; per-attribute, batched per-proof; optional `identity_confirmed`.
- **REJECT** = mark the PROOF `rejected` + a reason (built path); per-proof; no attributes.
- **FLAG** = NEW — a non-terminal HOLD: the proof → `flagged` + a reason → a flagged sub-queue (escalate, don't decide); per-proof.

**The access-scoping (corrected data-minimization, phase-aware):**
- BROWSE (user-detail, metadata) — unchanged, correct.
- EXTRACT (the new gated surface) — bytes, `extract_attribute`-gated, **audited** (who-viewed-whose-proof), decrypt-on-serve; bytes stay encrypted at rest. Phase-invariant: the AI extractor later uses the same byte-path + `verify_user`.

**The reusable primitive:** {evidence-pane + action-pane + next-advance}, two configs — **extract-attribute** (KYC proof → key/value form → `verify_user`) and **rule-jump** (jump recording → verdict → `rule_jump`). Designed once; task-verdict is the second instantiation.

**The reuse-vs-add ledger:**
- REUSE (built): `verify_user` (save) · the reject path · the fetch-to-blob player · the write-target schema · `/admin/tasks/{id}` (the bond link) · `extraction_worklist` (the queue) · `crypto.decrypt` + `blobstore`.
- ADD (new): the byte-serving endpoint (decrypt-on-serve, gated, audited) · the per-verification projection · the FLAG action (status + sub-queue) · the derived task-bond query · the proof-view audit · the thumbnail/poster · the 2-pane evidence-ruling component.

**How SV6 differs from SV1:** SV1 saw "build a card screen + a 2-pane editor + show the bytes." SV6 sees **a three-grain operation whose actions mostly already exist**, expressed through a **reusable primitive** shared with task-verdict, gated by a **scoping correction** (a second byte-authorized reader, not the browse pane flipped open), with the genuinely-new work localized to byte-serving + a projection + flag + a derived bond + an audit — and the operator's true unit is the PROOF (verification is derived), so the card (goal) and the detail (work) are deliberately different grains bridged by the proof↔verification↔attribute fold.

---

## Saturation Telemetry
- **Perspective saturation:** reached — the last perspectives (Frame-exit, Phase/Calibration) relocated/confirmed rather than producing new anchor *types*; Risk + Technical produced the substantive new anchors.
- **Ambiguity resolution ratio:** 8/8 collapsed HIGH (F-1…F-6 + 2 concept tests); 4 items left explicitly OPEN as build-refinements (O-1 fuzzy bond, O-2 niche-type definition, O-3 flag elaboration, O-4 capability grain) — flagged, not dropped.
- **SV delta (SV1→SV6):** large — from "a card screen" to a three-grain operation + a reusable primitive + a scoping correction + a localized reuse-vs-add ledger, with the verification-is-derived and the proof-is-the-work-unit precisions.
- **Anchor diversity:** constraints (6) + insights (5) + structural points (5) + principles (3) + meaning-nodes (5), from 9 perspectives. Multi-type, multi-perspective.
- **Failure modes checked:** Status-quo bias (none — re-tested priors against live code; corrected the metadata-only stance with frame-revision, didn't rubber-stamp); Premature stabilization (guarded — 8 counter-interpretations stated + structurally defeated); Anchor dominance (the grain spine is balanced by the access-scoping + the primitive — removing grain doesn't collapse them); Perspective blindness (the uncomfortable Risk perspective seeded 4 anchors — byte-audit, flag, fuzzy-bond, niche-type); Clean resolution trap (AC-5 explicitly refuted the two-bespoke-screens counter on structural grounds); Self-reference (n/a — domain is code/product, not the discipline).

**Verdict: PROCEED** — SV6 is a stable, low-ambiguity model; all six frontier flags resolved with structural grounds; all four inherited commitments re-tested against live code (one frame-revised, one with a named new action, two confirmed); open items are honest build-refinements, not model instability. Ready for Decomposition.
