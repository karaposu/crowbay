# Innovation — niche verification-type definition path

## User Input

territory: `_branch.md` + CONSUME `sensemaking.md` (SV6 + 5 claims) + `decomposition.md` (9 pieces / thin-vs-thick chains) + `surfacing.md` (orphans + 8 flags). STRUCTURAL + PROCESS — generate non-obvious MOVES/REFRAMES that sharpen / harden / right-size the niche-verification frontier-investigation, grounded in confirmed code (verify_user KIND-agnostic; basic_identity the keyless credential precedent; extraction_capabilities a DATA list; KNOWN_FIELDS/_FIELD_VERIFICATION/parse_filters the 4-demographic hardcode; advanced_filters deferred; 'credential' proof_category valid-but-unused). Do NOT re-open the schema / data-minimization / SV6 resolutions. INVESTIGATE-FRONTIER: sharpen the DIAGNOSIS + right-sizing, don't build. 7 mechanisms M1–M7 supplied; produce generic/focused/contrarian each + the assembly check; surface the leverage a 'build a niche-definition screen' reading misses.

---

## Seed + Methodology-Mode Consideration

**Seed (type = Dissatisfaction + Collision):** "the niche path looks like a wall to tear down, but the code says it's a diagnosed seam — sharpen WHERE the leverage actually is."

**Methodology-mode (Phase 1 refinement):**
- **Inherited mode:** Standard-default, full-7-coverage (the seed asks for all 7 mechanisms × generic/focused/contrarian; M6 carries an explicit contrarian thread).
- **Alternative named:** Contrarian-rethink (Framer-weighted) — challenge the SV6 commitments wholesale.
- **What follows under the alternative:** a Framer-heavy run would invert the SV6 spine ("the wall is NOT matching-side"; "credentials are NOT the clean case") as primary candidates. Valuable as adversarial testing, but SV6 is well-grounded and the contrarian load is already carried inside M6 + the per-mechanism contrarian variations.
- **Decision:** **default** (Standard, full-7). The contrarian alternative is covered WITHIN the per-mechanism contrarian variations + M6, so a full mode-switch is not warranted. (Not a strict Production-task piece-list, but M3/M7 commit reframe/deliverable-shape moves → piece-level Inversion applied to those.)

---

## Phase 2 — Generate (M1–M7 × generic / focused / contrarian)

### M1 — The credential-KIND is `basic_identity` generalized (Combination + Lens-shift)
- **generic:** a niche credential reuses the existing keyless-attestation verification shape — no new KIND *concept* is invented, an existing one is promoted to a family.
- **focused:** `basic_identity` (tier 2, keyless, `attribute_keys_for==[]`, granted by an attestation) IS the template; `is_married`/`has_driver_licence` are tier-1 siblings of the SAME shape. "credential-KIND" reduces to the already-queryable property *"verifications where `attribute_keys_for == []`"* — not a new schema field.
- **contrarian (SHARPENS the "what's new" count):** but `basic_identity` is granted by a SPECIFIC hardcoded bool — `verify_user`'s `if identity_confirmed: ... _BASIC_IDENTITY`. Generalizing to arbitrary credentials needs ONE small change: `verify_user` must accept *"attest verification V"* generically, not only `identity_confirmed`. So the extraction-write is KIND-agnostic for VALUES (the dict) but NOT yet for arbitrary keyless ATTESTATIONS. → the genuinely-new list gains a **generic-attestation-grant** item.

