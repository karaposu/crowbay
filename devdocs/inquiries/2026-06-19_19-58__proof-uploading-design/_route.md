# Route Index — Proof Uploading: Onward Route-Field

> Persistent concept-map (routelister-owned). Within-concept identities + depth-signals + timestamps only. No process/control-flow state.

## Goal anchor
build the Proof Uploading component — a DATA-MINIMIZATION extraction pipe over the seeded schema: consent + upload ID+selfie → durable+encrypted blob → operator extracts (fields = attributes.py FIELD_*) via the write-service → VerificationData → delete the raw proof at a retention window. Ship blob+upload+write-service BEFORE S3; the review UI lands WITH S3. The PII floor stays a GATE. OPEN: the GDPR-vs-AML retention period (legal).

## Identity Set

| identity | route | grain | kind | engagement | Priority | own-depth | depth-signal | first-seen | last-touched |
|---|---|---|---|---|---|---|---|---|---|
| durable-encryptable-blob-layer | R1 | project | teleological | DEVELOP | HIGH | none | ships before S3; extend blobstore durable+encrypted (NOT gateway cache, NOT file_path); blobstore.delete + UserProof.expires_at = retention; keep LIGHT | 2026-06-19_20-16 | 2026-06-19_20-16 |
| upload-flow | R2 | project | teleological | DEVELOP | HIGH | the R4 proof-capture work | ships before S3; bot + gateway (selfie_video >20MB), app-level; consent gate FIRST; validate vs seeded ProofTypes | 2026-06-19_20-16 | 2026-06-19_20-16 |
| extraction-write-service | R3 | project | teleological | DEVELOP | HIGH | none | ships before S3 (the no-fork split); fields ARE attributes.py FIELD_* (mismatch impossible); writes VerificationData+UserVerification+usage+history; cockpit UI reuses it | 2026-06-19_20-16 | 2026-06-19_20-16 |
| cockpit-review-ui | R4 | project | teleological | DEVELOP | MED | `2026-06-19_13-19__launchable-mvp-next-10-steps` S3 | the ONLY S3-gated piece; a 2nd queue + guided form; calls R3 | 2026-06-19_20-16 | 2026-06-19_20-16 |
| pii-kyc-floor | R5 | project | epistemic | CONSOLIDATE | HIGH | none | gates real IDs; consent + encryption-at-rest + retention-delete + operator-access; LIGHTER but stays a GATE (critique E4) | 2026-06-19_20-16 | 2026-06-19_20-16 |
| retention-period-legal-determination | R6 | project | epistemic | PURSUE-SEED | HIGH | none | the OPEN [USER/legal]; GDPR-minimization vs AML-retention; sets the expires_at default; gates real IDs | 2026-06-19_20-16 | 2026-06-19_20-16 |
| re-verification-expiry-flow | R7 | project | teleological | INVESTIGATE-FRONTIER | LOW | none | post-MVP; UserVerification expiry (location 365d/identity 730d) → re-upload; schema anticipates it | 2026-06-19_20-16 | 2026-06-19_20-16 |
| ai-extraction-graduation | R8 | project | teleological | INVESTIGATE-FRONTIER | LOW | none | post-MVP; AI fills extracted_data, operator confirms; delete-after pipe holds; R3 is the seam | 2026-06-19_20-16 | 2026-06-19_20-16 |

## Excluded (carried, not dropped)
| candidate | reason | re-entry condition |
|---|---|---|
| re-plumb email/phone into the pipeline | design leaves them as-is (verify into User, work); MQ4 exclusion | a unified verification surface is later wanted |

## Individuation history
- 2026-06-19_20-16 (fresh): 8 identities individuated from the inquiry's 6 discipline outputs + _branch.md. Lean-to-split applied: R3 (write-service) kept separate from R4 (review-UI) — the critique's no-fork split (write logic ships before S3, the UI mounts on S3); R5 (floor) kept separate from R6 (legal-determination) — one is engineering, the other is a legal call. The field_name-FIELD_* binding folded INTO R3 (how-to-build, not a distinct direction). 1 candidate excluded.

## Invocation log
- 2026-06-19_20-16 · mode: root/project-space (breadth) · entry: fresh · 8 identities · 5 high-priority · convergence: reached · self-assessment: PROCEED
