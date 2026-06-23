# Sensemaking — niche verification-type definition path

## User Input

territory: `_branch.md` + CONSUME `surfacing.md` (49 facets / 9 regions A–I / 8 frontier flags F-1…F-8) + `articulate_simple.md` (item I1, 5 considered articulations). STRUCTURAL + PROCESS — build the stable conceptual structure (anchors + relational claims) for the niche verification-type definition path FRONTIER-INVESTIGATION. LAND the code-settled structural facts (barrier location / KIND taxonomy / source-of-truth) + STABILIZE the open design choices as a structured option-space-with-leanings (mechanism / WHO / task-side / grain) WITHOUT forcing one design + RIGHT-SIZE the whether/when. Resolve F-1…F-8; re-test the inherited commitments (Synthesis Trigger). Grounded substrate: the extensible `*Type` data layer; the 4-demographic hardcoded code layer; the two sharp facts (orphan capabilities both directions; `basic_identity` is already a credential-KIND). Save to the inquiry folder.

---

## SV1 — Baseline Understanding

A launcher might one day want a task restricted to people with a niche attribute — "has a driver's licence," "is married," "holds a university diploma" — beyond the four demographics (age / gender / location) the system filters on today. R10 asks: who defines such a verification, and how does it thread the system? Initial read: the data layer (the `*Type` tables) is extensible, but the code is hardcoded to four demographics, so a niche verification "hits a wall" at three code couplings. The investigation is to map that wall and decide who defines a niche type and whether it's needed now.

---

## Phase 1 — Cognitive Anchor Extraction

### Constraints
- **K1** — `KNOWN_FIELDS` is a frozen 4-tuple `(location_country, location_city, birth_date, gender)`; it is "the contract between verification + matching." Anything outside it is invisible to snapshot/matching. (attributes.py:26)
- **K2** — `matching.parse_filters` evaluates ONLY `basic_filters` = gender/age_range/location; `advanced_filters` is appended as `WARN_ADVANCED` and never evaluated. The task-side door is explicitly stubbed. (matching.py:34,66,72)
- **K3** — the operational add-path for a `*Type` row is SEED-ONLY (`db/seed.py` + redeploy + `make seed`); no runtime admin/launcher path exists. (seed.py)
- **K4** — context: `PROOF_UPLOAD_ENABLED=False`, pre-launch, solo-founder, no real uploaded proofs and no real launcher demand yet. (settled session reality)
- **K5** — data-minimization: a proof's bytes are Fernet-encrypted at rest; this is settled and not reopened. ([[proof-uploading-design]])

### Key Insights
- **I-ORPHAN** — the data half and the code half are ALREADY OUT OF SYNC, both directions: `extraction_capabilities` declares `full_name/nationality/document_number` (id) and `face_embedding/age_estimate/gender_estimate/liveness_score` (selfie) that the code never threads (forward orphans); conversely `location_country/city` are threaded in code but appear in NO proof's `extraction_capabilities` (inverse orphan). **A niche verification is the same shape as orphans already sitting in the seed — the problem is present, not hypothetical.** (seed.py:20,33 vs attributes.py:26)
- **I-CREDENTIAL** — `basic_identity` is ALREADY a credential-KIND verification: keyless (`attribute_keys_for(basic_identity)==[]`), granted by the `identity_confirmed: bool` attestation, storing no demographic value. The three niche examples are all presence/boolean — the SAME shape as `basic_identity`. So a credential-KIND **generalizes an existing pattern, it doesn't invent one.** (verification.py:45,56,187)
- **I-ASYMMETRY** — `verify_user(attributes: dict, identity_confirmed: bool)` is KIND-AGNOSTIC: it batches arbitrary keys + an attestation bool. So the operator EXTRACTION-WRITE is not part of the wall. **The wall is the matching + the attribute↔verification threading** (KNOWN_FIELDS / _FIELD_VERIFICATION / parse_filters + deferred advanced_filters). (verification.py:161)
- **I-FOLD** — the credential fold is 1:1:1 (`marriage_certificate` → `is_married` → `is_married_verification`), structurally simpler than the id's 1:many:many (`government_id_photo` → {birth_date, gender, …} → {age, gender, location}). Credentials are the EASY case of the proof↔verification↔attribute fold.
- **I-PRESENCE-MATCH** — matching a credential = "does the user hold verification X?" (a presence/JOIN check), not a value parse + range comparison. The task-side wall is THINNER for credentials than the deferred advanced value-filters imply.

