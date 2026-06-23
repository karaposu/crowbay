# Critique — operator verification workflow + UX

## User Input

```text
devdocs/inquiries/2026-06-23_05-32__operator-verification-workflow-ux/_branch.md
Consume ALL priors. Evaluate the load-bearing claims grounded in the CONFIRMED code + the
solo-founder + PROOF_UPLOAD_ENABLED=False reality. Especially: (1) M3 proof-centric batching vs
the user's card sketch; (2) the assembly claim (component+policy, mostly-built); (3) the
access-scoping correction; (4) the TIMING — is the extraction UX premature with uploads stubbed?
(5) flag-as-escalation; (6) the derived task-bond's fuzzy mapping. Re-test the Synthesis-Trigger
priors. (Full confirmed code facts in the skill invocation.)
```

---

## (a) Dimensions + Weights

| Dim | What it asks | Weight | Source |
|---|---|---|---|
| **D1 Grounding** | Does the claim match the confirmed code (verify_user/reject/crypto/matching/recording_for)? | **CRITICAL** | the design rests on canonical code |
| **D2 User-fidelity** | Does it honor the user's detailed UX sketch + their "see proofs in users" ask? | **CRITICAL** | the user gave a specific design to honor |
| **D3 Consolidation-fidelity** (frame-premise) | Does it REFINE (not refute) the inherited priors correctly? | **CRITICAL** | the Synthesis Trigger |
| **D4 Timing / right-sizedness** | Is it premature given PROOF_UPLOAD_ENABLED=False (no proof data yet)? | HIGH | the determine-the-shape vs build line |
| **D5 Privacy-safety** (project-risk) | Is KYC byte access gated + audited + encrypted-at-rest? | **CRITICAL** | KYC PII; the data-minimization principle |
| **D6 Honesty** | Honest cost-shape, fuzzy-bond bounds, activation trigger? | HIGH | the negative spec |

**Frame-premise test (fires — corrects an inherited commitment):**
- **P-a: metadata-only was right for its scope (browse).** What-if-wrong: if the operator IS a casual browser, the correction would be a privacy regression. **Survives** — the operator-extractor is a distinct reader doing a distinct job (`verify_user`); the correction ADDS a gated+audited byte-reader, leaving the browse metadata-only. Refines, not refutes.
- **P-b: byte-access ≠ at-rest storage.** What-if-wrong: if serving decrypted bytes meant storing them decrypted, the encryption commitment breaks. **Survives** — `crypto.decrypt` on serve; `UserProofBlob` stays ciphertext at rest (decrypt-on-serve, mirroring the auth+stream of `recording_for`).
- **P-c: the operation has a referent.** What-if-wrong: if no proofs are uploaded, the extraction UX acts on nothing. **FAILS the naive form** — `PROOF_UPLOAD_ENABLED=False`; there is no uploaded-proof data. → drives C4 (the activation trigger). The design survives as *determine-the-shape*; the *build* is gated.

**External-anchor status: VALIDATED** — verdicts cite `verify_user`, the reject path, `crypto`/`blobstore`, `matching` + `PROOF_UPLOAD_ENABLED`, the `UserProof.status` enum.

---

## (b) Fitness Landscape

- **Viable region** (high D1/D3/D5): the grain model, the evidence-ruling primitive, the access-scoping-as-two-readers, save/reject reuse, the decrypt-on-serve byte path — all grounded.
- **Boundary region** (strong core, specific refinement): **M3** (the editor must handle single-key AND multi-key, honoring the user's example as the simple case) and **the timing** (correct as design; the build is gated on uploads). Both REFINE, not KILL.
- **Dead region**: empty — no load-bearing claim fails a critical dimension outright. (The naive "build the extraction screen now, show everyone the proofs, store a task-bond" the loop refuted would land here on D4/D5/D3.)
- **Unexplored**: the AI-extraction phase (flag→human) — correctly deferred (RESEARCH-FRONTIER); the niche verification-type definition path (O-2) — outside core.

## (c) Candidate Verdicts (adversarial)

### C1 — M3 proof-centric batching (the RE-TEST TRIGGER vs the user's card sketch)
- **Prosecution:** M3 contradicts the user's *explicit* sketch — "the editor shows the key 'is_married:' and value part is empty" — ONE key. Batching all of a proof's attributes changes the screen the user drew.
- **Defense:** "is_married" comes from a **single-attribute proof** (a marriage certificate → one key) — that IS the user's example, and M3 renders it as one key. An **id photo** yields birth_date+gender+country (multi-key). `verify_user` takes a **dict** — batching is free. The per-verification CARDS (navigation) are untouched; only the editor generalizes from "the verification's key" to "the key(s) the *selected proof* can fill."
- **Collision:** M3 is a **refinement, not a contradiction** — the user's single-key is the special case of a single-attribute proof; the multi-key case (an id) is the generalization the user didn't draw but `verify_user` already supports. The card model is preserved.
- **Verdict: SURVIVE (refined)** (D2). **Constructive:** state the editor as *"shows the attribute key(s) the **selected proof** can fill — one in the simple case (a marriage cert → `is_married`, exactly the user's sketch), several for a multi-attribute proof (an id → birth_date + gender + country); save batches them through `verify_user`'s dict."* This honors the sketch AND removes the re-watch waste.

### C2 — The assembly claim (component + policy, "mostly-built")
- **Prosecution:** "mostly-built actions" optimism-biases the estimate — the byte-serving + projection + flag + audit + the 2-pane component are *real* new work (the UX is the bulk); and "reusable for task-verdict" may over-claim (key/value form vs 2-button verdict differ).
- **Defense:** It's a cost-SHAPE claim scoped to the ACTIONS: save (`verify_user`) + reject are built; the new work is localized. The component reuse is genuine — the shared shell (auth'd-bytes→blob→media-pane + action-pane + next) is identical; the action-pane fields + submit-fn are clean params. Byte-serving = `recording_for`'s auth+stream PATTERN + an added `crypto.decrypt`.
- **Collision:** The prosecution lands a precision: "mostly-built" is honest about the *actions* but must NOT imply the whole feature is cheap — the byte-serving (pattern + decrypt), the projection, flag, the audit, and the 2-pane component are the real build (the UX is the bulk). The task-verdict reuse SURVIVES (the shell is genuinely shared).
- **Verdict: SURVIVE (sharpened)** (D6). **Constructive:** scope the claim — *"the ACTIONS are mostly built (save/reject); the genuinely-new work is the byte-serving (recording_for pattern + an added decrypt), the projection, the flag action, the proof-view audit, and the 2-pane component — the UX is the bulk."* Byte-serving is `recording_for` **+ decrypt**, not identical.

