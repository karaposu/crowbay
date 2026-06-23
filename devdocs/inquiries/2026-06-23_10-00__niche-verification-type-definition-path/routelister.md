# Routelister — niche verification-type definition path (onward route-field)

## User Input

territory: `devdocs/inquiries/2026-06-23_10-00__niche-verification-type-definition-path/` (this inquiry's artifacts — `_branch.md` + the six discipline outputs). goal (from `_branch.md`): turn the niche verification-type definition path FRONTIER-INVESTIGATION into onward directions — the diagnosis (the asymmetry / the credential-precedent / the orphans-SoT), the thin/thick build ladder, the right-sized now-action, and the deferred clusters; the field is the deferred build pieces + the research frontiers + the consolidation. (The concluded post-critique model + the 13 candidate routes + RELATES-TO supplied in full.)

**Mode:** root / project-space (breadth). **Entry point:** fresh (no prior `_route.md` for this territory+goal). **Individuation note:** the thin-chain's pieces (require-by-vid parser / presence-JOIN / R6 bond / generic grant) are folded into the chain's `Touches` (manifestation-dump avoided); the presence-vs-value REFRAME is split out as its own epistemic identity (it is the understanding the chain *uses*, engageable independently — lean-to-split).

---

## Map Header

- **Identities (routes):** 11
- **High-Priority:** 3 (R1 request-log · R2 named-trigger · R11 consolidate-finding)
- **Essential-count (`core`):** 4 (R1 · R2 · R3 `core·@trigger` · R11)

## Route Index

| # | Direction | engagement-type | Priority | Essentiality | ✓ |
|---|---|---|---|---|---|
| R1 | Keep a written log of fielded niche requests (the now-action) | CONSOLIDATE | HIGH | core | |
| R2 | Name the demand trigger that flips deferred→now | CONSOLIDATE | HIGH | core | |
| R3 | Build the thin credential chain (when triggered) | DEVELOP | MED | core · @trigger | |
| R4 | Adopt presence-as-the-general-match (the matcher reframe) | REFRAME | MED | supporting | |
| R5 | Open the value-niche graduation (data-drive KNOWN_FIELDS) | INVESTIGATE-FRONTIER | LOW | supporting · @scale | |
| R6 | Resolve the orphan capabilities (leave / one-line-fix) | CONSOLIDATE | LOW | supporting | |
| R7 | Open the credential-with-values residual (D4) | INVESTIGATE-FRONTIER | LOW | peripheral | |
| R8 | Settle the verification-grain-vs-attribute-grain rule | CONSOLIDATE | LOW | supporting | |
| R9 | Open the gated mint-authority / WHO | INVESTIGATE-FRONTIER | LOW | peripheral · @scale | |
| R10 | Open the AI-extraction phase (training-set bootstrapping) | INVESTIGATE-FRONTIER | LOW | peripheral · @ai-phase | |
| R11 | Consolidate the finding (the CONCLUDE deliverable) | CONSOLIDATE | HIGH | core | |

---

## Route Records

### R1 — Keep a written log of fielded niche requests (the now-action)
- **engagement-type:** epistemic / CONSOLIDATE
- **Move:** aggregate every niche-verification request the founder fields (informally, in a text file) into one coherent record.
- **Lands:** a running notebook of `{requested verification, vertical, presence|value, date}` — the demand sensor + the AI-training seed — with ZERO feature built.
- **Touches:** a plain text/markdown file (no UI, no endpoint, no schema) · NOT a request-channel feature (Critique killed that as prematurity).
- **WHY:** logging the fielded requests locally is the cheapest possible demand-discovery, so the end goal gains the very signal that fires R2's trigger AND the bootstrapping data for R10 — without building anything ahead of demand.
- **Priority:** HIGH **Confidence:** HIGH **Essentiality:** core
- **Guidance Mode:** compact
  · "a notebook, not a feature — the solo founder IS the request channel today" (bc Critique right-sized the built sensor down to a log)
- **Depth-link:** none

### R2 — Name the demand trigger that flips deferred→now
- **engagement-type:** epistemic / CONSOLIDATE
- **Move:** consolidate the condition that converts the niche path from deferred to now into one named, observable fact.
- **Lands:** a stated trigger — "the first real non-demographic launcher requirement, or a deliberately-chosen launch vertical that needs one" — beneath which the do-nothing baseline holds.
- **WHY:** the whole right-sizing rests on a named trigger (without it "defer" has no exit), so the end goal gains a concrete demand-gate that tells the founder exactly when to start R3.
- **Priority:** HIGH **Confidence:** HIGH **Essentiality:** core
- **Guidance Mode:** compact
  · "feed the trigger from R1's log" (bc the notebook is the trigger's sensor)
- **Depth-link:** none

### R3 — Build the thin credential chain (when triggered)
- **engagement-type:** teleological / DEVELOP
- **Move:** build the ~4-touch credential path that lets a task require a presence-credential and matches users who hold it.
- **Lands:** a launcher can require e.g. `has_driver_licence`; the operator attests it; matching includes/excludes by holding — all without touching the schema or the operator UI.
- **Touches:** the `require-by-verification-id` parser in `Task.filters` · the presence-JOIN in `matching.sql_predicate`/`parse_filters` (does the user hold the verification) · the `constrained_fields` R6 bond (so the dashboard "required by tasks" sees it) · the generic attestation-grant in `verify_user` (generalize the hardcoded `identity_confirmed`→`_BASIC_IDENTITY` branch into "attest verification V").
- **WHY:** building the chain *only when the trigger fires* unblocks niche-credential filtering at minimal cost (reusing `basic_identity`'s keyless shape), so the end goal gains the actual capability the investigation maps — its coreness activates at @trigger, not now.
- **Priority:** MED **Confidence:** MED **Essentiality:** core · @trigger
- **Guidance Mode:** full
  · "reuse `basic_identity` as the credential template" (bc it is already the keyless presence shape — R4)
  · "do the presence-JOIN, not a value-parse" (bc credential match is `EXISTS(UserVerification)`, not a range)
  · "account the R6 bond explicitly" (bc 'bypass' bypasses the value-threading, NOT the bond — Critique's caveat)
  Meaning-gaps:
    - the require-by-vid `Task.filters` shape (a new basic_filter key vs a verification-id list) — mid — fixes the parser↔matcher contract
    - whether the editor renders keyless-attestation generically or special-cases `basic_identity` — low — a tiny UI check, deferrable
- **Depth-link:** none (decomposition's thin-chain is the design)

### R4 — Adopt presence-as-the-general-match (the matcher reframe)
- **engagement-type:** epistemic / REFRAME
- **Move:** reframe the matcher's mental model — presence-match ("is the user verified for X?") is the GENERAL case; demographic value-match (age>18, gender=f) is the elaborate SPECIAL case.
- **Lands:** a model in which the `KNOWN_FIELDS`/`parse_filters` threading wall is seen as an artifact of conflating presence with value — not a fundamental limit.
- **WHY:** adopting this reframe is what makes R3's bypass obvious and R5's restructure conceivable, so the end goal gains the lens under which the wall becomes bypassable rather than monolithic.
- **Priority:** MED **Confidence:** MED **Essentiality:** supporting
- **Guidance Mode:** compact
  · "this reframe is the understanding; R3 (bypass) and R5 (refactor) are its teleological uses" (bc the insight is engageable without building either)
- **Depth-link:** none (Innovation S2 is the root-level statement)

### R5 — Open the value-niche graduation (data-drive KNOWN_FIELDS)
- **engagement-type:** teleological / INVESTIGATE-FRONTIER
- **Move:** open the harder value-niche path — derive `KNOWN_FIELDS` + the field→verification map from `extraction_capabilities`, add the integrity constraint, and implement `advanced_filters` for value-ranges.
- **Lands:** new demographic-like attributes are addable as DATA (no per-niche code edit); the orphan/SoT problem is dissolved structurally; value-range task filters evaluate.
- **Touches:** `KNOWN_FIELDS` as a derived view (← `extraction_capabilities`) · a `non-matchable`-or-mapped integrity constraint · `advanced_filters` evaluation in `matching` · `constrained_fields`.
- **WHY:** this is the principled end-state that also serves R10, but it is a multi-surface refactor with no current users — so the end goal gains it only at @scale, as the value-niche graduation, never as a now-build.
- **Priority:** LOW **Confidence:** MED **Essentiality:** supporting · @scale
- **Guidance Mode:** compact
  · "gate this on a real VALUE-niche demand (from R1's log), not a credential one" (bc credentials go through R3, not here)
  Meaning-gaps:
    - whether `extraction_capabilities` is the right SoT vs a dedicated attribute-registry table — mid — sets the whole derivation's shape
- **Depth-link:** none

### R6 — Resolve the orphan capabilities (leave / one-line-fix)
- **engagement-type:** epistemic / CONSOLIDATE
- **Move:** bring the data/code halves into a consistent near-term state — either leave the orphans documented-as-latent, or a one-line seed fix (declare `location` in a proof's capabilities / mark `nationality`/`document_number` non-matchable).
- **Lands:** the `extraction_capabilities`↔`KNOWN_FIELDS` orphans (both directions) are a known, documented latent coupling rather than an unnoticed drift.
- **Touches:** `db/seed.py` `extraction_capabilities` · `attributes.KNOWN_FIELDS` (as the latent-mismatch note).
- **WHY:** acknowledging the orphans as latent (not fixing the matcher) keeps the SoT smell visible for R5 without over-engineering, so the end goal gains an honest record of the inconsistency at near-zero cost.
- **Priority:** LOW **Confidence:** HIGH **Essentiality:** supporting
- **Guidance Mode:** compact
  · "leave-or-one-line, NOT data-drive now" (bc Critique down-rated the SoT to latent; data-drive is R5)
- **Depth-link:** none

### R7 — Open the credential-with-values residual (D4)
- **engagement-type:** teleological / INVESTIGATE-FRONTIER
- **Move:** open the case where a credential ALSO carries values (a licence's class/expiry, a diploma's field/year) — pure-presence vs presence+values.
- **Lands:** a determination of whether the niche path stays pure-presence (R3) or needs value-attributes on a credential (pulling it toward R5's machinery).
- **WHY:** this residual decides whether some "credentials" are actually value-niches in disguise, so the end goal gains the boundary of R3's thin path — but only matters once a real such request appears.
- **Priority:** LOW **Confidence:** LOW **Essentiality:** peripheral
- **Guidance Mode:** compact
  · "most niche credentials are pure-presence; treat values as the exception that escalates to R5" (bc all 3 examples are presence)
- **Depth-link:** none

### R8 — Settle the verification-grain-vs-attribute-grain rule
- **engagement-type:** epistemic / CONSOLIDATE
- **Move:** consolidate the per-case rule for whether a niche becomes its own `VerificationType` or an attribute under an existing verification.
- **Lands:** a stated rule — independently-task-filterable → own `VerificationType` (`has_driver_licence`); record-fact → attribute under `basic_identity` (`nationality`).
- **WHY:** the grain choice shapes what R3/R5 actually define per niche, so the end goal gains a consistent modeling rule that prevents a verification-type sprawl — a quiet but reusable decision.
- **Priority:** LOW **Confidence:** MED **Essentiality:** supporting
- **Guidance Mode:** compact
  · "key the rule on 'is this independently filterable?'" (bc that is the structural discriminator)
- **Depth-link:** none

### R9 — Open the gated mint-authority / WHO
- **engagement-type:** teleological / INVESTIGATE-FRONTIER
- **Move:** open the definition-authority question — admin-mints (seed → a types-UI at graduation); launcher REQUESTS (R1) but does not auto-create; the mint is gated.
- **Lands:** a definition flow where the shared matching vocabulary is protected from launcher-minted junk/abuse.
- **WHY:** whoever mints types defines the vocabulary the whole market speaks, so the end goal gains a quality/abuse boundary — but it is only pressing once there is a runtime mint path (post-seed, @scale).
- **Priority:** LOW **Confidence:** MED **Essentiality:** peripheral · @scale
- **Guidance Mode:** compact
  · "launcher-requests-not-mints" (bc auto-mint pollutes the vocabulary — Innovation M6b)
- **Depth-link:** none

### R10 — Open the AI-extraction phase (training-set bootstrapping)
- **engagement-type:** teleological / INVESTIGATE-FRONTIER
- **Move:** open the AI-takeover direction — R1's logged requests + the operator's manual grants become the AI extractor's training set / what-to-extract registry.
- **Lands:** a path where the deferral's by-product (the request log + manual grants) bootstraps the eventual automated extraction.
- **WHY:** the end goal's later phase (AI extraction) gains its cheapest possible training seed from R1 — a far-future line of sight, hence peripheral · @ai-phase.
- **Priority:** LOW **Confidence:** LOW **Essentiality:** peripheral · @ai-phase
- **Guidance Mode:** compact
  · "this is why R1's log is worth keeping even pre-trigger" (bc the log doubles as the AI seed)
- **Depth-link:** none

### R11 — Consolidate the finding (the CONCLUDE deliverable)
- **engagement-type:** epistemic / CONSOLIDATE
- **Move:** aggregate the six discipline outputs into the finding — the diagnosis (asymmetry / credential-precedent / orphans-SoT), the thin/thick ladder, the log-not-build correction, and the inherited-commitments re-test.
- **Lands:** a single coherent finding.md that states the diagnosis + the right-sized now-action + the deferred ladder + the corrected inherited labels.
- **Touches:** `finding.md` · the `## Inherited Commitments Re-test` section (R10-outside-core / "3 couplings"-undercount / credential-retains-less).
- **WHY:** consolidation is the investigation's actual deliverable (INVESTIGATE-FRONTIER lands a finding, not a build), so the end goal gains its terminal artifact — the map others act on.
- **Priority:** HIGH **Confidence:** HIGH **Essentiality:** core
- **Guidance Mode:** full
  · "carry the log-not-build correction prominently" (bc it is Critique's sharpest right-sizing)
  · "include the Inherited Commitments Re-test" (bc the Synthesis Trigger requires it)
  Meaning-gaps:
    - how prominently to surface the value-niche/SoT graduation vs the credential now-path — low — a presentation choice, deferrable
- **Depth-link:** none

---

## Excluded (candidate-concepts considered + rejected, with reasons)

- **Build a niche-definition SCREEN** — not a route: Critique landed the screen as the least important part (the data layer + operator-grant already exist; the work is matching-side). Engaging it advances nothing the deferred matching work doesn't already gate.
- **Build the request-channel FEATURE (UI/endpoint) now** — KILLED by Critique as prematurity creeping back; the live now-route is R1 (a notebook), not a feature.
- **Launcher auto-mint types** — rejected (Innovation M6b + Critique): pollutes the shared matching vocabulary. The live route is R9 (gated mint, launcher-requests).
- **Parameterize the demographic value-matcher by hand (grow `KNOWN_FIELDS` manually)** — rejected (Innovation M6c): keeps the two-list SoT drift AND is the wrong cut (credentials need no value-match). The live routes are R3 (bypass) + R5 (data-drive).

---

## Telemetry

- **Mode:** root / project-space (breadth); **entry point:** fresh.
- **Identities enumerated:** 11 (+ 4 excluded with reasons). **By kind:** teleological 5 (R3 DEVELOP, R5/R7/R9/R10 INVESTIGATE-FRONTIER) · epistemic 6 (R1/R2/R6/R8/R11 CONSOLIDATE, R4 REFRAME).
- **High-priority:** 3 (R1/R2/R11). **Essential-count (`core`):** 4 (R1/R2/R3@trigger/R11). **Essentiality spread:** core 4 · supporting 4 (R4/R5/R6/R8) · peripheral 3 (R7/R9/R10).
- **Individuations made:** the thin-chain pieces folded into R3.Touches (anti manifestation-dump); the presence-vs-value reframe (R4) split from the bypass-as-build (R3) and the refactor (folded into R5) — lean-to-split on the genuinely-distinct epistemic insight. **Uncertain individuations:** R4-vs-R3 (the reframe vs its build use) — flagged, kept split. **Stale entries:** none (fresh index).
- **Convergence:** reached — territory swept at identity resolution; a re-sweep yields no new identities. **Frontier flags:** none (the deferred clusters are listed as routes, not drilled).
- **Failure modes checked:** LAYER 1 (Over-merge — avoided by lean-to-split R4; Under-coverage — all 13 candidates + the diagnosis covered; Wrong-grain — pieces folded to Touches; Goal-loss — goal-biased throughout; Type-misassignment — all 9 verbs checked against the membership test; Index-drift — fresh) · LAYER 2 (Selection-creep — attributive only, no winner picked; Process-coupling — no loop/control-flow state; Description-collapse — routes are prescriptive; Manifestation-dump — pieces in Touches not as routes). None observed.
- **Self-assessment verdict: PROCEED.**
