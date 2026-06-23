# Branch: compile-progress-and-mvp-roadmap

## Source Input

[The user's raw request, preserved verbatim. Also lives in `articulate_simple.md`'s `## User Input` section; both copies are authoritative for transcription audit.]

```text
compile what is done so far , and create 10-15 steps to launcahble MVP,
```

(Full CONTEXT — Crowdjump [the Telegram P2P task marketplace]; the two-part request [a current-state compile + a 10-15-step roadmap to launchable MVP]; the grounded current state [git+grep-confirmed this session: the money loop is now LARGELY BUILT — settlement/funding/commission/verdict/ledger services + tests, the admin dashboard, the capability/role layer, the attribute-verification + operator-extraction pipelines], which has INVERTED the framing of the two stale priors; the still-off flags [`SETTLEMENT_BACKEND="off"`, `PROOF_UPLOAD_ENABLED=False`, never-run-end-to-end]; the gap shifted from BUILD→ACTIVATE+PILOT+REAL-MONEY-FLOOR; the WHY motivations; the negative spec — was passed with the invocation and is treated as warm substrate.)

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-23_11-04__compile-progress-and-mvp-roadmap/articulate_simple.md`
- **Itemize count:** 2
- **Per-item identifiers:** `I1` (compile what is done so far) · `I2` (create 10-15 steps to launchable MVP)
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none (clean self-check, zero LAYER 1 fires; friction low-to-moderate)
- **Coupling note:** I1 (the compile) is the substrate I2 (the roadmap) sequences from — a dependency, not a unity; preserved as two items.

## Question

### Item I1 — "compile what is done so far"

*Literal statement (preserves the user's wording):* "compile what is done so far" — a status compilation of the project's current build state.

*What KINDS of ask the statement carries (MQ1 verdict-axis — preserved, not collapsed):*
- `the-deliverable-form` — a terse status TABLE (done / built-but-off / stubbed / absent, per subsystem, + the flags) vs a NARRATIVE progress review vs a RECONCILIATION of the stale prior roadmaps/reviews against the now-built code.
- `the-grain` — subsystem-level vs commit-level vs flag-level (what's on/off).
- `the-baseline` — compile-FROM-SCRATCH (survey the live code+git fresh) vs compile-AS-UPDATE (reconcile-and-correct the two stale prior reviews).

*What action-endpoints are plausible (MQ3 intent-axis WHAT — preserved):*
- `accurate-where-am-I` (a true current-state snapshot, correcting the stale reviews) **vs** `input-to-the-roadmap` (the compile is the substrate I2 sequences from) **vs** both.
- `the-correction-intent` — reveal the INVERSION (the money loop is now built; the gap moved to activation/pilot/floor) vs enumerate flatly. The inversion is likely load-bearing.

### Item I2 — "create 10-15 steps to launchable MVP"

*Literal statement:* "create 10-15 steps to launchable MVP" — a sequenced roadmap of 10-15 steps from now to a launchable MVP.

*What KINDS of ask the statement carries (MQ1 verdict-axis — preserved):*
- `the-endpoint` — "launchable MVP" = the POINTS PILOT (zero real money) vs the CONTROLLED REAL-MONEY launch (reached via a points-validated loop, per the prior MVP definition).
- `the-step-nature` — mostly ACTIVATION + PILOT + REAL-MONEY-FLOOR steps (the loop code largely exists) vs fresh BUILD steps (the stale framing). Grounding leans activation-not-build.
- `the-granularity` — 10 vs 15 steps.

*What action-endpoints are plausible (MQ3 intent-axis WHAT — preserved):*
- `a-sequenced-actionable-roadmap` (an ordered what-next list) **vs** `a-milestone-map` (grouped phases with a gate) **vs** both.
- `the-critical-path` — which steps block vs run parallel; whether to mark the spine explicitly.

## Goal

### Item I1 — the compile

**Deliverable shape (Deconstruct tuple):**
- **deliverable:** a current-state COMPILATION / status snapshot of the project's build state.
- **kinds:** a subsystem build-state map (built / built-but-off / stubbed / absent) + the flags + the reconciliation-against-the-stale-priors (the inversion).
- **bounds:** the actual Crowdjump code+git state at 2026-06-23. Excludes: reading stale priors as current; inheriting the money-loop-is-the-gap framing; a line-by-line audit.

**What motivations a good answer might serve (MultiDepth WHY-axis — preserved):**
- `accurate-self-location` — the founder needs a true "where am I"; the prior reviews are stale.
- `de-risk-the-roadmap` — the compile is the substrate the roadmap-half (I2) sequences from.
- `avoid-rebuilding` — knowing what's built prevents the roadmap from re-listing built work.

**Context downstream consumers need (MQ2 — preserved):** `verdict` = the live code+git state + the two stale priors + the MVP definition; `kinds` = the subsystems × the build-state axis × the flags; `stance` = ground in actual code (not stale priors); the framing has INVERTED; BUILT ≠ ON ≠ PROVEN.

**Negative spec (MQ4 exclusions):** NOT reading stale priors as current; NOT inheriting the money-loop-is-the-gap framing; NOT a line-by-line audit.

### Item I2 — the roadmap

**Deliverable shape (Deconstruct tuple):**
- **deliverable:** a sequenced 10-15-step ROADMAP.
- **kinds:** ordered steps, each with a *what* + *why* + a build-state tag (built / activate / new) + a critical-path-or-gate marker.
- **bounds:** from the current state to a launchable MVP (controlled real-money via points-first); scaling features excluded. Excludes: re-listing built work; scaling features; <10 or >15 steps.

**What motivations a good answer might serve (MultiDepth WHY-axis — preserved):**
- `actionable-path-to-launch` — a concrete what-next sequence to actually ship.
- `right-sizing` — don't over-scope; the solo-founder/pre-launch reality bounds "MVP."
- `momentum-from-the-built-state` — convert the now-built (but off) state into forward motion.

**Context downstream consumers need (MQ2 — preserved):** `verdict` = the now-built money-loop code + the prior roadmap's still-relevant tail (launch-stance, wallet, TON rail, legal floor, safety gate) + the still-off flags + I1's compile; `kinds` = activation × pilot × real-money-floor × the deferred clusters; `stance` = right-size; reconcile against live code; controlled real-money via points-first; scaling out; honor the 10-15 bound.

**Negative spec (MQ4 exclusions):** NOT re-listing built steps as unbuilt; NOT over-scoping with scaling features; NOT <10 or >15 steps; NOT ignoring the still-off flags.

## Considered Articulations

**Item I1 — the compile** (the variant-set; the pipeline operates over this set, not one chosen reading):
1. **The status table:** a subsystem-level table (done / built-but-off / stubbed / absent, per subsystem + the flags). *(terse-form)*
2. **The narrative review:** a prose progress review — where the project is, what's built, what's off, what's never run.
3. **The reconciliation:** an explicit reconciliation of the two stale prior roadmaps/reviews against the live code — which prior steps are now DONE, the inversion named as the headline. *(correction-form)*
4. **The hybrid:** a status table + a short "what changed since the last review" reconciliation note leading with the inversion. *(default reading)*

**Item I2 — the roadmap:**
1. **The flat updated roadmap:** a flat 10-15-step ordered list (each step: what + why + built/activate/new + gate), endpoint = controlled real-money launch via points-first.
2. **The milestone-grouped roadmap:** M1 = activate + the points pilot (zero money at risk); M2 = the real-money floor + launch — the launch-stance decision the gate between. *(milestone-form)*
3. **The points-pilot endpoint:** "launchable MVP" scoped to the proven POINTS PILOT only (real-money deferred); a shorter activation+pilot roadmap. *(narrower-endpoint)*
4. **The scope-breadth variant:** a roadmap that names the deferred clusters (clarifier, dispute path, niche verifications, AI pre-screen) as explicit out-of-scope-but-flagged steps, vs one holding them entirely out.
5. **The critical-path roadmap:** the blocking spine called out (activate → points pilot → launch-stance → TON rail → legal floor → launch), with parallel/optional steps marked off-path. *(critical-path-form)*

## Scope Check

**Item I1 (compile):** IN-scope (from bounds) — the live Crowdjump code+git state at 2026-06-23, as a subsystem build-state map + the flags + the reconciliation against the two stale priors. OUT-of-scope (from MQ4) — reading stale priors as current; inheriting the money-loop-is-the-gap framing; a line-by-line audit. **Question covers goal:** YES.

**Item I2 (roadmap):** IN-scope (from bounds) — a sequenced 10-15-step roadmap from the current state to a launchable MVP (controlled real-money via points-first), each step tagged build-state + gate. OUT-of-scope (from MQ4) — re-listing built work; scaling features (USDT / smart-contract escrow / auto-release / HA); <10 or >15 steps; ignoring the still-off flags. **Question covers goal:** YES.

**Cross-item coupling:** I1 feeds I2 (the compile is the roadmap's substrate). The two are sequenced, not merged — the pipeline produces both, with I1's reconciliation grounding I2's steps so no built work is re-listed.

**Specific-vs-pattern check:** the request names specific artifacts ("10-15 steps") and a specific state ("what is done so far"). These are the actual deliverables, not illustrations of a broader pattern — the inquiry addresses **exactly these two artifacts** (a current-state compile + a 10-15-step roadmap), grounded in this project's real state. Not a broader-pattern inquiry.

## Synthesis Trigger

This inquiry CONSOLIDATES prior outputs (and the live code) into a single compile + roadmap, and inherits their commitments — the MQ2 `verdict` sub-axis names them as required context. CONCLUDE will require the finding to carry an `## Inherited Commitments Re-test` section that names each commitment and either re-tests it with cited evidence (from the live code+git) or flags it inherited-without-re-test with a reason. Sensemaking and Critique are planned to do the actual re-testing — which is load-bearing here, because the central finding is that the priors are STALE.