### C3 — The access-scoping correction
- **Prosecution:** (a) does it refine the metadata-only finding or refute it? (b) the user said "in dashboard, USERS, see all proofs" — does a *gated extraction section* honor that? (c) is the browse/extract gate over-architecting for a SOLO founder who holds all caps (a no-op now)?
- **Defense:** (a) Refines — two readers (browse=metadata / extract=bytes); the metadata-only stance holds for the browse. (b) The founder IS the operator with `extract_attribute`, so they SEE the proofs in the user-detail extraction section — honors "see proofs in users." (c) The gate is a no-op at solo scale but correct forward-design (a future moderator-without-extract, or the AI phase); the AUDIT is the load-bearing safety, needed even solo.
- **Collision:** The gate-as-no-op-now is real but cheap (reuses the built capability layer) and correct-later. The genuinely-now-essential part is the AUDIT (any KYC byte view logged, even solo) — that's the part that earns its keep immediately; the capability granularity (`view_kyc_proof`) is a graduation.
- **Verdict: SURVIVE (right-sized)** (D5). **Constructive:** the **audit is the now-essential part** (KYC byte access logged); the gate reuses `extract_attribute` (a no-op for the all-caps founder now, correct when staff differentiate); **defer `view_kyc_proof`** (O-4). Don't over-invest in capability granularity at solo scale.

### C4 — Timing / right-sizedness (PROOF_UPLOAD_ENABLED=False) — *the sharpest prosecution*
- **Prosecution:** Uploads are STUBBED (`PROOF_UPLOAD_ENABLED=False`) — there is NO uploaded-proof data. Building the extraction UX is PREMATURE (an empty queue), exactly like the deferred disputes in the prior inquiry: no referent.
- **Defense:** This is determine-the-DESIGN (the user said "lets discuss"), not build-now. The design is correct; ACTIVATION is gated on the upload path landing + real proofs. The user's "for starters we will be doing it" signals they intend to enable uploads + extract soon.
- **Collision:** The prosecution lands a REAL, load-bearing caveat: the extraction UX is the **LAST link** in a chain — enable uploads (`PROOF_UPLOAD_ENABLED` + the upload component) → users upload proofs → *then* the operator has work. There's a **mismatch between the user's mental model** (proofs are coming in) **and the code** (uploads off). The extraction operation **cannot precede the upload path**. So the design SURVIVES as determine-the-shape; the BUILD is gated.
- **Verdict: SURVIVE (as design) + REFINE the deliverable** (D4). **Constructive — the ACTIVATION TRIGGER (must be stated):** *the design is ready; building it is gated on (1) the upload path landing (`PROOF_UPLOAD_ENABLED` + the verification upload component) and (2) real uploaded proofs existing. The extraction UX is the last link after uploads — building it before uploads are on yields an empty queue.* Flag the user's mental-model/code mismatch honestly.