### Structural Points
- **S1** — TWO layers: DATA (`ProofType`/`VerificationType`/`VerificationProofRequirement` — extensible, seedable; `proof_category` already admits `credential` as an unused value) and CODE (the 4-demographic hardcode). The investigation lives at their seam.
- **S2** — the wall has TWO doors: (door-1) the OPERATOR side — the editor's per-verification keys via `attribute_keys_for`/`_FIELD_VERIFICATION`; (door-2) the MATCHING side — `KNOWN_FIELDS`/`parse_filters`/`constrained_fields`. For a CREDENTIAL niche, door-1 is already open (keyless attestation, like basic_identity); door-2 is the wall. For a VALUE niche, both doors are walls.
- **S3** — the option-spaces: MECHANISM {parameterize / data-drive-from-*Type / credential-KIND / hybrid}; WHO {seed / admin-UI / launcher-auto / data-driven}; TASK-SIDE {advanced_filters / new-basic-filter / require-by-verification-id}; GRAIN {new VerificationType vs new attribute under an existing one}.

### Foundational Principles
- **P1** — single-source-of-truth: a list maintained in two independently-edited places drifts (the orphans are the live proof). Any generalization must pick which half is authoritative.
- **P2** — right-sizing / do-nothing baseline: the cheapest viable path (founder hand-seeds a type per rare request) is the baseline any build must BEAT to justify itself.
- **P3** — reuse-over-invent: extending an existing shape (basic_identity's attestation) beats a new subsystem.

### Meaning-Nodes
- **the wall** (where a niche verification is blocked) · **orphan capability** (declared-in-data / un-threaded-in-code, or vice-versa) · **credential-KIND** (keyless presence/attestation verification) · **the asymmetry** (extraction done, matching is the wall) · **the named trigger** (what flips deferred→now) · **data-driven SoT** (the *Type tables as authoritative).

### Meta-Inspection after SV2 — H4 (concept names) + H5 (motivating examples)
- **H4:** "credential-KIND," "orphan capability," "the asymmetry" — are these real structural distinctions or loop-coined neologisms? Tested in Phase 3 (load-bearing concept tests). Provisionally: all three are grounded in cited code, not invented (basic_identity IS keyless; the orphans ARE in the seed; verify_user IS kind-agnostic).
- **H5:** the three examples (driver-licence / married / diploma) — are they THE problem or cases of a wider pattern? All three are presence/boolean, which could bias toward "credential-KIND solves everything." Flagged for Phase 3 specific-vs-pattern: a niche could also be a VALUE (a new demographic-like attribute) — don't let the three presence-examples hide the value-niche case.

### SV2 — Anchor-Informed Understanding
The investigation is NOT "build a definition screen." It is the diagnosis of a seam: the verification vocabulary is half data (extensible) and half code (hardcoded to 4 demographics), and the two halves already disagree (orphans). The wall a niche verification hits is NOT the operator extraction-write (already KIND-agnostic) — it is the matching + threading. And the cleanest niche case (a credential/presence) already has a working precedent in the code (`basic_identity`). So the "three hardcoded couplings" framing from the route is real but the picture is richer: a relocated wall (matching-side), an existing credential precedent, and a latent data/code inconsistency.

---

## Phase 2 — Perspective Checking

- **Technical / Logical.** The asymmetry holds in code: `verify_user` writes whatever dict it's given + flips verifications; `basic_identity` is granted with no field at all. So credential extraction is a solved problem; matching is not (`parse_filters` enumerates 3 demographic keys; `advanced_filters` is a no-op). New anchor **I-PRESENCE-MATCH** confirmed: a credential filter is a JOIN on `UserVerification`, far simpler than a value range. *Surprise:* the wall is thinner than "3 couplings + advanced filters" implied — for a credential, it's essentially "let a task require a verification-id."
- **Human / User.** Three actors: the LAUNCHER (wants niche filtering — the demand source), the OPERATOR (already grants credentials via the attestation button — no new burden), the FOUNDER (the hand-seed baseline — bears the rare-case cost manually today). *Surprise:* the operator side is a non-event; the demand side (launcher) is the only actor blocked, and there are no launchers yet (K4).
- **Strategic / Long-term.** Niche verifications are a plausible PRODUCT MOAT — a market that can only filter by age/gender/location is generic; "verified drivers / married / credentialed" filtering is differentiation. AND the AI-takeover roadmap benefits from a data-driven attribute registry (an AI extractor reads the `*Type` tables to know what to extract). So data-driven (G2) has long-term payoff beyond the immediate niche. *Tension with right-sizing:* moat-value pulls toward now; pre-launch reality pulls toward defer.
- **Risk / Failure.** The MINT-AUTHORITY is a trust boundary: whoever creates verification-types defines the vocabulary the whole matching market speaks. Launcher-auto-create (E3) lets a launcher mint junk/abusive types → market-vocabulary pollution. And the SoT drift (orphans) will keep accumulating silently — every new proof capability added in data without a code thread is a new orphan. *New anchor* **R-DRIFT:** the inconsistency is self-perpetuating under the current two-list manual sync.
- **Resource / Feasibility.** Solo-founder, pre-launch, no real proofs (K4). The do-nothing baseline (hand-seed) costs ~minutes per rare request. The credential-KIND minimal build is small (a keyless verification + require-by-verification-id). The full data-driven refactor (G2) + advanced_filters + an admin/launcher UI is a multi-surface project. *Feasibility ordering is stark:* do-nothing ≪ credential-KIND-minimal ≪ data-driven-refactor.
- **Definitional / Internal-Consistency.** Does "credential-KIND" contradict the schema? NO — `basic_identity` already instantiates it, and `proof_category` already admits `credential`. Does the data/code split contradict ITSELF? YES — `extraction_capabilities` (a `ProofType` field) PROMISES attributes (`nationality`, `document_number`) the code cannot deliver. That is an internal gap: the data layer's stated purpose (declare what a proof yields) is contradicted by the code layer's actual mechanism (thread only 4). Per the failure-mode corrective, don't protect a self-contradicting structure: the orphan inconsistency is real, not a misuse.
- **Definitional / Frame-exit Completeness.** GATING FIRES: the inquiry inherits "attribute" / "verification" / "proof" from the operator-verification finding + the schema, and uses them across ≥2 distinct values in its own committed structures (the KIND taxonomy: value / presence / fact / estimate).
  1. *Existence Enumeration* — "attribute" project-wide refers to: demographic-VALUE (`KNOWN_FIELDS`), identity-FACT (`extraction_capabilities` orphans: full_name/nationality/document_number), credential-PRESENCE (`basic_identity`), biometric-ESTIMATE (age_estimate/liveness_score). The inquiry's frame includes all four as the KIND taxonomy — good, none excluded.
  2. *Role Assessment* — the identity-FACT orphans are LOAD-BEARING: they ARE the niche-shape already present in the seed; ignoring them would let the model pretend the niche problem is hypothetical. Re-located IN (not excluded): they are the existing evidence for the reframe.
  3. *Verdict Rigor* — the verdict "credentials are outside the demographic scope" — counter: "they're attributes too, so demographics generalize to them." Tested on structural grounds: FAILS — a credential is granted keyless (no `field_value`), demographics are granted with a parsed value; the schema treats them differently TODAY (basic_identity writes no `VerificationData`). So the presence-vs-value boundary is structural, not nominal. The "demographics generalize cleanly" assumption (MQ4 exclusion) is correctly rejected.
  4. *Residual* — any frame-exit concern not captured? The biometric-ESTIMATE kind (age_estimate/liveness) is a THIRD shape (derived/probabilistic) the inquiry should name but not solve (it's the AI-extraction frontier, out of this scope). Named; bounded; terminate.
- **Phase / Calibration-State (REQUIRED — phase-dependent rule).** "Build the niche-definition path" depends on calibration the project does NOT have: real launcher demand for non-demographic filtering, and real uploaded proofs (K4: PROOF_UPLOAD_ENABLED=False). The rule's correctness is contingent on a phase not yet reached (post-launch, demand-observed). Early-stage default: keep the credential-KIND READY-as-a-design but UNBUILT; absorb rare cases with the hand-seed baseline; name the trigger that flips it. *This is the crux of F-6.*

### Meta-Inspection after SV3 — H1/H2/H3/H7
- **H1 (candidate set):** the mechanism/WHO/task-side options — are any "the same thing"? data-driven (G2) and "seed-suffices WHO" (E4) converge (if the *Type tables drive everything, seeding IS defining). Noted: G2≈E4 are one structural move viewed from two axes.
- **H2 (frame scope):** in-scope = the definition path + the wall + the KIND + the right-sizing; out-of-scope = building it now, the extraction UX (settled), the biometric-estimate/AI-extraction frontier. Boundaries hold.
- **H3 (question framing):** "who defines a niche verification" — the framing pre-biases toward a WHO answer; the reframe (the wall is matching-side, the credential precedent exists) shows WHO is secondary to WHERE-the-wall-is and WHAT-KIND. Not pre-biased away from the structural center.
- **H7 (phase/calibration):** fired above — load-bearing for F-6.

### SV3 — Multi-Perspective Understanding
The picture reorganizes around three code-settled facts and one phase-fact. Code-settled: (1) the wall is matching-side, not extraction-side (asymmetry); (2) the credential-KIND already exists (basic_identity) and is the clean shape for all three examples; (3) the data/code split is internally inconsistent (orphans) and self-perpetuating (drift). Phase-fact: the demand calibration that would justify building this does not exist yet. So the investigation's spine is: a relocated, thinner-than-feared wall + an existing precedent + a latent inconsistency + a not-yet-triggered demand. The open design choices (mechanism/WHO/task-side/grain) are real but downstream of these landings.

---

## Phase 3 — Ambiguity Collapse (resolving the 8 frontier flags + load-bearing concept tests)

### Ambiguity F-1 — WHERE is the barrier?
**Counter-interpretation:** the extraction-write IS part of the wall, because the operator editor (`attribute_keys_for`) only knows the 4 demographic keys — a niche attribute won't appear in the editor, so the operator can't grant it.
**Why the counter fails (structural):** `attribute_keys_for` reverses `_FIELD_VERIFICATION`, so it IS map-driven — but a credential is KEYLESS (`attribute_keys_for(basic_identity)==[]`), granted by the attestation bool, not a key. The editor already renders the keyless/attestation case for `basic_identity`. So a credential niche needs NO editor key; the extraction-write genuinely needs nothing. The counter bites ONLY for a VALUE-niche (a new parsed attribute), which is the less-likely case (all three examples are presence). **Confidence:** HIGH for credential niches / MED that some niches are value-shaped (door-2-only vs both-doors, per S2).
**Resolution:** LAND — the barrier is the MATCHING + attribute↔verification THREADING (`KNOWN_FIELDS`/`_FIELD_VERIFICATION`/`parse_filters` + deferred `advanced_filters`), NOT the operator extraction-write. For the likely (credential) niche, the wall is purely the matching/task side.
**Now fixed:** the extraction-write is OFF the critical path for credential niches. **No longer allowed:** framing R10 as "build an extraction definition screen." **Depends on this:** the mechanism + task-side options all target the matching/threading layer. **Model change:** the wall relocates from "3 code couplings the operator hits" to "the matching/task surface the launcher hits."

### Ambiguity F-7 — source-of-truth (resolved early; it gates F-2)
**Counter-interpretation:** the orphans are just incomplete seeding, not a structural SoT problem — fill in the missing threads and the two halves are consistent.
**Why the counter fails (structural):** the inverse orphan (location is threaded in code but in NO proof's `extraction_capabilities`) is not "unfinished seed" — it is two independently-maintained lists that have already diverged in BOTH directions. Manual sync of two authoritative lists is the structural smell (P1); the orphans are its symptom, and the drift is self-perpetuating (R-DRIFT). **Confidence:** HIGH.
**Resolution:** LAND — the data layer (`extraction_capabilities`) and the code layer (`KNOWN_FIELDS`) are not synchronized and neither is authoritative today. Any generalization MUST pick a SoT: data-driven (G2) makes the `*Type` tables authoritative; parameterize (G1) keeps code authoritative. This is a DIAGNOSIS the investigation surfaces; fixing it is a graduation item, not a now-build.
**Now fixed:** "pick a SoT" is a required property of any mechanism. **No longer allowed:** a mechanism that adds a THIRD hand-synced list. **Depends on this:** F-2's lean. **Model change:** the inconsistency becomes a named, load-bearing constraint on the mechanism choice.

### Ambiguity F-3 — the attribute-KIND taxonomy
**Counter-interpretation:** it's really ONE kind — everything is a `VerificationData` `field_name`/`field_value`; presence is just `field_value=true`.
**Why the counter fails (structural):** `basic_identity` is granted with NO `VerificationData` row at all (keyless, via `identity_confirmed` flipping the `UserVerification` directly). It does not store `field_value=true`. So presence-verification is structurally distinct from value-verification in the CURRENT code — the two write different things. **Confidence:** HIGH (the distinction is already in the schema).
**Resolution:** LAND at least TWO kinds — demographic-VALUE (parsed, range/equality-matched, writes `VerificationData`) and credential-PRESENCE (boolean, attested, keyless). `basic_identity` proves PRESENCE already exists. Name two residual kinds: identity-FACT (full_name/nationality/document_number — values but not task-filterable; belong UNDER basic_identity, not their own verification) and biometric-ESTIMATE (derived/probabilistic — the AI frontier, out of scope).
**Residual (D4) flagged OPEN:** a credential can ALSO carry value-attributes (a licence's class/expiry); the pure-presence cut is the minimal one, presence+values is the richer case. Not resolved — preserved.
**Now fixed:** value vs presence is a real KIND boundary. **No longer allowed:** "demographics generalize cleanly to all niches" (MQ4 exclusion upheld). **Depends on this:** the mechanism (credential-KIND targets presence). **Model change:** the attribute space is typed, not flat.

### Ambiguity F-2 — WHICH generalization mechanism? (STABILIZE, do not force)
**Counter-interpretation:** there's one right answer — data-drive everything (G2) — so stop preserving options.
**Why the counter fails (structural):** G2 is the principled end-state but it's a multi-surface refactor that also forces the SoT migration (F-7) and only pays off at scale/AI-phase; at the current phase (K4) it's over-built. Conversely the minimal credential-KIND (G3) unblocks all three examples cheaply but leaves the value-niche + SoT untouched. The choice is genuinely phase-dependent and stake-dependent — forcing one is Premature Stabilization. **Confidence:** LOW on any single choice / HIGH on the space being complete + ordered.
**Resolution:** PRESERVE the option-space with an explicit ordering-lean (NOT a commitment): (1) **credential-KIND (G3)** — minimal, extends basic_identity, unblocks the presence niches; (2) **data-drive-from-*Type (G2 ≈ E4)** — the structural fix that also resolves SoT (F-7) and serves the AI-phase, at graduation; (3) **parameterize (G1)** — the patch (grow the hardcoded set), keeps the SoT split, a stopgap; (4) **hybrid (G4)** — credential-KIND now + data-driven registry later, the likely real trajectory. Downstream Innovation/Critique work this.
**Now fixed:** the four mechanisms + their ordering. **No longer allowed:** treating "the mechanism" as already decided. **Depends on this:** the build-sequence in any future build inquiry. **Model change:** mechanism becomes a phased ladder, not a single pick.

### Ambiguity F-5 — the task-side expression (STABILIZE)
**Counter-interpretation:** you must implement `advanced_filters` to express any niche requirement.
**Why the counter fails (structural):** a credential matches by PRESENCE — "does the user hold verification X?" — which is a JOIN on `UserVerification`, NOT a value evaluation. So **require-by-verification-id (F3)** expresses a credential requirement WITHOUT touching the deferred `advanced_filters` value-machinery. `advanced_filters` is only needed for value-shaped niches. **Confidence:** MED-HIGH.
**Resolution:** PRESERVE with lean — **require-by-verification-id (F3)** is the minimal task-side for credentials (sidesteps advanced_filters); **advanced_filters (F1)** is the general value-filter graduation; **new-basic-filter (F2)** is a middle option. Note `constrained_fields` (the R6 inverted task-bond) must also learn any new attribute/verification, or the dashboard "required by tasks" stays blind.
**Now fixed:** credential task-side ≠ advanced_filters. **Depends on this:** F-2's credential-KIND-first lean is feasible because its task-side is thin. **Model change:** the task-side wall is thinner for the likely niche than the route implied.

### Ambiguity F-4 — the WHO (STABILIZE + abuse boundary)
**Counter-interpretation:** launchers should auto-create types at task-creation (E3) — lowest friction, self-serve.
**Why the counter fails (structural):** the mint-authority is a trust boundary (R-DRIFT/Risk perspective) — a launcher minting types pollutes the shared matching vocabulary (junk/abusive/duplicate types). Quality control wants the mint gated. **Confidence:** HIGH on the abuse claim / LOW on the specific WHO (a design choice).
**Resolution:** PRESERVE the space with lean — **admin-mints** (seed now / a types-UI at graduation, E1→E2); **launcher REQUESTS** but does not auto-create; **data-driven (E4≈G2)** makes seeding sufficient (no separate "who" once the tables drive everything). The abuse boundary is the load-bearing constraint, not the specific UI.
**Now fixed:** mint-authority is a gated trust boundary. **No longer allowed:** unbounded launcher-auto-mint. **Depends on this:** any future definition-UI inherits the gate. **Model change:** WHO is subordinate to the mint-authority constraint.

### Ambiguity F-8 — verification-grain vs attribute-grain (STABILIZE)
**Counter-interpretation:** every niche need is a new VerificationType.
**Why the counter fails (structural):** `nationality` / `document_number` are record-FACTS, not independently task-filterable demands — they belong as attributes UNDER `basic_identity`, not as their own verifications. A driver-licence IS independently filterable → its own verification. **Confidence:** MED (a per-case modeling judgment).
**Resolution:** PRESERVE per-case rule — independently-task-filterable need → own VerificationType (has_driver_licence); record-fact → attribute under an existing verification (nationality under basic_identity). **Model change:** the grain is a judgment keyed on "is this independently filterable?", not a blanket rule.

### Ambiguity F-6 — whether/when (RIGHT-SIZE)
**Counter-interpretation (the moat argument):** niche verifications are the PRODUCT differentiator — a market that only filters by age/gender/location is generic; the niche reqs are the moat, so this is a now-need.
**Why the counter fails (structural / right-sizing):** at K4 (PROOF_UPLOAD_ENABLED=False, pre-launch, solo-founder) there are no launchers requesting anything, no real proofs, and the demographic set itself is unproven. Building the niche path now is the same prematurity the prior inquiry flagged for deferred disputes — building ahead of a referent. The hand-seed baseline (P2) absorbs the rare early case at ~zero cost. BUT the counter has real merit for the product VISION — so this is "defer UNTIL a trigger," NOT "defer indefinitely." **Confidence:** HIGH on "not-now / graduation-with-trigger" / the moat-argument is preserved as WHY the trigger matters.
**Resolution:** RIGHT-SIZE — lean SCALE-GRADUATION. The **named trigger** that flips deferred→now: the first real launcher request for a non-demographic requirement (or a deliberately-chosen launch vertical that needs one). Until then: hand-seed baseline + keep the credential-KIND design READY-but-unbuilt. The minimal-now (if the trigger fires) = seed one credential type + grant via the existing keyless attestation + require-by-verification-id (F3) — NOT the full data-driven refactor.
**Now fixed:** the build is trigger-gated, not now. **No longer allowed:** building the full path speculatively pre-trigger. **Depends on this:** the whole investigation's "determine-the-shape-not-build" deliverable. **Model change:** whether/when resolves to a named, demand-driven trigger with a minimal-now path and a do-nothing baseline beneath it.

### Load-bearing concept tests (refinement)
- **"credential-KIND"** (domain-terminology-vs-external-default + user-language): NOT a neologism — it is the existing `basic_identity` shape (keyless attestation), named. Grounded in cited code. PASSES.
- **"the asymmetry"** (proxy-vs-structural): NOT a proxy — `verify_user`'s kind-agnostic signature is the structural fact; the relocation of the wall follows from it, not from a label. PASSES.
- **"orphan capability"** (domain-property-vs-external-default): a real domain property — the seed literally declares attributes the code doesn't thread; cross-checked seed.py vs attributes.py. PASSES.
- **Specific-vs-pattern (H5):** the three examples are all presence — does the model over-fit to credentials? Guarded: F-3 explicitly preserves the VALUE-niche (door-2+door-1, S2) and the credential+values residual (D4). The pattern (an attribute outside the threaded set) is wider than the three presence-examples; the model holds both.

### SV4 — Clarified Understanding
Settled-by-code: (F-1) the wall is matching+threading, not extraction; (F-3) value vs presence is a real KIND boundary with basic_identity as the presence precedent; (F-7) the data/code halves are unsynchronized and a mechanism must pick a SoT. Stabilized-as-option-space: (F-2) mechanism is a phased ladder credential-KIND→data-driven, leaning credential-KIND-first; (F-5) credential task-side is require-by-verification-id (thinner than advanced_filters); (F-4) WHO is subordinate to a gated mint-authority; (F-8) grain is per-case by filterability. Right-sized: (F-6) trigger-gated graduation with a hand-seed baseline beneath. No longer viable: "build a niche extraction screen now"; "demographics generalize cleanly"; "launchers auto-mint types"; "the gap is exactly 3 couplings" (it's the couplings + advanced_filters + the SoT).

---

## Phase 4 — Degrees-of-Freedom Reduction

**Now fixed (variables removed):**
- The barrier's LOCATION — matching + threading (not extraction). [F-1]
- The KIND boundary exists — value vs presence, with basic_identity as the presence precedent. [F-3]
- The SoT is unresolved and must be chosen by any mechanism. [F-7]
- The credential task-side = require-by-verification-id (presence/JOIN). [F-5]
- The mint-authority is a gated trust boundary. [F-4]
- The whether/when = trigger-gated graduation, not now; hand-seed baseline beneath. [F-6]
- The extraction-write needs ZERO change for credentials. [I-ASYMMETRY]

**Eliminated (options struck):**
- Build the niche path NOW / speculatively. [K4, F-6]
- Reopen the extraction UX (settled R1-R8). [scope]
- Treat R10 as "who clicks the button" only. [F-1 reframe]
- Assume demographics generalize cleanly to all niches. [F-3]
- Launcher unbounded auto-mint. [F-4]
- A mechanism that adds a third hand-synced list. [F-7]

**Viable paths remaining (the preserved frontier):**
- MECHANISM ladder: credential-KIND (G3) → data-drive-from-*Type (G2≈E4) → [parameterize (G1) as stopgap / hybrid (G4) as trajectory].
- TASK-SIDE: require-by-verification-id (F3, credentials) | advanced_filters (F1, value-niches).
- WHO: admin-mint (seed→UI) | data-driven-so-seed-suffices; launcher-requests-not-mints.
- GRAIN: per-case by independent-filterability.
- VALUE-niche residual + credential-with-values (D4) — preserved OPEN.

### SV5 — Constrained Understanding
The solution space is now organized as: a SETTLED diagnosis (relocated thin wall + credential precedent + SoT inconsistency + KIND-agnostic write) → a TRIGGER (the first real non-demographic launcher demand) → a MINIMAL-NOW path if triggered (seed a credential type + keyless attestation grant + require-by-verification-id) → a GRADUATION path at scale (data-drive the registry, pick the *Type tables as SoT, build the admin/launcher mint-UI, implement advanced_filters for value-niches). Beneath the trigger sits the do-nothing baseline (hand-seed per request). The open design choices are bounded to the mechanism ladder + task-side + WHO + grain, all downstream of the settled diagnosis.

---

## Phase 5 — Conceptual Stabilization

**Accommodation check:** the model settled without repeated patching; each perspective ADDED to a coherent spine (the asymmetry → the thin credential wall → the right-sizing) rather than destabilizing it. The one genuine tension (moat-now vs defer) resolved cleanly into trigger-gated-graduation (defer-until-trigger preserves both). No model-misfit; stabilization is earned, not forced.

### Inherited Commitments Re-test (Synthesis Trigger — REQUIRED)

- **(a) The operator-verification finding committed: R10 = O-2 / outside-core / INVESTIGATE-FRONTIER / LOW.**
  - "Outside the extraction core" → **CONFIRMED (cited):** the asymmetry (`verify_user` KIND-agnostic; the wall is `parse_filters`/`KNOWN_FIELDS`) shows R10's barrier is matching-side, structurally separate from the now-built extraction. R10 does NOT reopen the extraction UX. ✓
  - "LOW / peripheral" → **REFINED (challenged):** LOW is honest as now-URGENCY (trigger-gated, no demand yet — F-6). But "peripheral" UNDER-rates STRUCTURAL reach: the matching wall is the product's filtering-vocabulary ceiling (it gates the whole non-demographic filtering market + couples to the AI-extraction phase). **Landing: LOW-urgency ≠ peripheral-impact.** Flag carried to the finding.
- **(b) The route-field committed: INVESTIGATE-FRONTIER + LOW priority.**
  - **SURVIVES (cited):** INVESTIGATE-FRONTIER is exact — this run investigated + mapped + right-sized, did not build. LOW-priority survives as now-urgency with the (a) caveat (low urgency, non-peripheral impact). ✓
- **(c) The code-coupling prior committed: "data extensible; the gap is exactly the 3 code couplings."**
  - **REFINED — the prior UNDER-counted (cited):** the gap is the 3 couplings (`KNOWN_FIELDS`/`_FIELD_VERIFICATION`/`parse_filters`) PLUS the deferred `advanced_filters` task-side (matching.py:72 — a 4th surface) PLUS the unresolved SoT inconsistency (the orphans — data≠code, a structural property not a surface). So ~"3 couplings" → "3 couplings + the task-side door + the SoT". The data IS extensible (confirmed); the gap is wider than three. ↻
- **(d) The data-minimization stance ([[proof-uploading-design]]).**
  - **CONSISTENT, possibly STRONGER (cited):** a niche credential's proof bytes still Fernet-encrypt at rest (unchanged). AND a presence-credential retains LESS than a demographic — `basic_identity` writes NO `VerificationData`, just flips the verification; a credential grant stores a boolean attestation, not the document's parsed values. So the credential-KIND ALIGNS with data-minimization and may reduce retained PII. ✓

### SV6 — Stabilized Model

**The niche verification-type definition path is not a missing screen — it is a diagnosed seam with a relocated, thinner-than-feared wall, an existing precedent, a latent inconsistency, and a demand that hasn't arrived yet.**

Five load-bearing claims:

1. **The wall is matching-side, not extraction-side (the asymmetry).** `verify_user` is KIND-agnostic and `basic_identity` already grants a keyless presence verification, so the operator extraction-write needs nothing for a credential niche. The block a niche hits is the matching + attribute↔verification threading (`KNOWN_FIELDS`/`_FIELD_VERIFICATION`/`parse_filters` + deferred `advanced_filters`) — i.e. the LAUNCHER's task-side, not the operator's.

2. **The clean niche is a credential (presence), and its precedent already ships.** The three examples are all presence/boolean — the shape of `basic_identity`. A credential-KIND generalizes an existing pattern; its task-side is a presence JOIN (require-by-verification-id), thinner than the deferred value-filters. The residual VALUE-niche (a new demographic-like attribute, or a credential's own values) is preserved as the harder, less-likely case.

3. **The data and code halves are already out of sync (orphans), and neither is authoritative.** `extraction_capabilities` declares attributes the code never threads (and vice-versa). The niche problem is the existing orphan shape, not a hypothetical. Any generalization must pick a source-of-truth; the principled end-state (data-drive from the `*Type` tables) resolves this and serves the AI-extraction phase, at a cost that only pays off at scale.

4. **The build is trigger-gated graduation, not now.** At pre-launch / no-real-proofs / solo-founder, there's no demand referent; the hand-seed baseline absorbs rare cases for ~free. The named trigger (first real non-demographic launcher request, or a chosen vertical) flips it to a MINIMAL-NOW path (seed a credential type + keyless attestation + require-by-verification-id), with the full data-driven refactor reserved for scale.

5. **The open design choices are a bounded, ordered ladder.** MECHANISM {credential-KIND → data-driven → parameterize/hybrid}; TASK-SIDE {require-by-verification-id | advanced_filters}; WHO {admin-mint, launcher-requests, gated authority}; GRAIN {per-case by filterability}. All downstream of the settled diagnosis; left open for Innovation/Critique, not forced here.

**Delta from SV1:** SV1 saw "an extensible data layer + a 3-couplings code wall a niche hits, plus a who-defines-it question." SV6 relocates the wall (matching-side, not the operator's 3 couplings), reveals the credential precedent already ships (so the clean niche is cheap and the extraction-write is a non-event), exposes the data/code inconsistency as a self-perpetuating SoT problem the prior framing missed, re-counts the gap (3 couplings + task-side + SoT, not 3), and right-sizes the whole thing to a trigger-gated graduation with a working do-nothing baseline — turning "who builds the niche screen" into "the niche path is a diagnosed, deferred, mostly-already-precedented seam awaiting a demand trigger."

---

## Saturation Telemetry
- **Perspective saturation:** reached — the last perspectives (Phase/Calibration, Frame-exit) produced the load-bearing F-6 + KIND-residual anchors; Resource/Feasibility confirmed without new types. Saturated.
- **Ambiguity resolution ratio:** 8/8 frontier flags addressed — 3 LANDED (F-1/F-3/F-7), 4 STABILIZED-as-option-space-with-lean (F-2/F-4/F-5/F-8), 1 RIGHT-SIZED (F-6). Preserved-OPEN (by design, flagged not dropped): the value-niche/credential-with-values residual (D4); the specific mechanism/WHO/grain picks (downstream).
- **SV delta:** large — SV1→SV6 relocated the barrier, surfaced the precedent + the inconsistency, re-counted the gap, and right-sized the timing. Healthy.
- **Anchor diversity:** constraints (K1-K5), insights (I-ORPHAN/I-CREDENTIAL/I-ASYMMETRY/I-FOLD/I-PRESENCE-MATCH), structural points (S1-S3), principles (P1-P3), meaning-nodes — multi-type, multi-perspective. Diverse.
- **Failure modes checked:** Status-quo bias (didn't protect the self-contradicting data/code split); Premature stabilization (preserved the design-choice option-space, didn't force a mechanism); Anchor dominance (the asymmetry is strong but the orphans/right-sizing stand independently); Perspective blindness (Frame-exit + Phase/Calibration fired with surprises); Clean-resolution trap (every flag has a tested counter on structural grounds); Self-reference (n/a — product/architecture, not a discipline).
- **Verdict:** PROCEED to Decomposition.