### M2 — The wall is already half-open (Absence-recognition + Lens-shift)
- **generic:** most of the credential path exists (data layer + 'credential' category + operator queue + the keyless grant precedent); the new work is small.
- **focused (the precise genuinely-new inventory):** (1) a **generic attestation-grant** in `verify_user` (from M1-contrarian); (2) a **require-by-verification-id** key in `Task.filters` + its parse; (3) a **presence-JOIN** in `matching.sql_predicate`/`parse_filters`; (4) `constrained_fields` (the R6 bond) must **learn the verification**. ~4 small changes, ALL in matching+verify_user, ZERO in the schema or the operator UI.
- **contrarian (honest residual — a UI affordance sub-check):** "half-open" is optimistic IF the extraction editor special-cases `basic_identity` for the keyless/attestation render. Check: `attribute_keys_for(is_married)==[]`, so the editor's keyless branch SHOULD render it — but only if that branch is generic, not hardcoded to `basic_identity`. → adds a **5th tiny check**: does the editor render keyless-attestation generically? (Likely yes; flagged not assumed.)

### M3 — Require-by-verification-id BYPASSES the threading wall (Inversion — SHARPEST)
- **generic:** a task requires a verification-id directly; matching JOINs `UserVerification`; the attribute-threading is bypassed.
- **focused:** this works for ANY verification — "require `age_verification`" (presence) vs "require age>21" (value). So require-by-verification-id is a NEW filter dimension ORTHOGONAL to value-filters: it covers all credentials PLUS the "just be verified-for-X" case for demographics, leaving `advanced_filters` only for true value-ranges.
- **contrarian (depth-inversion → ROOT-level):** invert again. If presence-match is the general case, WHY does the matcher parse values at all? Because *some* filters need ranges (age>18). But many demographic filters are really presence ("has `location_verification`" = "is locatable"), inexpressible today except via a value. **System-level reframe:** the matcher CONFLATES "must be verified for X" (presence) with "must have value v for X" (value); the threading wall exists *because that split was never made*. Splitting them makes presence the default and value the opt-in — and the wall becomes an artifact of the conflation, not a fundamental limit.

