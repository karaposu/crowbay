# Critique — niche verification-type definition path

## User Input

`_branch.md` + CONSUME all priors (surfacing/sensemaking/decomposition/innovation). STRUCTURAL + PROCESS — evaluate the load-bearing claims of the niche-verification frontier-INVESTIGATION, grounded in confirmed code + solo-founder + PROOF_UPLOAD_ENABLED=False. INVESTIGATE-FRONTIER: judge the DIAGNOSIS's honesty + the right-sizing, not a build. Settled inputs: the schema / data-minimization / SV6. Render SURVIVE/REFINE/KILL per claim; adjudicate Innovation's S6 RE-TEST TRIGGER ("build the sensor now") against SV6's "build nothing now"; re-test the inherited commitments. (Confirmed code facts + the 6 claims supplied in full.)

---

## (a) Dimensions + Weights

Extracted from sensemaking SV6 + the project's documented risk axis (the prior inquiry's prematurity lesson). The candidates are CLAIMS in a diagnosis, so dimensions judge diagnostic honesty + right-sizing, not buildability.

| # | Dimension | Asks | Weight | Success criterion |
|---|---|---|---|---|
| D1 | **Diagnostic accuracy** | Does the claim correctly describe the code reality? | **CRITICAL** | Cited to actual code; no mischaracterization |
| D2 | **Coherence-with-code** | Does it fit verify_user/matching/the schema without breaking settled priors? | **CRITICAL** | Consistent with the confirmed mechanisms |
| D3 | **Right-sizedness (phase-fit)** | Correctly scoped to PROOF_UPLOAD_ENABLED=False / solo-founder / pre-launch? | **CRITICAL** (project risk axis) | Builds nothing ahead of a referent; the do-nothing baseline is honored |
| D4 | **Honesty / non-evasion** | Commits to enough to be useful WITHOUT over-claiming or hiding behind "it's an investigation"? | HIGH | Load-bearing facts landed; open choices honestly preserved, not evaded |
| D5 | **Robustness-of-the-bypass** | Does require-by-vid survive hidden-coupling scrutiny (the R6 bond, basic_filters collision)? | HIGH | Residual couplings named, not hidden |
| D6 | **Elegance / not-over-engineered** | Simplest sufficient mechanism, or over-built for a solo-founder 4-tuple? | MEDIUM | The minimal cut is identified; data-driving isn't a now-build |

**Frame-premise test (required — candidate-space rests on inherited SV6/operator-finding commitments).** Named load-bearing premises + what-if-wrong prosecutions (run independently of the candidates):
- **FP-1 "the wall is matching-side" (the asymmetry).** If-wrong: the extraction-write also needs significant change → the niche path isn't "mostly built" → the whole right-sizing shifts. Evidence-that-would-surface-it: `verify_user`'s hardcoded `identity_confirmed`→`_BASIC_IDENTITY` branch. *Found (S3) — a SMALL gap, not significant. Tested in Claim 1.*
- **FP-2 "credentials are the common/clean niche; presence generalizes."** If-wrong: real demand is mostly VALUE-shaped → the thin chain is the rare case, the thick chain is the real need → inverts the right-sizing. Evidence: no real demand data (the log would reveal it). *Tested in Claims 3 + 5.*
- **FP-3 "no demand referent → defer."** If-wrong: niche filtering IS the product moat → deferring it defers the product. *Tested in Claim 5.*

**External-anchor dimension (D1/D2):** the claims are about code; the canonical anchor is the actual source. Verdicts cite `verify_user`/`parse_filters`/`KNOWN_FIELDS`/`basic_identity` verbatim-in-behavior → external-anchor satisfied (not quarantined).

---

## (b) Fitness Landscape

- **VIABLE** (code-accurate + phase-fit + honest): the diagnosis claims that land a code fact AND defer the build (the asymmetry-as-refined, the credential precedent, the right-sized investigation, the deliverable-shape).
- **BOUNDARY** (accurate but over-claims slightly → REFINE): the bypass's "simplicity" (residual bond-coupling); the SoT's "structural" severity (latent, not active).
- **DEAD** (mischaracterizes code OR builds ahead of referent OR evades): building anything-with-a-UI now (the prematurity zone) — where Innovation's S6 "build the sensor" partly drifts.
- **UNEXPLORED** (correctly out of scope): the value-niche's concrete mechanism (deferred frontier); the AI-extraction phase.

---

## (c) Candidate Verdicts (prosecution → defense → collision)

