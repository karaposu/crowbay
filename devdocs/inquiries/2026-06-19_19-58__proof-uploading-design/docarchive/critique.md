# Critique — Proof Uploading Design

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_19-58__proof-uploading-design/_branch.md` (consume ALL priors: surfacing.md, sensemaking.md, decomposition.md, innovation.md). **Candidates:** E1 (the 5-piece runtime: BLOB/UPLOAD/REVIEW-QUEUE/EXTRACT-FORM/FLOOR over the seeded schema) · E2 (extract-then-delete / data-minimization — the transient extraction pipe) · E3 (transient storage, not a durable blob layer) · E4 (the PII floor shrinks to near-zero) · E5 (thin operator-verify ships before the full S3 cockpit) · E6 (the EXTRACT-FORM fields ARE attributes.py FIELD_* constants → mismatch impossible) · E7 (consent/ToS gate at upload). **Critique focus:** E2/E3 (is transient storage safe+sufficient — does deleting too fast lose audit/fraud/dispute evidence? the dispute-window?) + E5 (thin operator-verify before S3 — viable or forks the cockpit?). Ground against real code.

---

## Phase 0 — Dimension Construction

### External-anchor checks (confirmed in-context from this session's reads)

| Claim (candidate) | Anchor | Result |
|---|---|---|
| `blobstore.delete` (the erasure primitive) exists | `services/blobstore.py:41` | **CONFIRMED** |
| matching's field_name constants exist | `attributes.py` — `FIELD_COUNTRY="location_country"`, `FIELD_CITY="location_city"`, `FIELD_BIRTH_DATE="birth_date"`, `FIELD_GENDER="gender"` | **CONFIRMED** (E6 grounded) |
| "mismatched names fail silently" | `matching.py` docstring ("Mismatched names fail silently, so both sides must import from here") | **CONFIRMED** (the silent-mismatch risk is real) |
| **retention is schema-supported** | `UserProof` has `expires_at` + `processed_at` + `status` + `extracted_data` (`verification.py:89-110`); `UserVerification`/`VerificationData` also carry expiry | **CONFIRMED — the schema already models a retention window (expires_at) + the delete primitive exists** |
| the R4 transient-file pattern (gateway delivers, deletes its copy) | this session's R4 work | **CONFIRMED (but: the gateway file is a DELIVERY cache, not durable storage)** |

→ Mechanism-independence: **VALIDATED**.

### Dimensions (weighted by purpose-fitness)

| # | Dimension | Weight | What it asks |
|---|---|---|---|
| D1 | **Correctness / Fit** | CRITICAL | does the runtime work over the seeded schema + reuse infra (blob/gateway/cockpit)? |
| D2 | **Compliance / Legal-soundness** (project-risk) | CRITICAL | is the KYC/PII handling legally sound? (the **GDPR-minimization vs AML-retention** tension — the crux of E2/E3/E4) |
| D3 | **Empirical-grounding** (external anchor) | CRITICAL | are the code claims true? (blobstore.delete, FIELD_*, UserProof.expires_at, the gateway-is-a-cache fact) |
| D4 | **Right-sizing** (project-risk) | HIGH | not over-built AND not over-rotated (the db-access over-engineering lesson cuts both ways) |
| D5 | **Robustness** | HIGH | survives disputes / fraud-investigation / operator-error (the delete-too-fast risk) |
| D6 | **Actionability / buildability** | HIGH | buildable for the MVP, reuse-first |
| D7 | **Dependency-fit** | HIGH | the S3-gate handled without a fork (E5) |

*Project-risk axes (D2 compliance, D4 right-sizing) + external-anchor (D3, exercised) present → dimension space spans the failure space. No Synthesis Trigger declared, so the formal Frame-premise test trigger isn't met; innovation's Inherited Frame Audit already challenged the inherited "store-and-protect" frame.*

---

## Phase 1 — Fitness Landscape

- **Viable:** the runtime over the seeded schema + reuse infra + data-minimization-as-direction + the field_name-impossibility + consent (E1, E6, E7, and E2's *direction*).
- **Dead:** store-IDs-forever (PII liability); free-typed field_names (silent matching failure).
- **Boundary:** **E2/E3/E4** — the data-minimization *direction* is right, but the *aggressive "delete fast / store nothing / near-zero floor"* form over-rotates against the AML-retention counter-pressure and the gateway-is-not-storage fact. **E5** — ship-before-S3 is right for storage+upload, but the *forked review UI* form risks duplicating the cockpit.
- **Unexplored:** the actual legal retention obligation for Crowdjump's jurisdiction(s) — a legal determination, out of engineering scope (→ a research frontier).

---

## Phase 2 — Adversarial Evaluation

### E2 / E3 — extract-then-delete / transient storage — **the focus**
**Prosecution (D2 compliance + D5 robustness, decisive):** the innovation over-rotated. Two hard problems with "delete fast / store nothing":
1. **AML/KYC retention is the OPPOSITE of GDPR-minimization.** Identity-verification for paid work often triggers **record-retention obligations (frequently years)** — deleting the proof immediately could *violate* KYC/AML law, the inverse of the data-minimization argument the innovation leaned on. So "store zero IDs" is not a free engineering choice — it collides with a legal retention duty. (Crowdjump isn't a bank, but this is **jurisdiction-dependent and a legal question, not an engineering default.**)
2. **The gateway file is a DELIVERY CACHE, not storage (anchor).** E3's "maybe just the gateway's ephemeral file, no durable blob layer" fails the moment you retain for *any* window (even a dispute/QA window): the gateway deletes its files on its own schedule. For a manual, error-prone extraction, you need the proof retrievable for **re-review/QA** (operator A typos → operator B re-checks) and **disputes/fraud** — which the gateway-cache can't guarantee.

**Defense:** the innovation said delete-after-extract **+ a short dispute window** (not instant); data-minimization IS the correct *direction* + industry-standard KYC + the `delete` primitive exists; `UserProof.expires_at` shows the schema already models a retention window.

**Collision → REFINE (the load-bearing correction).** The data-minimization **direction survives**, but the aggressive form is corrected:
- **Storage (E3): you DO need the durable, encryptable blob layer** (sensemaking's answer) — store the proof **encrypted, durably, for a bounded retention window**, then `blobstore.delete`. NOT the transient gateway file; NOT store-forever. The blob layer + its `delete` + `UserProof.expires_at` is *exactly* the right mechanism.
- **Retention timing (E2): the delete-window is a POLICY parameter set by a LEGAL determination, not an engineering "delete fast" default.** The design makes it configurable (the schema already has `expires_at`), with a safe default (encrypt-at-rest + retain-for-a-window + then-delete), and flags the **GDPR-vs-AML retention period as a real OPEN** the user/legal must resolve.

### E4 — the PII floor shrinks to near-zero — **focus**
**Prosecution:** "near-zero" is wrong. Even with minimization you still need: encryption-at-rest (for the retention window), consent (E7), operator-access scoping, a retention/deletion policy, AND possibly AML retention. The floor shrinks *relative to store-forever* but does NOT vanish.
**Defense:** minimization genuinely removes the heaviest part (indefinite ID storage), so the floor is lighter.
**Collision → REFINE.** The floor is **lighter, NOT near-zero — and it stays a GATE** (sensemaking was right). The floor = encryption-for-the-window + consent + operator-access + a retention/deletion policy + the legal-retention determination. E4's "near-zero" over-claims; corrected to "lighter, still a gate."

### E5 — thin operator-verify before S3 — **focus**
**Prosecution (D7 dependency-fit + D4 right-sizing):** a thin **forked review UI** before the cockpit risks duplicating S3 — build a throwaway verify UI, then rebuild it in the cockpit. That contradicts the whole **one-cockpit unification** (sensemaking's win) and wastes work.
**Defense:** it unblocks storage+upload (P1/P2) from the S3 dependency (decomposition confirmed P1/P2 are S3-independent).
**Collision → REFINE.** Split P4: build the **extraction-WRITE service NOW** (a function: given the proof + the typed attributes, write `VerificationData` + flip `UserVerification` + usage + history) — callable via a thin operator endpoint/CLI; the **review UI (queue + form) lands WITH S3, reusing that same service.** So storage + upload + the write-service ship now (no fork); only the *UI* is S3-gated. This unblocks Proof Uploading **without** forking the cockpit — the write logic is built once.

### E6 — field_name = FIELD_* constants
**Prosecution:** none material. **Defense + anchor:** `attributes.py`'s FIELD_* constants exist + the "fails silently" warning is real → importing them makes mismatch impossible. **SURVIVE (strong).**

### E7 — consent/ToS gate at upload
**Prosecution:** none material (legal must for KYC). **SURVIVE.**

### E1 — the 5-piece runtime
**Prosecution:** inherits E2/E3/E4's over-rotation in the storage/floor pieces. **Defense + collision:** the spine (BLOB→UPLOAD→QUEUE→FORM + FLOOR) is sound and grounded; apply the storage/floor corrections. **SURVIVE** with P1 (durable-encryptable-blob-with-retention-delete) and P5 (lighter-but-real floor) updated, and P4 split (write-service now / UI with S3).

---

## Phase 3.5 — Assembly Check

The survivors assemble into the corrected design:

> **Proof Uploading is a data-MINIMIZATION extraction pipe — but minimization means "retain encrypted for a bounded, legally-determined window, then delete," NOT "store nothing."** Flow: user consents (E7) + uploads ID+selfie → bytes stored **durably + encrypted** in the blob layer (reusing the gateway for selfie_video delivery) → a `UserProof` (with `expires_at`) → the operator extracts via the guided form whose **fields ARE `attributes.py`'s FIELD_* constants** (E6, mismatch impossible) → the **extraction-WRITE service** writes `VerificationData` + flips `UserVerification` + usage + history → **the raw proof is deleted at the retention window** (`blobstore.delete`). **Ship now (S3-independent):** the blob layer + upload + the write-service (via a thin operator endpoint). **Ship with S3:** the review UI (queue + form), reusing the write-service. **The PII floor stays a GATE** (encryption + consent + access + retention policy), lighter than store-forever. **The retention period is a LEGAL determination (GDPR-minimization vs AML-retention) — a real OPEN.**

**Assembly SURVIVES** — it keeps the innovation's valid core (minimization, the delete primitive, the AI-forward pipe, the field_name fix, ship-before-S3) while correcting the over-rotation (durable-encrypted-with-retention, not transient-delete-fast; floor stays a gate; write-service-not-forked-UI).

---

## Phase 3 — Verdicts (summary)

| Candidate | Verdict | Constructive output |
|---|---|---|
| **E1** the 5-piece runtime | **SURVIVE** | apply the storage/floor corrections; split P4 (write-service now / UI with S3) |
| **E2** extract-then-delete | **REFINE** | direction RIGHT (minimize), but **retention timing is a LEGAL/policy parameter, not a delete-fast default**; configurable via `expires_at`; GDPR-vs-AML is a real OPEN |
| **E3** transient storage | **REFINE (partial-KILL of "no durable layer")** | you DO need the **durable encryptable blob layer** + delete-after-window; NOT the gateway cache (it's delivery, not storage) |
| **E4** floor → near-zero | **REFINE** | floor is **lighter, NOT near-zero, and stays a GATE** (encryption + consent + access + retention) |
| **E5** thin verify before S3 | **REFINE** | split P4: **build the extraction-WRITE service now** (thin operator endpoint); the **review UI lands with S3** reusing it — no fork |
| **E6** field_name = FIELD_* | **SURVIVE (strong)** | import the constants; mismatch impossible (anchor-confirmed) |
| **E7** consent gate | **SURVIVE** | legal must for KYC |

---

## Phase 4 — Coverage + Convergence + Telemetry

**Coverage map:** 7 candidates evaluated; the focus candidates (E2/E3 + E5) given multi-axis prosecution (compliance / robustness / dependency-fit) + external-anchor checks; the GDPR-vs-AML tension surfaced (D2).

**Signal: TERMINATE with ranked survivors** (the candidates were 5-test-cycled at Innovation; Critique corrects the over-rotation rather than overturning).

**Ranked survivors:**
1. **The Assembly** (minimization = retain-encrypted-for-a-window-then-delete; ship blob+upload+write-service now, UI with S3; floor stays a gate; field_name impossible) — the deliverable.
2. **E6** (field_name impossibility — strong, anchor-confirmed) · **E7** (consent) · **E2-direction** (minimize).
3. **E1** (the runtime, corrected) · **E3/E4/E5** (REFINEd as above).

**Convergence Telemetry:**
- **Dimension coverage:** COMPLETE — default + project-risk (D2 compliance, D4 right-sizing) + external-anchor (D3, exercised).
- **Adversarial strength:** **STRONG** — substantive corrections (the GDPR-vs-AML retention finding; the gateway-is-not-storage catch reverting E3; the floor-stays-a-gate; the write-service-not-forked-UI split); not a rubber-stamp; the core direction survived, so not nitpicking.
- **Landscape stability:** **STABLE** — corrects-and-sharpens Innovation; the data-minimization direction holds, the aggressive form is reined in.
- **Clean SURVIVE exists:** **YES** — E6, E7, and the Assembly survive with no critical-dimension caveats.
- **Mechanism-independence:** **VALIDATED** (anchors: blobstore.delete, FIELD_* constants, UserProof.expires_at, the gateway-cache fact).
- **Failure modes observed:** **none** — not Rubber-Stamping (real REFINEs reverting over-rotation), not Nitpicking (the direction + 3 candidates survive clean), not Wrong-Dimensions/Axis-Absence (compliance + external-anchor axes present and decisive), not External-Grounding-Absence (anchors checked).

**Output: PROCEED.** The design is a data-minimization extraction pipe — corrected: **retain encrypted for a bounded, legally-determined window, then delete** (NOT store-nothing); the **durable encryptable blob layer** is the right tool (not the gateway cache); the **PII floor stays a gate** (lighter, not near-zero); **ship blob+upload+the write-service before S3, the review UI with S3** (no fork); field_name mismatch made impossible (E6); consent at upload (E7). The **GDPR-vs-AML retention period is a real OPEN** for the user/legal.
