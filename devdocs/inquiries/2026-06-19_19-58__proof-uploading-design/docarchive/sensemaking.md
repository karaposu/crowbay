## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_19-58__proof-uploading-design/_branch.md` (+ prior `surfacing.md`)

---

# Sensemaking — Proof Uploading Design

## SV1 — Baseline

Design a flow where users upload ID+selfie, an operator reviews + manually extracts attributes, reusing the cockpit + blob layer. Resolve the 5 decisions, give a build order.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- **C-manual-extraction** [USER]: the operator extracts manually at launch (no AI).
- **C-reuse** [VERIFIED]: reuse existing infra (the blob layer, the gateway, the S3 cockpit, `OPERATOR_USER_IDS`).
- **C-seeded-design** [VERIFIED]: the proof types (ID+selfie), verification types (age/gender/location/identity), requirements, and `extraction_capabilities` are ALREADY seeded — the runtime is the gap.
- **C-PII** [VERIFIED]: KYC data is sensitive; `VerificationData.field_value` is flagged "encrypt in production"; proofs are government IDs + biometric selfies.
- **C-selfie-needs-gateway** [VERIFIED]: `selfie_video` ≤50MB > the 20MB standard Bot-API limit → it needs the self-hosted gateway.
- **C-bounds** [MQ4]: not a rewrite, not AI, not re-plumbing email/phone, social-creds deferred.