### Claim 1 — THE ASYMMETRY (the wall is matching-side, not extraction-side)
- **Prosecution:** `verify_user` hardcodes `if identity_confirmed: ... _BASIC_IDENTITY` — a generic keyless-attestation grant for an ARBITRARY credential is NOT in the code. So "the wall is purely matching-side" is false; the extraction-write needs a change.
- **Defense:** the change is SMALL (generalize one existing branch into "attest verification V") and the VALUE-write is already KIND-agnostic (the dict). The asymmetry's load-bearing content — *the operator extraction WORKFLOW/UX is done; you don't rebuild it* — holds; the grant-tweak is plumbing, not UX.
- **Collision:** the gap is real, small, and on the grant-plumbing (not the extraction UX). **Verdict: SURVIVE-as-refined** (D1✓ D2✓ D3✓). The headline "the wall is matching-side" stands WITH a named exception: *the one extraction-side touch is a small generic-attestation-grant generalizing `basic_identity`'s hardcoded branch.* (Innovation's S3 already folded this in; Critique confirms the refinement is load-bearing and correct — FP-1 survives its what-if-wrong.)

### Claim 2 — THE require-by-verification-id BYPASS (the sharpest new claim)
- **Prosecution (hidden coupling — D5):** (a) the R6 `constrained_fields` bond is 4-demographic-bound — even if matching bypasses `KNOWN_FIELDS`, the DASHBOARD bond ("required by tasks") stays blind to a niche requirement unless it learns the verification → it's *bypass-the-matcher-but-still-touch-the-bond*. (b) Does require-by-vid COLLIDE with `basic_filters` (two ways to express "verified for X")? (c) Is a `UserVerification` JOIN genuinely simpler, given matching already JOINs `VerificationData`?
- **Defense:** (a) the bond-touch is REAL but ACCOUNTED — decomposition's H-4 + Innovation's S1 both name "teach `constrained_fields` the verification" as one of the ~4 new-work items; it's not hidden. (b) no collision — require-by-vid is the GENERAL form; demographic `basic_filters` are the value-SPECIALIZATION (presence + a value predicate). (c) the JOIN is simpler: NO value-parse, NO range-eval, NO field-threading — just `EXISTS(UserVerification)`.
- **Collision:** the bypass is REAL for the matcher's value-threading but is NOT zero-touch. **Verdict: SURVIVE-with-named-caveat** (D1✓ D2✓ D5◐). The caveat that MUST ride with it: *"bypass" = bypass the `KNOWN_FIELDS`/`parse_filters` value-threading; the residual touches are the require-by-vid parser + the R6 bond + the grant (Claim 1) — net ~4 small touches, NONE in the schema or operator UI.* The word "bypass" over-claims if read as zero-touch; the substance survives.

### Claim 3 — THE CREDENTIAL PRECEDENT + the value-niche residual
- **Prosecution:** `basic_identity` is granted by a FACE-MATCH/liveness attestation; a credential like `has_driver_licence` is granted by the operator SEEING a document. Is the keyless shape really the same, or is the analogy strained (identity vs possession)? Is the value-niche residual hand-waved?
- **Defense:** the SHAPE is identical at the code level — both keyless (`attribute_keys_for==[]`), both flip a `UserVerification` via an operator attestation, neither writes a demographic `VerificationData`. `verify_user` does not care WHY the operator attests, only that they do. The semantic difference (identity vs possession) does not change the reuse. The value-niche residual is explicitly carried (sensemaking F-3/D4 + decomposition's thick chain + Innovation's value chain).
- **Collision:** the analogy is sound at the STRUCTURAL level (which is what governs reuse); the semantic difference is real but harmless to the path. The residual is preserved, not hand-waved. **Verdict: SURVIVE** (D1✓ D2✓ D4✓). FP-2's what-if-wrong (value-shaped demand) is honestly preserved as the thick chain, not assumed away.

### Claim 4 — THE SoT INCONSISTENCY + the data-drive fix
- **Prosecution (Clean-Resolution-Trap):** are the orphans REALLY a structural SoT problem, or just incomplete seeding? The inverse orphan (location threaded-in-code, absent from `extraction_capabilities`) could be a one-line seed omission, not a two-list structural fault. And data-driving `KNOWN_FIELDS` is over-engineering for a 4-tuple that changes ~never at solo-founder scale.
- **Defense:** the orphans BOTH directions prove the two lists are independently maintained (a single source could not produce both orphans). But the prosecution lands a real hit on SEVERITY: at solo scale + a 4-tuple, the SoT fault is LATENT, not active.
- **Collision:** the inconsistency is REAL (genuine orphans) but its severity is right-sized DOWN to LATENT; the data-drive fix is correctly DEFERRED (Innovation S4 = DEFERRED-with-revival, NOT now). **Verdict: SURVIVE-as-refined** (D1✓ D2✓ D6◐→fixed). The required refinement: *state the SoT as a LATENT coupling (flagged, not a fire); the near-term answer to the orphans is "leave them, or a one-line seed fix" — NOT data-drive now.* Data-driving is the value-niche graduation, not a solo-founder now-build. (D6 elegance: confirmed the minimal cut, rejected the over-build.)

