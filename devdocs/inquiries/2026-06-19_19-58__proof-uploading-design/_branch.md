# Branch: Proof Uploading Design

## Source Input

```text
Formalize the design of the Proof Uploading component of Crowdjump's Attribute Verification Pipeline. USER CONSTRAINT: Attribute Extraction is done MANUALLY by an operator at launch (no AI extraction). Grounded current state: the 8-table verification schema is fully built (src/db/models/verification.py — ProofType, VerificationType, VerificationProofRequirement, UserProof [file_path/file_hash/extracted_data/status], UserVerification, VerificationProofUsage, VerificationData [what matching filters on; flagged 'encrypt in production'], VerificationHistory); the byte-storage layer src/services/blobstore.py exists but is bound to ProofBlob (the task-recording blob table); the bot→backend file-reference pattern exists (built this session for task recordings, route R4); OPERATOR_USER_IDS exists (src/config.py:90); email + phone verification work but write to the User model (OUTSIDE this pipeline). LOAD-BEARING HYPOTHESIS to test: at launch, Proof Uploading rides the operator cockpit (step S3 from the launchable-MVP roadmap at devdocs/inquiries/2026-06-19_13-19__launchable-mvp-next-10-steps) — user uploads a proof (UserProof) → operator reviews → operator MANUALLY types the verified attributes (writes VerificationData) + marks UserVerification verified — the SAME operator-review shape as task-completion verification, so attribute-proof review becomes a SECOND QUEUE in the same cockpit (build the cockpit once, two inbound queues). Design the Proof Uploading flow and resolve the key decisions: (1) byte storage — generalize the blob layer for both proof types vs keep UserProof.file_path; (2) one-cockpit-two-queues vs a separate verification-review tool; (3) which proof types for the MVP (ID+selfie is the key new one — yields age/country; social-media creds later; leave email/phone as-is); (4) app-level vs task-level verification (the concept says "both seamlessly"); (5) the PII/KYC trust floor (encryption, retention/erasure, operator access). Deliverable: the design + a build order.
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-19_19-58__proof-uploading-design/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** I1
- **Verdict:** HIGH-PROCEED
- **Flagged conditions:** none

## Question

**Literal statement (I1):** "Formalize the design of the Proof Uploading component of Crowdjump's Attribute Verification Pipeline — with manual operator extraction at launch — resolving 5 key decisions (byte storage, one-cockpit-two-queues, MVP proof types, app-level vs task-level, the PII/KYC floor), and produce the design + a build order."

**What kind of ask this carries (MQ1 verdict-axis ambiguities):**
- The deliverable is firmly **a design (the Proof Uploading flow) + 5 resolved decisions + a build order**.
- Open — the **grain** of the design: data-flow/**architecture** vs an **implementation spec** (models/services/endpoints) vs a **UX/user-journey** vs a **decision-record**.
- Open — whether **"formalize"** means *test* the load-bearing hypothesis (the operator-cockpit-unification, given "to test") or *elaborate* it as settled.

**What action-endpoints are plausible (MQ3 intent-axis ambiguities):**
- `produce-a-buildable-design` vs `resolve-the-5-decisions` vs `validate-the-cockpit-hypothesis`.
- Endpoint shape: a **design-finding + build-order** (input to a future build) vs a **decision-record**.

## Goal

**Deliverable shape (Deconstruct):** a **design** (the Proof Uploading flow/architecture) **+ 5 resolved decisions + a build order**. **Kinds:** design prose + a data-flow (upload → store → `UserProof` → operator review → manual-extract → `VerificationData`/`UserVerification`) + per-fork resolutions with rationale + a sequenced build order, grounded in the real schema/infra. **Bounds:** the Proof Uploading component; manual extraction at launch; reuse existing infra; ID+selfie MVP; rides the S3 cockpit; PII/KYC floor; not a rewrite, not AI, not re-plumbing email/phone.

**Why a good answer might be wanted (MultiDepth WHY-axis — preserve as open):**
- `ship-velocity/reuse` — lean on existing infra + the cockpit to ship Proof Uploading cheaply.
- `trust-compliance/KYC` — handle identity/PII safely (legal + matching integrity).
- `product-correctness` — Proof Uploading is what **populates the verified-attribute data matching filters on** (today matching runs on dev-seeded data).
- `architectural-coherence` — unify the two proof types (task-recording + attribute-proof) under one cockpit/blob layer, not parallel stacks.

**Context downstream needs (MQ2 context-need ambiguities):**
- **verdict:** the grounded current state (warm) — the 8-table schema; `blobstore`/`ProofBlob` coupling; the bot→backend file pattern; `OPERATOR_USER_IDS`; email/phone verifying into `User` OUTSIDE the pipeline — + the launchable-MVP **S3 operator cockpit** (the unification target).
- **kinds:** the design must cover the **upload channel**, **byte storage**, the **UserProof** write, the **operator review queue**, the **manual-extraction write-path** (operator → `VerificationData` + `UserVerification`), and the **trust floor**.
- **stance:** MVP / operator-manual / solo; **reuse existing infra**; **PII/KYC-sensitive**; fits the launchable-MVP build-order frame.

**Negative spec / boundary (MQ4):**
- **NO AI extraction** (manual at launch).
- **Leave email/phone as-is** (not re-plumbed into the pipeline now).
- **Social-media credentials deferred** (ID+selfie is the MVP proof type).
- **NOT a rewrite** (reuse existing infra); the **task-completion-verdict design is S3's scope** — Proof Uploading *rides* the cockpit, doesn't redesign task verification.

## Considered Articulations

- **Item I1 — design the Proof Uploading component:**
  1. **Data-flow architecture design:** end-to-end flow (upload channel → byte storage → `UserProof` → operator review queue → manual extraction → `VerificationData`/`UserVerification`), 5 decisions resolved with rationale, + a build order.
  2. **Hypothesis-validation design:** stress-test "Proof Uploading rides the S3 cockpit as a second queue" — confirm/refute the unification first, then design around the verdict, + the 5 decisions + build order.
  3. **Decision-record:** primarily resolve the 5 forks (storage / cockpit / proof-types / app-vs-task / trust-floor); the flow as connective tissue; + a build order.
  4. **MVP-slice design:** the leanest buildable Proof Uploading (ID+selfie upload → operator manual-verify → `VerificationData`), reusing the cockpit + blob layer, deferring the rest, + a build order.
  5. **Trust-floor-first design:** lead with the PII/KYC floor (encryption, retention/erasure, operator access) as the gating constraint, design the upload/review flow within it, + the 5 decisions + build order.

## Scope Check

Question covers goal. The question (design Proof Uploading + resolve 5 decisions) and the goal (a grounded design-flow + 5 resolutions + a build order) align; the Deconstruct bounds (this component, manual extraction, reuse infra, ID+selfie MVP, rides S3, PII floor, not-a-rewrite) match.

**Specific-vs-pattern:** the ask points at *this* repo's verification schema + infra (warm), so address the **specific project state** as the primary frame — the design must be grounded in the real `verification.py` schema + `blobstore`/cockpit reality, not a generic KYC checklist. The **grain** openness (architecture vs impl-spec vs decision-record) is preserved for the pipeline; the default lean (per the MVP/reuse stance) is toward a buildable architecture + decision-resolutions, but all grains stay on the table. The **load-bearing hypothesis** (the cockpit-unification) is preserved AS a hypothesis to test (Sensemaking + Critique must actually test it, not assume it).

_No Layer Commitment (a component design, not a discipline/protocol/framework artifact)._

_No Synthesis Trigger (a new design grounded in the live schema + ONE roadmap dependency [the S3 cockpit], not a consolidation of two-or-more prior findings). The S3-cockpit dependency is carried as a load-bearing hypothesis the pipeline tests, not an inherited commitment to roll up._
