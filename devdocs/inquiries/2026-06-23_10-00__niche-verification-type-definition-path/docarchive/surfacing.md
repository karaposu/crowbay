# Surfacing — niche verification-type definition path

## User Input

territory: `devdocs/inquiries/2026-06-23_10-00__niche-verification-type-definition-path/_branch.md` (+ consume `articulate_simple.md`). STRUCTURAL + PROCESS layer — surface the facets/dimensions/tensions/frontier of the niche verification-type definition path frontier-investigation (INVESTIGATE-FRONTIER: shape + barrier + whether/when, NOT build). Preserve the openness (the center / the generalization mechanism / the attribute KIND / the whether-when). Grounded code substrate (the extensible `*Type` data layer; the 4-demographic hardcoded code layer: `KNOWN_FIELDS` / `_FIELD_VERIFICATION` / `matching.parse_filters`; the two sharp facts — orphan capabilities both directions; `basic_identity` is already a credential-KIND). Save to the inquiry folder.

## Mode + Entry Point + Territory

- **Mode:** `possibility`-dominant, `artifact`-grounded — the items are candidate design-facets of the frontier, each anchored on a confirmed code fact where one exists. (All facets are possibility-mode candidates → `recency annotation: {source: none, value: null}`; code provenance is carried in the gloss, not as an mtime.)
- **Entry point:** `signal-first` (purpose given by `_branch.md`).
- **Territory:** `abstract-bounded` → Boundary-discovery sub-phase SKIPPED.
- **Convergence posture:** lean-to-inclusion (asymmetric-failure principle); tag widely, suppress only HIGH-confidence rejections.

---

## Workspace Work-Product — the surfaced facet inventory

Per-facet: `[id] tag/confidence — facet (gloss/provenance)`. Tags: **core** / **sub** / **side** / **umbrella**.

### Region A — The data layer (extensible, as-is)

- `A1` **sub**/HIGH — **ProofType is rich + extensible:** `proof_name`, `proof_category`, `extraction_capabilities` (a DATA list of attribute names a proof yields), `file_requirements`, `description`. A new proof type is pure data. (db/models/verification.py; seeded in db/seed.py)
- `A2` **sub**/HIGH — **VerificationType is pure data:** `verification_name`, `tier`, `description`, `expires_after_days`. A new verification is one seed row. (db/seed.py VERIFICATION_TYPES)
- `A3` **sub**/HIGH — **VerificationProofRequirement carries the logic-as-data:** `proof_type↔verification`, `is_mandatory`, `alternative_group` (None=AND / same-number=OR). The "what proofs satisfy this verification" relation is already data-driven. (db/seed.py REQUIREMENTS)
- `A4` **core**/HIGH — **The add-path is seed-only TODAY:** `*Type` rows are added ONLY via `db/seed.py` (a code-deploy + `make seed`). There is NO admin-UI and NO launcher path to mint a type at runtime. The data layer is extensible but the *operational* definition path is "edit the seed + redeploy." (db/seed.py docstring)
- `A5` **core**/HIGH — **`'credential'` is ALREADY a valid `proof_category` but UNUSED:** the schema admits document / biometric / **credential**, yet only document (`government_id_photo`) + biometric (`selfie_video`) are seeded. The credential category is a latent, pre-declared slot waiting for its first member (a marriage cert, a diploma, a licence). (proof_category enum vs seeded set)

### Region B — The hardcoded code couplings (the wall)