### Claim 5 — THE TIMING / RIGHT-SIZEDNESS + the S6 sensor adjudication (the sharpest prosecution)
- **Prosecution (the whole thing is premature):** PROOF_UPLOAD_ENABLED=False, no proofs, no launchers — the same prematurity the prior inquiry flagged for deferred disputes. And Innovation's S6 ("build the SENSOR now — a launcher request-channel/log") is a BUILD with no referent: a solo founder IS the request channel (a launcher messages them directly); a request-log UI for zero launchers is the prematurity creeping back in.
- **Defense:** the INVESTIGATION (map the wall + right-size, DON'T build) is correct NOW — it is the cheap diagnosis that PREVENTS a premature build by concluding "don't build the chain yet." That is the opposite of prematurity. For the SENSOR: the prosecution is STRONG — at solo scale the founder genuinely is the channel.
- **Collision (two-part):**
  - **The investigation** SURVIVES cleanly — mapping + right-sizing is the correct now-work; it actively prevents a premature build (D3✓ — it IS the phase-fit move).
  - **The S6 sensor** SPLITS under D3. Building a launcher-facing request-channel + log *feature* (UI/endpoint) for ZERO launchers lands in the DEAD/prematurity region — the founder fielding a Telegram message IS the channel today. BUT a minimal residue survives: the founder should NOTE the niche requests they field (a text file / notebook), because that log is the trigger's sensor + the AI training seed. That is NOT a build (no UI, no endpoint, no schema) — it is a *discipline*.
- **Verdict:** the investigation's right-sizing **SURVIVES** (D3✓ D4✓). **The S6 "build the sensor now" is REFINED-DOWN: KILL the built-channel (premature feature); SURVIVE the request-LOG-as-a-notebook (zero-build discipline).** → **Adjudication of the S6 RE-TEST TRIGGER against SV6/PC-WHETHER-WHEN's "build nothing now":** SV6 was RIGHT — *build nothing now* stands. S6's contribution is REFINED to *"build nothing now, but keep an informal written log of the niche requests you field"* — which is not a feature-build. **Net: PC-WHETHER-WHEN's "build nothing" SURVIVES; the sensor is reduced from a channel to a notebook.** (This catches the prematurity creeping back into S6 — the prosecution wins on phase-fit, exactly the project's documented risk axis. FP-3's moat-argument is preserved as WHY the log matters, not as a license to build.)

### Claim 6 — THE DELIVERABLE-SHAPE (diagnosis + trigger + thin/thick ladder, not a build)
- **Prosecution (evasion):** is "deliver a diagnosis + preserve the option-spaces" a refusal to recommend — hiding behind "it's an investigation"? Does it commit enough to be useful?
- **Defense:** it COMMITS to the load-bearing facts (the wall's location, the KIND boundary, the bypass, the right-sizing, the "log-not-build" answer) — those ARE the recommendations. It preserves only the genuinely demand-dependent picks (mechanism/WHO/grain), which CANNOT be chosen before the demand is known. That is honest deferral, not evasion.
- **Collision:** the deliverable commits to everything the evidence settles and preserves only what the evidence genuinely leaves open. **Verdict: SURVIVE** (D4✓ — right-grained for INVESTIGATE-FRONTIER; not evasive).

### Phase 3.5 — Assembly Check
The survivors assemble into the finding's spine, evaluated as a candidate:
> *The niche path is a diagnosed seam: the wall is matching-side (one small attestation-grant exception); for a credential the work is ~4 small touches (require-by-vid bypass + the R6 bond + the generic grant), reusing `basic_identity`; the value-niche + the SoT-cleanup are deferred graduations (data-drive then); the right-sized now-action is **nothing-but-a-written-log** of fielded requests — the deliverable is the diagnosis + the trigger + the thin/thick ladder + the founder's request-notebook.*
- **Prosecution:** does the assembly over-promise the "~4 small touches"? **Defense:** each touch is named + cited + schema/UI-free; the count is honest (and explicitly "more than the prior's 3, all small"). **Collision: the assembly SURVIVES** — coherent, code-accurate, phase-fit, honest. It is the ranked-top survivor.

---

## (d) Coverage Map

| Claim | D1 acc | D2 coh | D3 phase-fit | D4 honesty | D5 bypass-robust | D6 elegance | Verdict |
|---|---|---|---|---|---|---|---|
| 1 Asymmetry | ✓ | ✓ | ✓ | ✓ | — | — | SURVIVE-refined (name the grant exception) |
| 2 Bypass | ✓ | ✓ | ✓ | ✓ | ◐ | ✓ | SURVIVE-caveat (bypass≠zero-touch; the bond is accounted) |
| 3 Precedent+residual | ✓ | ✓ | ✓ | ✓ | — | ✓ | SURVIVE |
| 4 SoT+data-drive | ✓ | ✓ | ◐→✓ | ✓ | — | ◐→✓ | SURVIVE-refined (latent, not active; defer the fix) |
| 5 Right-sizing + S6 | ✓ | ✓ | ✓ (S6 build✗) | ✓ | — | ✓ | SURVIVE; **S6 sensor REFINED→ KILL-the-build / SURVIVE-the-log** |
| 6 Deliverable-shape | ✓ | ✓ | ✓ | ✓ | — | ✓ | SURVIVE |
| Assembly | ✓ | ✓ | ✓ | ✓ | ◐ | ✓ | SURVIVE (ranked top) |

Unexplored (correctly out of scope): the value-niche concrete mechanism (deferred frontier); the AI-extraction phase. No critical dimension left unchecked; phase-fit (the project risk axis) carried the decisive prosecution on Claim 5.

### Inherited Commitments Re-test (Synthesis Trigger — cited against code)
- **(a) "R10 = O-2 / outside-core / INVESTIGATE-FRONTIER / LOW":** outside-core **CONFIRMED** (the asymmetry — `verify_user` KIND-agnostic, the wall is `parse_filters`/`KNOWN_FIELDS`; R10 doesn't reopen extraction). INVESTIGATE-FRONTIER **CONFIRMED** (this run mapped + right-sized, didn't build). LOW-urgency **CONFIRMED** (no demand). "Peripheral" **REFINED** → LOW-urgency, **non-peripheral-impact**: `parse_filters`/`KNOWN_FIELDS` gate ALL non-demographic filtering — the wall is the product's filtering-vocabulary ceiling, not a corner.
- **(b) "the gap is exactly the 3 code couplings":** **UNDER-counted (re-confirmed + extended).** The gap = `KNOWN_FIELDS` + `_FIELD_VERIFICATION` + `parse_filters` (3) **+** the deferred `advanced_filters` **+** the `constrained_fields` R6 bond **+** the `verify_user` attestation-grant branch (Claim 1) **+** the latent SoT (the orphans). So ">3, but all SMALL and matching-side-or-plumbing." Sensemaking's "3 + advanced_filters + SoT" was itself slightly under (missed the bond + the grant). Re-confirmed + extended.
- **(c) data-minimization — a credential retains LESS:** **CONFIRMED against `verify_user`.** `verify_user` writes `VerificationData` per attribute in the dict; `basic_identity` is granted via `identity_confirmed` with NO field. So a keyless credential stores only the flipped `UserVerification` — no value — consistent with AND stronger than the data-minimization stance ([[proof-uploading-design]]).

---

## (e) Signal + Convergence Telemetry

- **Signal: TERMINATE / PROCEED** — ranked survivors: Assembly (top) ▸ Claim 6 ▸ Claim 3 ▸ Claims 1/2/4 (survive-as-refined) ▸ Claim 5 (survive; **S6 sensor corrected to a zero-build log**).
- **Dimension coverage:** 6 dimensions, all discriminating; the project risk axis (D3 phase-fit) included and decisive on Claim 5.
- **Adversarial strength:** **STRONG** — prosecution materially changed verdicts: Claim 5 caught the prematurity creeping back into S6 (KILL the built-sensor), Claim 2 surfaced the bond-coupling caveat, Claim 4 down-rated the SoT to latent. Not rubber-stamping; not nitpicking (defenses ran; severe-vs-minor calibrated via purpose-fitness — the S6 build fails phase-fit, the bond-touch does not fail the bypass's purpose).
- **Landscape stability:** STABLE — the claims converge on "diagnosis + thin/thick ladder + log-not-build."
- **Clean SURVIVE exists:** YES (Claims 3, 6, the Assembly with no critical caveats).
- **External-grounding:** satisfied — verdicts cite `verify_user`/`parse_filters`/`KNOWN_FIELDS`/`basic_identity` behavior; NOT quarantined.
- **Failure modes observed:** none (no Wrong-Dimensions — phase-fit present; no Rubber-Stamping — S6 build killed; no Nitpicking — defenses + purpose-fitness severity; no Dimension-Blindness — frame-premise test ran; no False-Convergence — clean SURVIVE + stable; no Self-Reference — product, not discipline; no External-Grounding-Absence — code cited).
- **Overall: PROCEED** to Routelister → CONCLUDE. **The one correction CONCLUDE must carry prominently:** Innovation's "build the demand sensor now" is right-sized to **"build nothing now; keep an informal written log of fielded niche requests"** — the sensor is a notebook, not a feature.