**Key Insights**
- **KI-runtime-not-design:** the design is ~80% pre-specified in the schema+seed; the inquiry's real work is the **RUNTIME** (upload + review + manual-write) + the 3 live decisions.
- **KI-extraction-is-a-form:** manual extraction = a **guided operator FORM driven by `extraction_capabilities`** (the schema says what to read off) — not free-form. Concrete + low-error.
- **KI-cockpit-unification (the hypothesis):** attribute-proof review and task-recording review share the operator-review shape → a **second queue** in the S3 cockpit (build it once).
- **KI-matching-closure:** Proof Uploading **populates `VerificationData`** → makes matching real (today it reads dev-seeded data). The product WHY.
- **KI-blob-shared:** both proof types + the gateway argue for reusing ONE blob layer (decision #1 → blob, not file_path).

**Structural Points**
- The runtime = **3 pieces** — (1) upload (→ `UserProof` + bytes), (2) the operator review queue (in the cockpit), (3) the manual-extraction write (→ `VerificationData` + `UserVerification`) — wrapped by (4) the trust floor.

**Foundational Principles:** FP-reuse-the-seed (the schema+seed IS the design; build the runtime to it); FP-operator-manual (manual review+extraction at launch, automate later — same pattern as the money loop + task verification); FP-one-cockpit (review surfaces unify); FP-PII-floor-gates-real-IDs.

**Meaning-Nodes:** "the runtime over the seeded schema"; "the cockpit's second queue"; "extraction as a guided form."

### SV2 — Anchor-informed
The design is largely pre-specified by the schema+seed; the real work is the **RUNTIME** — upload (→`UserProof`+bytes) → the operator review queue (a 2nd queue in the S3 cockpit) → manual extraction as a guided form (driven by `extraction_capabilities` → `VerificationData`+`UserVerification`) — wrapped by a PII/KYC floor. Live decisions: blob layer (#1), ride the cockpit (#2), the PII floor (#5). #3 (proof types) seeded; #4 app-level MVP.

*Meta-inspection (post-SV2): H4 names ("runtime-not-design", "extraction-is-a-form", "cockpit-unification") real + grounded. H5 examples (seed.py's types, `extraction_capabilities`, selfie-50MB) verified. Solid.*

---

## Phase 2 — Perspective Checking

- **Technical:** the runtime is small — an upload flow (reuse R4's bot→backend + the gateway for selfie_video) writing `UserProof` + a blob; a review-queue read (pending `UserProof`/`UserVerification`); a manual-extract write (operator form → `VerificationData` rows + `UserVerification.status=verified` + `VerificationProofUsage` + `VerificationHistory`). The blob layer generalizes cleanly (the `blobstore` interface is already generic).
- **Human/Operator:** the job is concrete + guided — view the ID photo, type birth_date/gender/country from the `extraction_capabilities` checklist, eyeball the selfie liveness, click verify. The same operator does task-verdicts + attribute-verification (one cockpit).
- **Human/User (the Jumper):** uploads ID+selfie once (app-level) → operator review → verified attributes → matches more tasks. A one-time onboarding step.
- **Strategic/Long-term:** this makes matching REAL. The manual extraction is the SEED of future AI extraction — `extraction_capabilities` is literally the AI's target output schema; later the AI fills `UserProof.extracted_data` and the operator just confirms. The cockpit's 2nd queue is where the AI-pre-screen graduation lands.
- **Risk/Failure (decisive):** the biggest risk is **PII/KYC mishandling** — storing government IDs + biometric selfies without encryption/retention/access-control is a legal + security liability. The trust floor (#5) is a **GATE before real IDs upload, not polish.** Second risk: **over-generalizing the blob layer** (a big refactor) when a light parallel table is enough (echo of the db-access over-engineering lesson). Third: the cockpit-unification could over-claim — the two review **FORMS** differ (verdict button vs extraction form), even though the queue/shell/auth unify.
- **Resource/Feasibility:** small for an MVP — the schema+seed exist; the infra (blob/gateway/cockpit) is built/designed. The PII floor (encryption/retention) is the heaviest part (real crypto + legal).
- **Definitional/Internal-consistency:** SYNTHESIZES the surfacing facts (seeded design + reuse map) + the launchable-MVP operator-manual pattern, no contradiction. Re-test: cockpit-unification HOLDS at the queue/auth level, REFINED (the review forms differ); blob-reuse HOLDS but should be LIGHT.
- **Phase/Calibration:** phase-dependent — manual extraction now, AI later (the schema anticipates it via `extracted_data`/`extraction_capabilities`); the PII floor's rigor scales with going live on real IDs. Phase-appropriate now; flag the floor hardens before real KYC.

### SV3 — Multi-perspective
The design = the **runtime over the seeded schema**, reusing the blob layer + gateway + the S3 cockpit. The cockpit-unification holds — refined to **one cockpit, two queues, two review forms** (shell/queue/auth unify; the per-item form differs). The decisive constraint is the **PII/KYC floor as a gate**, and the decisive risk is **over-engineering the blob generalization** (keep it light).

*Meta-inspection (post-SV3): H1 candidate set — of the 5 decisions, #3 (proof types) + #4 (app vs task) COLLAPSE (seeded / app-level MVP); the live forks are #1 (storage), #2 (cockpit, refined), #5 (floor). H2 frame: the Proof Uploading runtime, NOT the task-verification redesign (correctly excluded). H3 framing: "design + resolve 5" → "build the runtime over the seeded schema; 3 live decisions resolved." H7 phase: addressed.*

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 — Greenfield design, or filling a runtime over a pre-built schema?
- **Counter:** "the pipeline is unbuilt — design it from scratch."
- **Why it fails (structural):** surfacing VERIFIED the 8-table schema + the seed (proof types, verification types, requirements, `extraction_capabilities`) are ALL built. The only gap is the runtime (upload/review/write). Designing from scratch would ignore/contradict the existing schema.
- **Confidence:** HIGH. **Resolution:** the design = the **RUNTIME over the pre-built schema+seed**. **Fixed:** build to the schema, don't redesign it.

### Ambiguity 2 (load-bearing) — Does the cockpit-unification hold (one cockpit, two queues)?
- **Counter:** "the two review jobs differ — task = approve/reject a recording; attribute = extract structured data from an ID — so they need separate tools."
- **Why it fails (structural):** they share the **queue shape** (operator pulls pending evidence, views it, acts) + the **auth** (`OPERATOR_USER_IDS`) + the **infra** (blob/gateway). What differs is the per-item **review FORM**. So the precise resolution is **one cockpit, two queues, two review forms** — the shell/queue/auth unify (build once); the form differs.
- **Confidence:** HIGH. **Resolution:** unify the shell/queue/auth, NOT the review form. **Fixed:** the hypothesis holds, refined (not killed).

### Ambiguity 3 — Byte storage: generalize the blob layer / keep `UserProof.file_path` / a parallel table?
- **Counter A:** "keep `UserProof.file_path` — it's already there."
- **Counter B:** "fully rename `ProofBlob` → a shared `Blob`."
- **Why file_path fails:** a path on the gateway volume isn't durable (the gateway deletes its files) or encryptable; `Proof` uses the durable blobstore (bytea-in-DB) for exactly this reason. KYC proofs need durable + encryptable storage → the blob layer, NOT a volume path.
- **Why full-rename is heavy:** renaming `ProofBlob` touches the task-proof code (churn) — the over-engineering the db-access inquiry warned against.
- **Confidence:** MED-HIGH. **Resolution:** **use the blob layer (durable, encryptable), kept LIGHT** — extend `blobstore` to store `UserProof` bytes via a parallel blob table (or a generalized one); the exact shape is a build-time sub-decision; the principle (durable blob storage, NOT `file_path`) is fixed. **Fixed:** blob layer not file_path; the generalization stays light.

### Ambiguity 4 — App-level vs task-level verification?
- **Counter:** "the concept says 'both seamlessly' — build both."
- **Why it fails (structural):** app-level (verify once per Jumper; attributes reused across all tasks via `VerificationData`) is the MVP AND what matching ALREADY consumes (it reads `VerificationData` per user, task-agnostic). Task-level (a task demands a specific extra proof) is a layer the schema supports but the MVP doesn't need. Both-now = scope creep.
- **Confidence:** HIGH. **Resolution:** **app-level for the MVP**; task-level deferred (schema-supported). **Fixed:** app-level MVP.

**Load-bearing concept test:** "runtime-over-seeded-schema" — domain-property → VERIFIED (schema+seed exist). "cockpit-unification" — proxy-vs-structural → refined to queue-level (real) vs form-level (differs); validated+sharpened. "extraction-is-a-guided-form" — VERIFIED (`extraction_capabilities` IS the checklist).

### SV4 — Clarified
The design = the **RUNTIME over the pre-built schema+seed**: (1) upload (ID+selfie → `UserProof` + durable blob bytes; selfie reuses the gateway) → (2) the operator review queue (a SECOND QUEUE in the S3 cockpit — unify shell/queue/auth, NOT the form) → (3) manual extraction as a guided form (driven by `extraction_capabilities` → `VerificationData` + `UserVerification.verified` + `VerificationProofUsage` + `VerificationHistory`) → wrapped by (4) the PII/KYC floor (the gate before real IDs). Resolved: #1 blob layer (durable, light), #2 one-cockpit-two-queues-two-forms, #3 ID+selfie (seeded), #4 app-level MVP, #5 the floor is a gate.

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed:** runtime-over-schema; the 3-piece flow + the trust floor; blob layer (light, not file_path); one-cockpit-two-queues-two-forms; ID+selfie seeded; app-level MVP; the PII floor gates real IDs; extraction = a guided form driven by `extraction_capabilities`.

**Eliminated:** greenfield-redesign (the schema exists); `UserProof.file_path`-on-volume (not durable/encryptable); full-blob-rename (heavy churn); same-review-form (the forms differ); build-both-app-and-task-level (scope creep); AI extraction (manual at launch); social-creds (deferred); re-plumb email/phone (left as-is).

**Remaining / open:** the exact light-blob shape (shared `Blob` vs parallel `UserProofBlob` — build-time); the upload channel (bot vs web — lean bot, reusing R4); the PII floor's encryption mechanism + retention specifics (policy); the selfie liveness strictness at launch (operator eyeball).

### SV5 — Constrained
The Proof Uploading runtime over the seeded schema: upload → operator review queue (cockpit's 2nd queue) → manual extraction (guided form) → `VerificationData`; wrapped by the PII floor. 3 live decisions resolved (blob-layer / one-cockpit-two-queues-two-forms / PII-floor-as-gate); 2 pre-answered (proof types seeded / app-level MVP). The build order falls out.

---

## Phase 5 — Conceptual Stabilization

### SV6 — Stabilized Model

**Proof Uploading is the RUNTIME over an already-built schema+seed — not a greenfield design.** The schema (8 tables), the proof types (ID photo + selfie video), the verification types (age/gender/location/identity — mapping *exactly* to the matching filters), the requirement logic, and `extraction_capabilities` (which ARE the operator's extraction checklist) are all seeded. The design specifies the **3-piece runtime + a trust floor**:

1. **Upload** — the user uploads ID+selfie (app-level, once) → a `UserProof` row (status=uploaded) + the bytes in the **blob layer** (durable + encryptable; `selfie_video` ≤50MB reuses the **gateway**, since it exceeds the 20MB API limit). *Channel: the Telegram bot, reusing the R4 file pattern.*
2. **Operator review queue** — a **SECOND QUEUE in the S3 operator cockpit**: the cockpit shell + the pending-queue + the operator auth (`OPERATOR_USER_IDS`) unify with task-completion review; the **per-item review FORM differs** (a structured extraction form vs a verdict button).
3. **Manual extraction (a guided form)** — the operator reads the proof and types the attributes `extraction_capabilities` names (birth_date, gender, nationality/country) → writes `VerificationData` + flips `UserVerification` to verified + records `VerificationProofUsage` + `VerificationHistory`. This is what **makes matching real**.
4. **The PII/KYC trust floor (a GATE, not polish)** — encryption-at-rest for `VerificationData.field_value` + the proof bytes; a retention/erasure policy (the blobstore already has `delete`); operator-access scoping. It **gates** the first real ID upload.

**Decisions resolved:** #1 **blob layer** (durable, not `file_path`; a LIGHT generalization). #2 **one cockpit, two queues, two review forms** (the hypothesis holds at the queue/shell/auth level — refined; the forms differ). #3 **ID+selfie** (seeded). #4 **app-level** MVP (task-level schema-supported, deferred). #5 **the PII floor is a gate**.

**Build order (falls out):** (a) the light blob generalization → (b) the upload flow (`UserProof` + bytes, reusing R4/gateway) → (c) the cockpit's verification queue + the guided extraction form → (d) the PII floor (encryption + retention + access) → (e) first real verification (operator-manual). The cockpit (S3) is the shared dependency — Proof Uploading's queue lands when S3 is built.

**Difference from SV1:** SV1 = "design an upload+review flow." SV6 = "**it's the RUNTIME over a pre-built + pre-seeded schema** (the design is ~80% in the seed; `extraction_capabilities` IS the operator checklist); the **3-piece runtime + a PII floor that gates**; the cockpit-unification holds **at the queue/auth level but the review forms differ**; the blob layer is reused **light**; ID+selfie + app-level are settled by the seed — and this is **what makes the matching engine real**."

**1 OPEN:** the exact light-blob shape + the PII encryption/retention specifics (build-time / policy).

---

## Self-Assessment (failure modes + telemetry)

- **Status-quo bias:** avoided — tested the schema against the seed rather than assuming greenfield; the "runtime-not-design" verdict is evidence-based (the seed exists).
- **Premature stabilization:** 4 ambiguities each tested with a structural counter; perspectives produced new anchors (the form-differs refinement; the PII-floor-as-gate; the over-engineering risk on the blob layer). Not premature.
- **Anchor dominance:** rests on independent anchors (seeded-schema; cockpit-unification; matching-closure; PII-gate). Removing one doesn't collapse the model.
- **Perspective blindness:** the uncomfortable Risk perspective (PII/KYC liability + blob over-engineering) was checked and reshaped the answer (the floor is a gate; keep the blob light).
- **Clean-resolution trap:** each resolution refuted its counter structurally (the seed disproves greenfield; the durability/encryptability need disproves file_path; the queue/form distinction refines the unification).
- **Self-reference:** n/a (a codebase design).
- **Saturation:** perspectives saturated; SV1→SV6 delta large (flat upload-flow → runtime-over-seeded-schema + the PII-gate + the queue/form refinement); anchors span 5 types. 4/4 ambiguities HIGH; 1 OPEN (blob shape + PII specifics — build-time/policy).
- **Verdict: PROCEED.** The design is the 3-piece runtime + a PII-gate over the seeded schema; the cockpit-unification holds (refined to queue-not-form); the blob layer is reused light; ID+selfie + app-level are seed-settled. Next: Decomposition.