### C5 — Flag-as-escalation
- **Prosecution:** "Design flag for the AI phase" is speculative over-design — build the hold you need now, not a primitive for a future that may shift.
- **Defense:** The now-build IS minimal (a `flagged` status + reason + sub-queue); NAMING it as the escalation channel costs nothing, and the AI-takeover is a STATED roadmap fact ("AI will take over"). Naming-without-building avoids a parallel AI-flag mechanism later.
- **Collision:** Minimal now + free naming + grounded in the stated roadmap. No over-build.
- **Verdict: SURVIVE** (D6). **Constructive:** build minimal (`UserProof.status='flagged'` + reason + a flagged sub-queue); NAME it the escalation channel; AI-flagging is RESEARCH-FRONTIER (don't build now).

### C6 — The derived task-bond + the fuzzy mapping
- **Prosecution:** the filter→attribute→verification map is indirect, and ADVANCED filters are DEFERRED (`matching.WARN_ADVANCED`) — so "task #N requires this verification" can be UNRELIABLE/unmappable.
- **Defense:** Deriving is right (single-source-of-truth; a stored edge would drift). The bond is best-effort MOTIVATIONAL CONTEXT (why extract this), not a hard guarantee. Basic filters (canonical attributes — birth_date→age, country→location) map cleanly; advanced/fuzzy cases are flagged.
- **Collision:** The bond SURVIVES as soft context but the claim must be BOUNDED: show the bond only for the MAPPABLE (basic-filter) cases; advanced/unmappable filters → no bond shown (not a false "no task needs this").
- **Verdict: SURVIVE (bounded)** (D1/D6). **Constructive:** the bond is **soft motivational context for basic-filter cases**; advanced filters are deferred (`matching`), so omit the bond where unmappable rather than over-claim. Not a precise requirement guarantee.

### Synthesis-Trigger re-test (D3)
- **metadata-only stance** refined (not refuted): browse vs extract are two readers ✓ (P-a).
- **save/flag/reject** land on `verify_user` + reject + the schema; flag is the one genuinely-new action ✓ (C5/C2).
- **derived task-bond** consolidates `Task.filters` (no stored edge) ✓ — bounded by the fuzzy map (C6).
- **byte-access vs at-rest encryption** confirmed distinct (decrypt-on-serve) ✓ (P-b).

---

## (d) Coverage Map

| Dimension | C1 | C2 | C3 | C4 | C5 | C6 |
|---|---|---|---|---|---|---|
| D1 Grounding | ✓ | ✓(+decrypt) | ✓ | ✓ | ✓ | ✓(bounded) |
| D2 User-fidelity | →REFINE | ✓ | ✓ | ✓ | ✓ | ✓ |
| D3 Consolidation | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D4 Timing | n/a | caveat | n/a | →REFINE | ✓ | n/a |
| D5 Privacy | n/a | n/a | ✓(audit-now) | n/a | n/a | n/a |
| D6 Honesty | ✓ | →sharpen | ✓ | →REFINE | ✓ | →bound |

All 6 load-bearing claims tested against all critical dimensions. Frame-premise fired (3 premises; 2 survive, 1 [referent] drives C4). No dimension produced only-noise.

## (e) Signal + Convergence Telemetry

- **Verdicts:** 6 SURVIVE (all), of which **2 carry load-bearing REFINEs** (C1 editor single-/multi-key; C4 the activation trigger) + 3 sharpenings (C2 cost-scope, C3 audit-now/gate-later, C6 bond-bounded). **0 KILL.**
- **Dimension coverage:** 6 dims, all critical (D1/D2/D3/D5) tested + external-anchor cited. Frame-premise fired (3 premises).
- **Adversarial strength: STRONG** — every claim faced a real prosecution; C1 (contradiction-or-refinement) and C4 (premature-or-design) landed corrections that change the finding.
- **Landscape stability: STABLE** — the SV6 design survives intact; the REFINEs are precision-adds (the editor's key-grain; the activation gate), not structural changes.
- **Clean SURVIVE exists:** YES (C2 assembly, C3 access-scoping, C5 flag — no critical-dimension caveat beyond the noted sharpenings).
- **Mechanism-independence: VALIDATED** (cites `verify_user`/reject/`crypto`/`matching`/`PROOF_UPLOAD_ENABLED`/the status enum).
- **Failure modes observed:** none (no wrong-dimensions — dims from the design + the user's UX + the privacy risk; no rubber-stamp/nitpick — balanced verdicts with 2 real REFINEs; no external-grounding-absence — code cited; no self-reference).

**Signal: PROCEED / TERMINATE** — convergence reached (clean SURVIVEs; stable landscape; sufficient coverage). The **constructive corrections the finding (CONCLUDE) must fold in**:
1. **The editor shows the key(s) the *selected proof* yields** — single-key (the user's `is_married` sketch) is the simple case; batch for multi-attribute proofs (an id) via `verify_user`'s dict.
2. **The ACTIVATION TRIGGER** — the design is ready; building it is gated on the **upload path landing** (`PROOF_UPLOAD_ENABLED` + the verification upload component) + real uploaded proofs. The extraction UX is the last link after uploads; flag the user's mental-model/code mismatch.
3. **"Mostly-built" scoped to the ACTIONS** — the byte-serving (`recording_for` pattern + decrypt), projection, flag, audit, and the 2-pane component are the real build (the UX is the bulk).
4. **The AUDIT is the now-essential privacy part** — KYC byte access logged even solo; the gate reuses `extract_attribute` (no-op-now-correct-later); defer `view_kyc_proof`.
5. **The bond is soft context for basic-filter cases** — omit where unmappable (advanced filters deferred); not a precise requirement guarantee.