- `B1` **core**/HIGH — **`KNOWN_FIELDS` is a frozen 4-tuple:** `(location_country, location_city, birth_date, gender)` — "the contract between verification + matching." Any attribute outside this tuple is invisible to the snapshot/matching machinery. (services/attributes.py:26)
- `B2` **core**/HIGH — **`_FIELD_VERIFICATION` is a hardcoded field→verification map:** `{birth_date→age_verification, gender→gender_verification, country/city→location_verification}`. A new attribute has no verification to grant unless this dict is edited. (services/verification.py:39)
- `B3` **core**/HIGH — **`matching.parse_filters` reads ONLY `basic_filters` = gender / age_range / location_filter:** the task-side matcher is hardcoded to the same 3 demographic dimensions. (services/matching.py:66)
- `B4` **core**/HIGH — **`advanced_filters` is DEFERRED (`WARN_ADVANCED`):** any non-demographic task requirement lands in `advanced_filters`, which is appended-as-a-warning and NOT parsed/evaluated. The task-side door is explicitly stubbed. (services/matching.py:34,72)
- `B5` **sub**/HIGH — **`sql_predicate` + `constrained_fields` are also 4-bound:** the live matcher (`sql_predicate`) and the R6 inverted task-bond (`constrained_fields`) both enumerate only the 4 demographic fields. The inverted-bond (built this session) inherits the same wall. (services/matching.py:122,157)
- `B6` **sub**/HIGH — **`attribute_keys_for` (the editor's key-list) is the map's reverse:** the dashboard extraction editor shows keys per verification by reversing `_FIELD_VERIFICATION`; a credential verification reverses to `[]` (no keys) — exactly like `basic_identity`. (services/verification.py:56)

### Region C — The orphan capabilities (the data/code inconsistency — the reframe)

- `C1` **core**/HIGH — **FORWARD orphans (data declares, code can't thread):** `government_id_photo.extraction_capabilities` already lists `full_name, nationality, document_number`; `selfie_video` lists `face_embedding, age_estimate, gender_estimate, liveness_score`. Only `birth_date/gender` are threaded into `KNOWN_FIELDS`+`_FIELD_VERIFICATION`. The rest are declared-as-DATA, un-threaded-in-CODE. (db/seed.py:20,33 vs services/attributes.py:26)
- `C2` **core**/HIGH — **INVERSE orphans (code threads, data doesn't declare):** `location_country/location_city` ARE in `KNOWN_FIELDS`+`_FIELD_VERIFICATION` (→`location_verification`) yet appear in NO proof's `extraction_capabilities`. Threaded-in-CODE, un-declared-in-DATA. (services/attributes.py:26 vs db/seed.py)
- `C3` **core**/HIGH — **THE REFRAME: neither half is source-of-truth.** Orphans both directions prove the data layer and the code layer disagree TODAY. A niche verification (`has_driver_licence`) is the SAME shape as `nationality`/`document_number` — an orphan already sitting in the seed. The niche-path problem is not hypothetical; it is the existing inconsistency, named.
- `C4` **side**/MED — **A third capability category — biometric ESTIMATES:** `age_estimate, gender_estimate, liveness_score, face_embedding` are derived/probabilistic, not extracted record-values. They hint the attribute taxonomy is wider than value-vs-presence (there's also derived/scored). (db/seed.py:33)

### Region D — The attribute-KIND axis

- `D1` **core**/HIGH — **Demographic VALUE-attribute:** `birth_date / gender / location` — a value extracted, stored (`VerificationData.field_value`), and matched by equality/range. The current 4 are all this kind. (services/attributes.py)
- `D2` **core**/HIGH — **Credential PRESENCE-attribute (`has_X`):** `has_driver_licence / is_married / has_university_diploma` — boolean "you have it or not." Matched by presence, not value. Extraction = an attestation, not a parsed value.
- `D3` **core**/HIGH — **THE PRECEDENT: `basic_identity` is ALREADY a credential-KIND.** It is keyless (`attribute_keys_for(basic_identity) == []`), granted by the `identity_confirmed: bool` ATTESTATION, carries no demographic value. A niche credential generalizes THIS existing pattern, not the demographic value-matcher. (services/verification.py:45,187)
- `D4` **sub**/MED — **The residual — credentials also carry VALUES:** a driver licence has number/class/expiry; a diploma has institution/field/year. Is the niche path pure-presence (`has_driver_licence: true`) or presence+values (`+ licence_class: C`)? Pure-presence is the minimal cut; values reopen the demographic-matcher problem for the credential's own fields.
- `D5` **sub**/MED — **A possible THIRD kind — identity-FACT attributes:** `full_name / nationality / document_number` are values but NOT demographic-filterable in any obvious task sense; they're record/KYC facts. They may belong to `basic_identity` (attested) rather than to a filterable verification — i.e. not every orphan wants to become a matchable attribute.

### Region E — The WHO / definition flow

- `E1` **core**/HIGH — **admin-via-seed (TODAY):** the founder edits `db/seed.py` + redeploys + `make seed`. Zero new surface; high friction; fine at solo-founder scale. (the current path)
- `E2` **core**/MED — **admin-via-types-UI:** a dashboard screen to CRUD `*Type` rows at runtime. Removes the redeploy; adds an admin surface (and reuses the just-built admin read-view conventions).
- `E3` **core**/MED — **launcher-at-task-creation (auto-create):** a launcher names a requirement ("needs a driver's licence") and the type is minted on the fly. Lowest friction for the launcher; highest abuse/quality surface (see I4).
- `E4` **core**/MED — **data-driven (the `*Type` tables DRIVE matching+extraction):** no "who mints" question per se — the code reads the attribute↔verification map + the filter-eval FROM the data, so seeding a type is sufficient and the code never needs editing. (the structural generalization)
- `E5` **side**/MED — **the mint-authority is a trust boundary:** whoever can create a verification-type can create the vocabulary the whole matching market speaks. Coupled to I4 (abuse) + the reputation/anti-gaming stance.

### Region F — The task-side expression (the matching wall)

- `F1` **sub**/HIGH — **implement `advanced_filters`:** un-stub the deferred branch so a task can express a non-demographic requirement. The most direct un-blocking of B4. (services/matching.py:72)
- `F2` **sub**/MED — **extend `basic_filters` with a new kind:** add e.g. a `credentials: [has_driver_licence]` basic-filter key the parser understands. Keeps the basic/advanced split; grows the basic vocabulary.
- `F3` **sub**/MED — **require-by-VERIFICATION-id on `Task.filters`:** instead of attribute-level filters, a task says "requires `location_verification`" / "requires `has_driver_licence`" directly — bypasses the attribute↔verification indirection for credentials (which have no value to filter on anyway).
- `F4` **sub**/HIGH — **the inverted bond must learn the new attribute too:** `constrained_fields` (the R6 task-bond) needs the new attribute/verification or the dashboard "required by tasks" stays blind to niche requirements. Couples the task-side to the operator-side. (services/matching.py:122)
- `F5` **core**/HIGH — **credential matching is STRUCTURALLY SIMPLER:** matching `has_driver_licence` = "does the user hold `driver_licence_verification`?" (a presence/JOIN check), not a value parse+range. So the task-side wall is THINNER for credentials than the deferred advanced-value-filters imply.

### Region G — The generalization mechanism

- `G1` **sub**/MED — **parameterize the demographic matcher:** grow `KNOWN_FIELDS` + `_FIELD_VERIFICATION` + `parse_filters` to N attributes. The patch reading — un-hardcode by enlarging the hardcoded set. Works; doesn't fix the data/code SoT split (C3).
- `G2` **core**/HIGH — **data-drive the maps from the `*Type` tables:** derive the attribute↔verification map + the editor keys + the filter-eval FROM `VerificationProofRequirement` + `extraction_capabilities` + a new attribute-spec, so code stops enumerating demographics. The structural cut; resolves the orphans by making DATA the SoT.
- `G3` **core**/HIGH — **introduce a credential-KIND (generalize `basic_identity`):** add presence-verifications as first-class — keyless, attestation-granted, presence-matched — exactly extending `basic_identity`'s existing shape. The cleanest cut for the 3 examples (all presence); leaves the demographic value-matcher untouched.
- `G4` **sub**/MED — **the hybrid:** credential-KIND (G3) for presence verifications + data-driven threading (G2) for the attribute registry. Plausibly the real target: a small KIND distinction + a data-driven registry.
- `G5` **core**/HIGH — **the write-side may need ZERO generalization:** `verify_user(attributes: dict, identity_confirmed: bool)` is ALREADY KIND-agnostic — it batches arbitrary keys + an attestation bool. A credential grant is just another keyless attestation through the same function. So the extraction-WRITE is not part of the wall. (services/verification.py:161)

### Region H — The whether/when (right-sizing)

- `H1` **core**/MED — **now-need reading:** a real launcher wants "drivers with a licence" / "married users" at launch; without the path their task can't be expressed → a concrete unblock.
- `H2` **core**/HIGH — **scale-graduation reading:** the demographic 4-set (age/gender/location) + `basic_identity` covers the overwhelming majority of early task filtering; niche requirements are rare until volume/verticalization. Defer until demand is real.
- `H3` **core**/HIGH — **the NAMED TRIGGER that flips deferred→now:** the first real launcher request for a non-demographic requirement (or a chosen vertical that needs one). Until then, the seed-by-hand fallback (H5) absorbs the rare case.
- `H4` **sub**/MED — **the minimal-now vs full-later split:** smallest unblock = seed ONE credential type + grant it via the existing keyless attestation + require-by-verification-id on the task (F3). Full-later = the data-driven registry (G2) + advanced_filters (F1) + an admin/launcher UI (E2/E3).
- `H5` **sub**/HIGH — **the do-nothing/manual fallback:** when a niche request arrives, the founder hand-seeds the type (A4) + manually grants it. Viable at solo scale; the honest "right-sized" baseline the investigation must beat to justify any build.

### Region I — Cross-cutting tensions / frontier flags

- `I1` **core**/HIGH — **THE ASYMMETRY: extraction is KIND-agnostic, matching is not.** The wall is NOT the operator extraction-write (G5) — it's the matching + the attribute↔verification threading (B1–B4). The barrier sits on the task/matching side, not the verification-capture side. (the load-bearing relocation)
- `I2` **core**/MED — **single-source-of-truth is unresolved:** the orphans (C3) prove the data and code disagree. ANY generalization must pick a SoT (data-driven G2 picks data; parameterize G1 keeps code). The investigation can't stay neutral on this if it recommends a mechanism.
- `I3` **side**/HIGH — **data-minimization is CONSISTENT + maybe stronger for credentials:** a credential proof's bytes still encrypt at rest (settled stance). But a credential may need LESS retained data — just the presence attestation, not the document's values — so the credential-KIND may strengthen minimization, not strain it. (settled: [[proof-uploading-design]])
- `I4` **side**/MED — **launcher-minted types = an abuse/quality surface:** if E3, a launcher could mint junk/abusive verification-types; the market vocabulary degrades. Couples to E5 + the reputation/anti-gaming stance ([[criterion-generation-honesty]]).
- `I5` **sub**/MED — **verification-grain vs attribute-grain:** does a niche need a new VerificationType, or just a new attribute under an existing one? `has_driver_licence` is cleanly its own verification; `nationality` might just be an attribute under `basic_identity`. The grain choice differs per case (couples D5).
- `I6` **sub**/MED — **the credential FOLD is 1:1 (simpler than the id's 1:many):** `marriage_certificate` ProofType → `is_married` attribute → `is_married` verification — a clean 1:1:1 chain, unlike `government_id_photo` → {birth_date, gender, …} → {age, gender, location} (1:many:many). Credentials are the EASY case of the proof↔verification↔attribute fold.

---

## Thin Artifact

### Traversal Trace

| # | Region | Item ids | Relevance (dominant) | Confidence | Note | Recency |
|---|--------|----------|---------------------|------------|------|---------|
| 1 | A — data layer | A1,A2,A3,A4,A5 | sub (A4,A5 core) | HIGH | extensible-as-data; add-path seed-only; `credential` category pre-declared+unused | none/null |
| 2 | B — hardcoded couplings | B1,B2,B3,B4,B5,B6 | core | HIGH | the wall: 4-tuple + map + parser + deferred-advanced | none/null |
| 3 | C — orphan capabilities | C1,C2,C3,C4 | core | HIGH/MED | the reframe — neither half is SoT; niche = existing orphan shape | none/null |
| 4 | D — attribute KIND | D1,D2,D3,D4,D5 | core | HIGH/MED | value vs presence; `basic_identity` is already credential-KIND | none/null |
| 5 | E — the WHO | E1,E2,E3,E4,E5 | core (E5 side) | HIGH/MED | seed / admin-UI / launcher-auto / data-driven + mint-authority | none/null |
| 6 | F — task-side | F1,F2,F3,F4,F5 | sub (F5 core) | HIGH/MED | advanced_filters / new basic / require-by-vid; credential match is simpler | none/null |
| 7 | G — mechanism | G1,G2,G3,G4,G5 | core (G1,G4 sub) | HIGH/MED | parameterize / data-drive / credential-KIND / hybrid; write needs ~zero | none/null |
| 8 | H — whether/when | H1,H2,H3,H4,H5 | core (H4,H5 sub) | HIGH/MED | now vs graduation; the trigger; minimal-now; do-nothing baseline | none/null |
| 9 | I — cross-cutting | I1,I2,I3,I4,I5,I6 | core (I3,I4,I5,I6 sub/side) | HIGH/MED | the asymmetry (wall=matching not extraction); SoT; minimization; abuse; grain; the 1:1 fold | none/null |

### State Summary

- **Territory echo:** the niche verification-type definition path frontier (the extensible `*Type` data layer + the 4-demographic hardcoded code layer + the task-side), bounded by `_branch.md`'s Question/Goal/Scope.
- **Purpose echo:** surface the facets of the frontier-investigation (definition path / structural barrier / WHO / attribute-KIND / generalization mechanism / whether-when), preserving openness; feed Sensemaking's anchors + frontier flags.
- **Coverage map:**
  - A data layer — **confirmed** (read seed.py + models). Aggregate: grounding (sub), with 2 core (seed-only path, unused `credential` category).
  - B hardcoded couplings — **confirmed** (read attributes/verification/matching). Aggregate: **core** (the wall).
  - C orphan capabilities — **confirmed** (cross-checked seed vs KNOWN_FIELDS). Aggregate: **core** (the reframe).
  - D attribute KIND — **confirmed** (basic_identity precedent verified in code). Aggregate: **core**.
  - E the WHO — **scanned** (possibility-space; 4 options + abuse). Aggregate: **core**.
  - F task-side — **scanned** (possibility-space anchored on parse_filters). Aggregate: sub, with F5 core.
  - G mechanism — **scanned** (possibility-space anchored on verify_user/maps). Aggregate: **core**.
  - H whether/when — **scanned** (possibility-space). Aggregate: **core**.
  - I cross-cutting — **inferred** (tensions across A–H). Aggregate: **core** (I1 the asymmetry).
- **Confirmed-absent regions:** none. (No region traversed came back empty; the frontier is dense. One deliberately-out-of-scope adjacency NOT surfaced as a facet: the extraction-UX internals — settled R1–R8, excluded per `_branch.md` MQ4.)
- **Concept-names list:**
  - `orphan capability` (coined) — an attribute declared in `extraction_capabilities` but un-threaded in `KNOWN_FIELDS`/`_FIELD_VERIFICATION` (forward), or vice-versa (inverse). prov: trace 3.
  - `credential-KIND` (coined) — a keyless presence/attestation verification (`has_X`), the `basic_identity` shape. prov: trace 4.
  - `the asymmetry` (coined) — extraction-write is KIND-agnostic; the wall is matching+threading. prov: trace 9 (I1).
  - `the named trigger` (structural-reference) — the first real launcher non-demographic request that flips deferred→now. prov: trace 8 (H3).
  - `seed-only add-path` (structural-reference, db/seed.py) — the current operational definition path. prov: trace 1 (A4).
  - `the 1:1 fold` (coined) — a credential's clean proof→attribute→verification chain vs the id's 1:many. prov: trace 9 (I6).
  - `data-driven SoT` (structural-reference) — making the `*Type` tables the source of truth for matching+extraction. prov: trace 7 (G2).
- **Recency distribution:** all regions `{no-mtime-count: ALL, total-items: 49}` — possibility-mode facets, no filesystem backing; code provenance carried in glosses, never used to weight relevance.
- **Workspace-populated status:** `{populated: true, populated-at: 2026-06-23_10-08, extent: 9 regions / 49 facets tagged}`.

---

## Frontier — open questions for downstream (Sensemaking resolves these)

- **F-1 — WHERE is the barrier? (the load-bearing reframe):** is the wall the operator extraction-write, or the matching+threading? (Surfaced answer leans I1/G5: extraction is KIND-agnostic; the wall is `KNOWN_FIELDS`/`_FIELD_VERIFICATION`/`parse_filters` + deferred `advanced_filters`.) Sensemaking should LAND this — it relocates the whole investigation.
- **F-2 — WHICH generalization mechanism?** parameterize (G1) / data-drive from `*Type` (G2) / credential-KIND extending `basic_identity` (G3) / hybrid (G4). Preserved open.
- **F-3 — WHICH attribute-KIND taxonomy?** is it 2 kinds (value/presence) or more (value / presence / identity-fact / biometric-estimate — D1/D2/D5/C4)? Does the niche path cover pure-presence only, or presence+values (D4)?
- **F-4 — WHO defines a niche type?** seed (E1) / admin-UI (E2) / launcher-auto (E3) / data-driven-so-seed-suffices (E4) — and the mint-authority/abuse boundary (E5/I4).
- **F-5 — the TASK-SIDE expression:** advanced_filters (F1) / new basic_filter (F2) / require-by-verification-id (F3); note credentials match by presence (F5), thinner than value-filters.
- **F-6 — WHETHER/WHEN + the trigger:** now-need (H1) vs scale-graduation (H2); the named trigger (H3); the minimal-now (H4) vs the do-nothing/hand-seed baseline (H5) that any build must beat.
- **F-7 — single-source-of-truth:** the orphans (C3/I2) prove data+code disagree; a recommended mechanism must pick a SoT.
- **F-8 — verification-grain vs attribute-grain:** new VerificationType vs new attribute under an existing one (I5/D5); per-case (a licence = own verification; nationality = maybe a `basic_identity` attribute).

---

## Self-Assessment + Telemetry

- **Verdict:** **PROCEED** — territory exhaustively traversed at this resolution; no item filtered at uncertain-relevance level; no LAYER 1 failure-mode flag raised (no workspace-overload; no territory-mis-binding; the one out-of-scope adjacency — extraction-UX internals — was correctly suppressed per `_branch.md` MQ4, a HIGH-confidence rejection, not a missed-relevance).
- **Telemetry:** mode=possibility (artifact-grounded); entry=signal-first; cycles=9 (one per region); items enumerated=49; tags — core=27, sub=17, side=5, umbrella=0; sub-phase fired=no; convergence=met; workspace-overload=not fired; failure-modes checked=[Missed-relevance, Surfaced-irrelevance, Over-coverage, Territory-mis-binding, Workspace-overload, Interpretive-overstep, Purpose-loss]; items_with_mtime=0 / items_without_mtime=49 (possibility-mode); 8 frontier flags emitted for Sensemaking.
- **Note on Interpretive-overstep (LAYER 2):** the facets name + tag + adjoin (e.g. "C3 reframes the barrier"); they STOP short of building the cross-facet stable structure (the grain spine, the resolved mechanism, the anchored model). That interpretive work is Sensemaking's — preserved as F-1…F-8, not pre-resolved here.
