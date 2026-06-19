## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_19-58__proof-uploading-design/_branch.md`

(Goal: design the Proof Uploading component — upload → store → UserProof → operator review → manual extraction → VerificationData — with manual extraction at launch, reusing existing infra, resolving 5 decisions + a build order.)

---

# Surfacing — Proof Uploading Design

## Mode + Entry

- **Mode:** hybrid — **artifact** (the real schema + seed + infra in `src/`) + **possibility** (the design options/decisions). **Entry:** signal-first.
- **Focus-deep fired** — read `db/models/verification.py` (the 8-table schema), `db/seed.py` (the seeded proof/verification types + requirements), `services/blobstore.py` + `db/models/proof.py` (the blob layer), and surveyed the bot flows + web client + `OPERATOR_USER_IDS`, to ground the design on the *real* state.

---

## Traversal Trace

### Region A — What's BUILT (the substrate; CLEARED — reused, not designed-from-scratch)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| A1 | **the 8-table verification schema** (`verification.py`: ProofType, VerificationType, VerificationProofRequirement, UserProof, UserVerification, VerificationProofUsage, VerificationData, VerificationHistory) | core | HIGH | the full pipeline data model — built, ported "near-verbatim" |
| A2 | **`blobstore.py`** — generic write/read/delete → opaque locator, but **bound to `ProofBlob`** (the task-recording blob table) | core | HIGH | the byte-storage layer; reusable-in-shape, coupled to ProofBlob (decision #1) |
| A3 | **the self-hosted gateway + bot→backend file-reference pattern** (route R4, this session) | core | HIGH | large-file delivery from Telegram; needed for `selfie_video` (>20MB) |
| A4 | **`OPERATOR_USER_IDS`** (`config.py:90`) — the operator allow-list | core | HIGH | the cockpit's auth substrate |
| A5 | **the S3 operator cockpit** (launchable-MVP roadmap) — designed, the central build, NOT yet built | core | HIGH | the unification target (the hypothesis); reviews task recordings |
| A6 | **email + phone verification** — work, but write to the `User` model (is_email_verified / phone_verified_at), OUTSIDE this pipeline | sub | HIGH | left as-is (MQ4); not re-plumbed |
| A7 | a minimal **web client** (`fe/`: app.js, index.html) + the **bot flows** (`bot/flows/`: submit.py is the task-proof flow) | sub | MED | the candidate upload surfaces (bot vs web) |

### Region B — The SEEDED design (a KEY finding: Proof Uploading is largely pre-specified)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| B1 | **2 ProofTypes seeded** — `government_id_photo` (document, ≤10MB jpg/png) + `selfie_video` (biometric, ≤50MB/15s mp4) | core | HIGH | ID+selfie ARE the seeded proofs — decision #3 is largely pre-answered |
| B2 | **4 VerificationTypes seeded** — `age_verification`, `gender_verification`, `location_verification` (tier 1), `basic_identity` (tier 2) | core | HIGH | **they map EXACTLY to the matching filter fields** (age/gender/location) + identity/trust |
| B3 | **requirement logic seeded** (`REQUIREMENTS`) — basic_identity = ID AND selfie; age/gender = ID OR selfie (alt_group=1); location = ID | core | HIGH | the AND/OR proof logic is pre-wired (decision #4 substrate) |
| B4 | **`extraction_capabilities` per ProofType IS the operator's manual-extraction checklist** — ID photo → full_name/birth_date/gender/nationality/document_number; selfie → face/liveness/age/gender estimates | core | HIGH | **the schema tells the operator what to read off** — manual extraction is a guided form, not free-form |
| B5 | **`VerificationData` is what matching reads** (field_name/field_value, is_current, confidence; flagged "encrypt in production") | core | HIGH | the output of extraction; closes the loop to matching (product-correctness) |

### Region C — The UNBUILT runtime (the actual gap — what this design must specify)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| C1 | **the upload flow** — user uploads a proof file → bytes stored → `UserProof` row (status=uploaded) | core | HIGH | no endpoint/flow writes UserProof today; the channel (bot vs web) is open |
| C2 | **the operator review queue** — list pending `UserProof`/`UserVerification`, view the proof | core | HIGH | the second queue in the cockpit (the hypothesis) |
| C3 | **the manual-extraction write-path** — operator reads the proof → types attributes → writes `VerificationData` + flips `UserVerification` to verified (+ `VerificationHistory`) | core | HIGH | the ONLY production writer today is `grant_verified_attributes` (DEV/TEST) |
| C4 | **the trust/PII floor** — encryption of `field_value`/bytes, retention/erasure, operator-access scoping | core | HIGH | KYC data is sensitive; the schema flags "encrypt in production" (decision #5) |

### Region D — The 5 decisions (the design forks)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| D1 | **#1 byte storage** — generalize the blob layer (ProofBlob → a shared blob) vs keep `UserProof.file_path` | core | HIGH | UserProof has file_path+file_hash (not a locator); Proof uses blobstore locators — an inconsistency to resolve |
| D2 | **#2 cockpit** — one-cockpit-two-queues (ride S3) vs a separate verification-review tool | core | HIGH | the load-bearing hypothesis |
| D3 | **#3 MVP proof types** — ID+selfie (seeded) vs broader; social-creds deferred; email/phone as-is | sub | HIGH | largely pre-answered by the seed (B1) |
| D4 | **#4 app-level vs task-level** — verify once per Jumper (app) vs per-task proof demands | core | HIGH | "both seamlessly" (concept); app-level is the MVP; the schema supports both |
| D5 | **#5 PII/KYC floor** — encryption, retention/erasure, operator access | core | HIGH | the gating constraint before real IDs upload (= C4) |

### Region E — Reuse map + the cockpit-unification hypothesis

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| E1 | **the blob layer + gateway are SHARED infra** — selfie_video (≤50MB) needs the gateway (>20MB); both proof types' bytes want durable storage (the blob layer) | core | HIGH | argues for generalizing the blob layer (D1) + reusing the gateway (not just the bot pattern) |
| E2 | **the cockpit-unification** — task-recording review and attribute-proof review are the SAME shape (view evidence → render verdict/data); a second queue in S3 | core | HIGH | THE hypothesis (D2); the manual-extraction form is driven by `extraction_capabilities` (B4) |
| E3 | **the matching closure** — Proof Uploading POPULATES `VerificationData`, which matching filters on (today dev-seeded) — so this is what makes matching real | core | HIGH | the product-correctness WHY; ties this design to the matching engine + the launch |

---

## State Summary

- **Territory echo:** the verification schema + seed + the reusable infra (blob/gateway/cockpit) + the design option-space.
- **Purpose echo:** design the Proof Uploading flow (manual extraction at launch) + resolve 5 decisions + a build order, grounded + reuse-first.
- **Coverage map:** A (built infra) — confirmed (code-read); B (seeded design) — confirmed (seed.py read — a key finding: largely pre-specified); C (unbuilt runtime) — confirmed (the actual gap); D (decisions) — enumerated; E (reuse + hypothesis) — confirmed.
- **Confirmed-absent:** no upload endpoint/flow writing `UserProof`; no operator review queue for proofs; no production manual-extraction write-path (only the DEV/TEST `grant_verified_attributes`); no encryption/retention on the KYC data yet.
- **Concept-names list:**
  - `seed-reveals-the-design` (coined-term, B1–B4) — the proof/verification types + requirements + extraction-capabilities are pre-seeded; the runtime is the gap.
  - `extraction-capabilities-is-the-checklist` (structural-reference, B4) — manual extraction is a guided form driven by the schema, not free-form.
  - `verification-types-map-to-matching-filters` (structural-reference, B2) — age/gender/location verification ↔ the matching filter fields.
  - `cockpit-unification` (vocabulary, E2) — attribute-proof review = a second queue in the S3 cockpit.
  - `blob-layer-is-shared-infra` (structural-reference, E1) — selfie_video needs the gateway; both proof types want the blob layer → generalize it.
  - `matching-closure` (vocabulary, E3) — Proof Uploading populates the data matching reads (makes matching real).
- **Recency:** all code items are filesystem-backed (`source: filesystem`); the verification schema/seed predate this session; the blob/gateway infra is from this session. The Region C/D items (the design) are `source: none` (possibility). Recency used as signal only.
- **Frontier flags:**
  - The **upload channel** (bot — reusing R4 + the gateway — vs the web client) is open (A7/C1) — for sensemaking.
  - Whether the **manual-extraction form** should be free-form or driven by `extraction_capabilities` (B4 suggests the latter).
  - The **selfie_video liveness** at launch — operator eyeballs it (no AI liveness) — is the anti-fraud floor for basic_identity; how strict?
- **Workspace-populated:** `{populated: true, populated-at: 2026-06-19_19-5x, extent: 5 regions / 24 items}`.

---

## Telemetry

- Mode: artifact + possibility (hybrid) · Entry: signal-first
- Cycles: 5 (one per region) · Items: 24 · Tags: core 18 / sub 4 / side 0 / umbrella 0
- Sub-phase fired: no (explicit-bounded) · Focus-deep fired: yes (verification.py + seed.py + blobstore/proof + bot flows + config read)
- Convergence: territory swept; the KEY finding (the design is largely pre-seeded; the gap is the runtime) grounded; the 5 decisions + the reuse map + the hypothesis surfaced; nothing filtered at uncertain level.
- Workspace-overload: not triggered
- Failure modes checked — LAYER 1: Missed-relevance (guarded — read seed.py rather than assuming greenfield; found the pre-seeded design + the selfie-video-needs-the-gateway fact) · Over-coverage (no) · Territory-mis-binding (no) · Recency modes (no — signal only). LAYER 2: Interpretive-overstep (held to item-tagging + code facts; the *design resolution* of the 5 decisions + the *hypothesis test* are left to sensemaking/innovation/critique) · Purpose-loss (no) · Self-coupling (no).
- `items_with_mtime`: 16 (code) · `items_without_mtime`: 8 (the Region C/D design options)
- **Self-assessment: PROCEED** — the design is grounded as "fill in the runtime for an already-seeded schema": the upload flow + the operator review queue + the manual-extraction write-path (driven by `extraction_capabilities`) + the trust floor, reusing the blob layer (generalized) + the gateway + the S3 cockpit. The 5 decisions are surfaced (3 largely pre-answered by the seed; #1 storage + #2 cockpit + #5 floor are the live forks). Next: Sensemaking.