### M4 — Data-drive `KNOWN_FIELDS` from `extraction_capabilities` (Domain-transfer + Constraint-manipulation)
- **generic:** derive `KNOWN_FIELDS` + the field→verification map from the `*Type` tables instead of hand-maintaining them.
- **focused:** `KNOWN_FIELDS := union(ProofType.extraction_capabilities)` filtered to mapped fields; the field→verification map := a column/table on the data. Adding a proof type AUTO-EXTENDS the known fields; orphans cannot recur (the data IS the source). *(Native-domain source: config-from-DB-not-hardcode. Different-domain source: a compiler's symbol table derived from declarations, not a keyword list. Both → derive the vocabulary from declarations.)*
- **contrarian (constraint REMOVE + ADD — both mandatory):** REMOVE "KNOWN_FIELDS must be a static tuple" → it becomes a runtime query. ADD "every `extraction_capability` MUST map to a verification OR be explicitly marked `non-matchable`" → forces the orphans resolved (`nationality`/`document_number` must declare "fact, not matchable"). **The ADD-constraint is the real fix: it makes orphans STRUCTURALLY IMPOSSIBLE** by requiring every capability to declare its matching status.

### M5 — The do-nothing baseline is a demand-discovery INSTRUMENT (Absence-recognition + Extrapolation)
- **generic:** log the hand-seed requests as demand signal, not just absorb them.
- **focused:** the log captures `{requested verification, vertical, presence|value, date}`; the first N reveal whether the niche is real + the KIND distribution + which verticals — this IS the trigger's own sensor.
- **redesign-level absence (mandatory — what SHOULD exist but doesn't):** a launcher, when blocked, has NO way to express the unmet need — they hit the demographic ceiling silently. The absent affordance is a **launcher-facing "request a verification we don't have" channel** — a request QUEUE the admin triages (NOT auto-mint). That request-log IS the demand instrument; it's missing today.
- **present-in-different-form (bidirectional):** the founder informally fielding requests ALREADY is the instrument; the move is to make it a logged channel, not invent the capability.
- **contrarian (extrapolation to the AI-phase):** the logged requests + the operator's manual grants become the **AI-extraction training set** (what to extract, from which proof, for which verification). The instrumented deferral isn't only a trigger-sensor — it's the cheapest possible bootstrapping data for the AI-takeover phase.

### M6 — Contrarian-to-test-and-reject (Inversion)
- **(a) build the data-driven registry NOW →** REJECT: over-built pre-launch; the SoT refactor is multi-surface for zero current users (the prematurity the prior inquiry flagged).
- **(b) launchers auto-mint types →** REJECT: pollutes the shared matching vocabulary; abuse surface; the mint must be gated (admin-triaged, per M5's request-channel).
- **(c) parameterize the demographic value-matcher by hand (grow KNOWN_FIELDS) →** REJECT: keeps the two-list SoT drift AND is the wrong cut — credentials need no value-match at all (M3), so parameterizing solves the rare case while ignoring the common one.
- **(d) "the credential-KIND framing is itself wrong — model a niche as a value attribute with a boolean value (`is_married=true`)" →** REJECT: `basic_identity` proves the keyless presence path exists + is simpler (writes NO `VerificationData`); modeling presence as a boolean-valued attribute reintroduces exactly the value-threading the presence path avoids. Keyless-presence beats boolean-value.
- **(e) the SURVIVING contrarian (the spine, from M3-depth):** presence is the GENERAL case, demographic-value the SPECIAL case — the codebase built value-first (demographics) and bolted `basic_identity` on as a keyless exception; the niche frontier reveals the inversion. NOT rejected — this is the reframe.

### M7 — The deliverable is a DIAGNOSIS + a TRIGGER + a 2-CHAIN LADDER, not a build (Absence-recognition — the deliverable's shape)
- **generic:** deliver the diagnosis + the trigger + the thin/thick ladder, not a chosen build.
- **focused:** the finding = (1) the diagnosis (asymmetry + orphans + credential-precedent); (2) the named+instrumented trigger + the request-channel + the do-nothing baseline; (3) the THIN credential chain (require-by-vid + generic-attestation + presence-JOIN + bond) vs the THICK value chain (data-drive KNOWN_FIELDS + advanced_filters); (4) the SoT-dissolves-via-data-driven move. Plus: the niche-definition SCREEN is the LEAST important part (the data layer + operator grant already exist).
- **contrarian (intervention-shape Inversion — property (v) fires; M7 commits a DO-NOTHING/DIAGNOSE shape):** name the committed shape = **DO-NOTHING** (defer-with-trigger; build nothing now). Alternative shape from the vocabulary = **ADD-CONTENT** (build the minimal credential chain now). What follows if ADD-CONTENT: if the thin chain is genuinely ~4 small changes (M2) AND the request-channel (M5) needs somewhere to point, building it now might beat maintaining the hand-seed baseline. **Test:** but K4 (PROOF_UPLOAD_ENABLED=False, no real proofs) means even the thin chain has no referent to exercise, and the request-channel can log demand WITHOUT the chain existing. → the DO-NOTHING shape SURVIVES for the *chain* — BUT the inversion surfaces a real third shade: **ADD-CONTENT for the SENSOR ONLY** (build the request-channel + log now; defer the chain). The one thing worth building now is the demand sensor, not nothing and not the chain.

---

## Inherited Frame Audit (between Phase 2 and Phase 3)

**Seed-level central assumption:** "the wall is matching-side, not extraction-side" (the asymmetry, inherited from SV6). **Challenge scan:** M1-contrarian ("verify_user's `identity_confirmed` hardcode means the extraction-write is NOT fully KIND-agnostic for arbitrary attestations — a generic-attestation-grant is a small extraction-side gap") + M2-contrarian (the editor keyless-render affordance) BOTH explicitly challenge "extraction is entirely free." → **challenged; audit does NOT fire on this.**

**Other commitments scanned:**
- "credentials are the clean/common niche" → challenged by M6(d) (the boolean-value alternative, rejected) + the value-niche residual. **Challenged.**
- "defer / trigger-gating is right" → challenged by M7-contrarian (ADD-CONTENT: build the sensor now). **Challenged.**

**Firing condition:** every central assumption has an explicit challenge in the candidate set → **the Inherited Frame Audit does NOT fire.** Defense-in-depth satisfied; proceed to Phase 3. (Notably the audit's value already paid off: M1-contrarian's challenge SHARPENED the genuinely-new inventory from "2 things" to "4–5 things," correcting an over-optimistic asymmetry reading.)

---

## Phase 3 — Test (5-test cycle on survivors) + dispositions

| Survivor | Novelty | Scrutiny survival | Fertility | Actionability | Mechanism-independence | Disposition |
|---|---|---|---|---|---|---|
| **S1 — require-by-vid BYPASS** (M3) | YES (reframes the wall as bypassable) | survives: a `UserVerification` JOIN is strictly simpler than value-parse; strongest objection ("you still need the threading for values") conceded + scoped to value-niches | high — opens the presence/value split (S2) | high — a concrete `Task.filters` key + JOIN | YES — Inversion + decomposition's require-by-vid + M2's inventory converge | **ACTIONABLE** (the thin-chain core) |
| **S2 — presence/value conflation is the root** (M3-depth, M6e) | YES (root-level) | survives: grounded in parse_filters doing only value-matches today + "verified resident" being inexpressible | high — reframes the whole matcher | medium — a design principle, not a single change | YES — Inversion-depth + the spine contrarian | **RESEARCH FRONTIER** (matcher redesign; exceeds per-inquiry scope) |
| **S3 — generic-attestation-grant is the real extraction-side gap** (M1-contrarian) | YES (corrects "extraction is free") | survives: cited — `verify_user` hardcodes `identity_confirmed`→`_BASIC_IDENTITY` | high — sizes the thin chain honestly | high — a small, named `verify_user` change | YES — Combination + the audit's challenge | **ACTIONABLE** (sharpens M2's inventory) |
| **S4 — data-drive KNOWN_FIELDS + the integrity constraint** (M4) | YES (dissolves the SoT/orphan problem structurally) | survives: the ADD-constraint makes orphans impossible; objection ("over-built now") conceded → it's the GRADUATION fix, not now | high — the value-niche end-state | medium — a real refactor, deferred | YES — Domain-transfer + Constraint-manip(ADD) | **DEFERRED** (revival: the demand-log shows a real VALUE-niche) |
| **S5 — the launcher request-CHANNEL is the absent affordance** (M5-redesign) | YES (the missing piece is a request queue, not a mint-UI) | survives: launchers hit the ceiling silently today; objection ("auto-mint abuse") avoided BY design (admin-triaged) | high — it's the trigger's sensor AND the AI training set (M5-contrarian) | high — a small request-log + an admin triage view | YES — Absence(redesign) + Extrapolation | **ACTIONABLE** (the one buildable-now thing) |
| **S6 — build the SENSOR now, defer the CHAIN** (M7-contrarian) | YES (splits "build nothing" into "build the sensor") | survives: the chain has no referent (K4); the sensor needs none | high — refines the right-sizing | high — build S5, defer S1/S3/S4 | YES — intervention-shape Inversion + M5 | **RE-TEST TRIGGER** on SV6's "trigger-gated, build nothing now" |

**RE-TEST TRIGGER fired (S6):** SV6 + decomposition's PC-WHETHER-WHEN committed "build nothing pre-trigger; hand-seed baseline beneath." S6 implies a refinement: the request-channel/log (the SENSOR) is worth building now BECAUSE it is the very instrument that fires the trigger + it's near-free + it has a referent (launchers exist conceptually even pre-proof). → **Re-tested:** does "build the sensor now" violate the right-sizing? NO — the sensor is the demand-discovery instrument, not the niche-path build; building it is consistent with "determine-the-shape, instrument-the-deferral." The committed claim is REFINED (not refuted): "build nothing now" → "build only the demand sensor now; defer the chain." Carried to the finding.

---

## Assembly Check — the emergent architecture

Combining S1 + S3 + S5 + S6 + (deferred) S4 + (frontier) S2:

> **The niche verification-type definition path is, for credentials, ~90% built.** The genuinely-new work is **4–5 small matching-side changes** — a generic attestation-grant generalizing `basic_identity`'s `identity_confirmed` (S3), a `require-by-verification-id` filter that **BYPASSES the demographic threading** via a `UserVerification` presence-JOIN (S1), teaching the R6 `constrained_fields` bond the new verification, and a keyless-editor-render check. The demographic value-matcher is the elaborate SPECIAL case; **presence is the general case** (S2). The rare VALUE-niche is fixed STRUCTURALLY by data-driving `KNOWN_FIELDS` from `extraction_capabilities` with an integrity constraint that makes orphans impossible (S4) — reserved for a real value-niche demand. And the whole thing is trigger-gated, BUT **the one thing worth building now is the demand SENSOR** — a launcher-facing "request a verification we don't have" channel whose log doubles as the trigger AND the AI-extraction training set (S5 + S6). **The deliverable is this diagnosis + the sensor + the thin/thick ladder — NOT a niche-definition screen (the screen is the least important part; the data layer + operator grant already exist).**

**Emergent value none of the pieces has alone:** the architecture turns "who builds the niche screen?" into "build a one-page request sensor now; the credential chain is a deferred ~5-change matching patch; the value chain is a deferred data-driven refactor" — a right-sized, instrumented, demand-driven ladder where the *only* now-action is the cheapest possible demand-discovery instrument.

**The leverage a "build a niche-definition screen" reading misses:** the screen is the least important artifact. The leverage is (1) the require-by-vid BYPASS (one filter dimension replaces the whole threading wall for credentials), (2) the data-driven derivation (dissolves the SoT problem), and (3) the request-channel-as-sensor (the cheapest now-action that fires everything else).

---

## Axis Coverage + Telemetry

- **Axis coverage:** the candidate set varies along (a) the **build-vs-defer axis** (S6 build-sensor / defer-chain); (b) the **credential-vs-value axis** (S1 thin / S4 thick); (c) the **mechanism axis** (bypass S1 / data-drive S4 / reuse S3); (d) the **deliverable-shape axis** (M7 diagnosis vs M7-contrarian build-sensor). Multiple orthogonal axes each have ≥1 variant. No single-axis collapse.
- **Generators applied:** 4/4 (Combination M1, Absence-recognition M2/M5/M7, Domain-transfer M4, Extrapolation M5). **Framers applied:** 3/3 (Lens-shift M1/M2, Constraint-manip M4, Inversion M3/M6/M7).
- **Convergence:** YES — ≥3 mechanisms converge on the core architecture (the bypass + the right-sized sensor-now ladder): Inversion (M3) + Absence (M5/M7) + Combination (M1) + Decomposition's thin-chain all point to it. HIGH confidence. *(Shared-input check: the convergence draws on the SV6 asymmetry — but M1-contrarian/M2-contrarian independently CHALLENGED it and the architecture survived the challenge, so the convergence is not spuriously tautological.)*
- **Survivors tested:** 6/6 (S1–S6 all ran the 5-test cycle).
- **Piece-level Inversion compliance:** M3 (reframe) + M7 (deliverable-shape, property (v)) both received Inversion candidates (M3-depth; M7-contrarian intervention-shape DO-NOTHING→ADD-CONTENT) — `satisfied`.
- **Failure modes observed:** none (no premature evaluation — generate-then-test; no single-mechanism trap — 7 applied; no early frame lock — the audit challenged the spine; no innovation-without-grounding — all cited to code; no exhaustion — 6 survivors; no survival bias — the uncomfortable S3/S6 corrections were generated + survived).
- **Overall: PROCEED** to Critique. One RE-TEST TRIGGER (S6 → refines SV6/PC-WHETHER-WHEN's "build nothing now") flagged for Critique to adjudicate.