Priors being synthesized / inherited:

- `devdocs/inquiries/2026-06-19_13-19__launchable-mvp-next-10-steps/finding.md` — the prior 10-step roadmap. **Commits to:** M1 (points loop, steps 1-6) + M2 (real-crypto, steps 7-10) + the safety gate (step 11); "step 1 [the SETTLEMENT_BACKEND flag] is the immediate next thing to build"; settlement is a genuinely-new automated build. Re-test: which of its steps are now DONE (the flag + settlement + funding + verdict are built per git), so the roadmap must START from a much later point.
- `devdocs/inquiries/2026-06-20_01-32__project-progress-gaps-priorities/finding.md` — the 2026-06-20 progress review. **Commits to:** "the money loop is the largest gap, only Step 1 built, prove settlement FIRST before the recording pipe"; the verdict-vs-attribute-verification disambiguation. Re-test: the "money loop is the gap" framing is STALE (the loop is now built) — confirm the inversion; the disambiguation likely still holds.
- The MVP definition (from `devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/finding.md`, carried via the prior roadmap). **Commits to:** "launchable MVP = the smallest end-to-end money loop; controlled real-money reached via a points-validated loop; scaling features out of scope." Re-test: confirm this definition still bounds I2's endpoint + scope.
- The verification + dashboard build state (from this session's inquiries: `2026-06-23_05-32__operator-verification-workflow-ux`, `2026-06-23_10-00__niche-verification-type-definition-path`, + the dashboard inquiries). **Commits to:** the operator-extraction workflow is built (R1-R8); the niche path is deferred; `PROOF_UPLOAD_ENABLED=False` gates the verification UX. Re-test: confirm these feed the compile's "verification" subsystem state.
- The live code+git state (grep+git-confirmed this session, treated as a settled-input prior). **Commits to:** settlement/funding/commission/verdict/ledger BUILT with tests; `SETTLEMENT_BACKEND="off"` / `PROOF_UPLOAD_ENABLED=False` / `CLARIFIER_BACKEND="off"` / `COMMISSION_RATE="0"`; never-run-end-to-end. Re-test: this is the ground truth the whole compile + roadmap rests on — re-confirm against the actual files in Sensemaking/Critique.
