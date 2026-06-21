# Route-Map — Onward Field: Calibrated Criterion-Generation

## User Input

```
territory: the inquiry's artifacts (_branch + articulate_simple/surfacing/sensemaking/decomposition/innovation/critique). goal: how criterion-generation calibrates specificity to honest knowledge (concrete/meta/reject; never hallucinate). Stabilized: concretize the grounded LOAD-BEARING (target, outcome-invariant), abstract the INCIDENTAL (UI path) to the observable invariant; honesty is STRUCTURAL (cite-or-abstain + Launcher-confirm + the recording), NOT self-assessed confidence — grounding makes hallucination auditable not impossible; Launcher-text grounding > known-referent (parametric); per-slot {value,level,provenance} (prose-marked at launch → structured at graduation); the recording supplies the concreteness the LLM lacks at verdict-time. Serve: what to build + in what order.
```

## Map Header

- **Identities (routes):** 11
- **High-priority:** 5 (R1, R2, R3, R4, R6)
- **Mode:** root / project-space (breadth) · **Entry:** fresh
- **The honesty core:** R2 (cite-or-abstain) + R4 (Launcher grounds the target) + R6 (distrust parametric "I know it") — grounding alone ≠ honesty; grounding + confirm + recording = honesty.

## Route Index

| # | Direction | grain | kind | engagement | Priority |
|---|---|---|---|---|---|
| R1 | The load-bearing vs incidental slot classifier | project | teleological | DEVELOP | **HIGH** |
| R2 | The cite-or-abstain grounding rule (concrete only with a source, else meta) | project | teleological | DEVELOP | **HIGH** |
| R3 | The per-slot {value, level, provenance} criterion representation | project | teleological | DEVELOP | **HIGH** |
| R4 | Lean on propose-and-confirm — require the Launcher to ground the target | project | teleological | DEEPEN | **HIGH** |
| R5 | The minimal-observable-invariant generation rule | project | epistemic | REFINE | MED |
| R6 | Distinguish grounding sources (Launcher-text strong vs parametric weak) | project | epistemic | REFINE | **HIGH** |
| R7 | The CJ-K4 floor + the gameability guard (load-bearing stays non-gameable) | project | epistemic | CONSOLIDATE | MED |
| R8 | The verdict reads the specificity-level (concrete→steps / meta→invariant) | project | teleological | DEEPEN | MED |
| R9 | Validate grounding-reliability empirically (how often is "I know this site" wrong?) | project | epistemic | TEST | MED |
| R10 | Per-target knowledge accretion (cold-meta → warm-concrete) | project | teleological | INVESTIGATE-FRONTIER | LOW |
| R11 | Progressive concretization (sharpen incidental from the first recording) | project | teleological | INVESTIGATE-FRONTIER | LOW |

---

## Per-Route Records

### R1 — The load-bearing vs incidental slot classifier
- **teleological · DEVELOP** — **Movement:** classify the normal-form slots — `[target]` + `[observable outcome]` = **load-bearing** (concretize); `[UI path]` = **incidental** (abstract). **WHY:** the move that makes "concretize the load-bearing, abstract the incidental" operational; it's what dissolves the "LLM can't know the screen" worry (the screen is incidental). **Priority HIGH · Confidence HIGH.**

### R2 — The cite-or-abstain grounding rule
- **teleological · DEVELOP** — **Movement:** a concrete slot value is asserted only with a **provenance source** (Launcher-text span / known-referent); ungrounded → **abstain to the meta invariant**. **WHY:** the RAG anti-hallucination pattern; the honesty core — makes fabrication a *schema-flagged* event, not a hope. **Priority HIGH · Confidence MED.**
  - Meaning-gaps: *the grounding check is itself an LLM judgment* — high — it makes hallucination auditable, NOT impossible (see R4/R6 backstops); *abstain threshold* — mid.

### R3 — The per-slot {value, level, provenance} representation
- **teleological · DEVELOP** — **Movement:** the criterion is a per-slot object, each slot carrying its value + specificity-level + provenance. **WHY:** calibration is **per-slot, not per-criterion** (concrete target + meta path coexist). **Priority HIGH · Confidence HIGH.**
  - Guidance (full): **right-size** — launch = honest **prose marking inferred-vs-confirmed** (reuse the clarifier's `⟨inferred⟩?` placeholder); the **structured object is the graduation** (when the verdict consumes the level programmatically).

### R4 — Lean on propose-and-confirm: require the Launcher to ground the target
- **teleological · DEEPEN** — **Movement:** refine the existing CJ-I2 (target) loop to **require the Launcher to supply/confirm an obscure target** rather than trust the LLM's parametric inference. **WHY:** the Launcher is the reliable source for their own obscure site; the propose-and-confirm loop is already built. **Priority HIGH · Confidence HIGH.**
  - Depth-signal: refines built code (`clarifier_registry.py` CJ-I2 propose+ask).

### R5 — The minimal-observable-invariant generation rule
- **epistemic · REFINE** — **Movement:** generate the **least-specific** criterion that still pins the load-bearing observable outcome; abstract the incidental. **WHY:** over-specifying variable UI is the active risk (a pixel-exact bar is wrong for some Jumpers); contract/TDD "specify outcome not method." **Priority MED · Confidence MED.**

### R6 — Distinguish grounding sources (Launcher-text strong vs parametric weak)
- **epistemic · REFINE** — **Movement:** treat **Launcher-text** grounding (citable) as strong and **known-referent / parametric** grounding ("I know this site") as the **residual hallucination surface** — for obscure targets, require Launcher confirmation. **WHY:** the sharpest critique correction — the LLM's parametric "I know it" is exactly the unreliable thing cite-or-abstain is meant to escape. **Priority HIGH · Confidence HIGH.**

### R7 — The CJ-K4 floor + the gameability guard
- **epistemic · CONSOLIDATE** — **Movement:** reject a criterion below the observable floor (CJ-K4, built); ensure the load-bearing isn't under-specified/gameable (a **real** outcome on the **right** target, not just "a signup"). **WHY:** "meta ≠ vague" needs both ends — observable enough AND not gameable. **Priority MED · Confidence MED.**

### R8 — The verdict reads the specificity-level
- **teleological · DEEPEN** — **Movement:** the level travels with the frozen criterion; the verdict judges concrete→check-steps, meta→check-invariant (looser). **WHY:** the interface to the verdict. **Priority MED · Confidence MED.**
  - Depth-link: `2026-06-20_02-05__proof-verdict-design/_route.md` (R1 criterion + R3 verdict-function) — this is the level-tag that inquiry's verdict consumes.

### R9 — Validate grounding-reliability empirically
- **epistemic · TEST** — **Movement:** measure how often the LLM's "I know this site / this is grounded" is actually wrong, across a real task spread. **WHY:** the whole honesty mechanism's trust rests on grounding-reliability; quantify the residual surface (R6) before relying on known-referent grounding. **Priority MED · Confidence MED.**

### R10 — Per-target knowledge accretion
- **teleological · INVESTIGATE-FRONTIER** — **Movement:** accumulate concrete knowledge per target over tasks (prior pastes + approved recordings) → cold-meta becomes warm-concrete. **WHY:** the envelope grows per-target; a target seen 50× is concretely known even if no LLM knew it. **Priority LOW** (needs volume).

### R11 — Progressive concretization
- **teleological · INVESTIGATE-FRONTIER** — **Movement:** sharpen *incidental* detail from the first Jumper's recording. **WHY:** useful for repeat tasks — but **bounded to incidental** (never loosen the outcome; bar-moving fairness risk). **Priority LOW** (deferred; bounded).

---

## Excluded (candidate-concepts considered, not routes)

| Candidate | Reason |
|---|---|
| Re-build the propose-and-confirm loop | Built (CJ-I2/I3/I4); the design REFINES it (R4) — engaging "rebuild" advances nothing. |
| The verdict itself | The proof-verdict inquiry's concern; this generation FEEDS it (R8 is the interface). |
| Trust the LLM's self-reported confidence as the honesty mechanism | Killed in sensemaking/critique (LLMs confidently wrong); honesty is structural. |

---

## Telemetry

- Mode: root / project-space (breadth) · entry: fresh
- Identities: 11 · teleological: 6 · epistemic: 5 (R5/R6 REFINE, R7 CONSOLIDATE, R9 TEST) · high-priority: 5
- Individuations: R2 (cite-or-abstain rule) split from R6 (source-strength distinction) — the rule vs the source-calibration are distinct; R6 split because it's the sharpest critique correction (parametric grounding = residual surface), not folded into R2; R9 (validate-reliability) split from R2 (the TEST of the mechanism vs building it). Lean-to-split honored.
- Cross-inquiry depth-link: R8 → proof-verdict R1/R3 (the level the verdict consumes).
- Stale: none (fresh). Convergence: reached. Frontier flags: R9 is the open-question route (grounding-reliability is the mechanism's empirical trust).
- Failure modes checked: Over-merge (R2/R6/R9 kept distinct); Wrong-grain (identities); Goal-loss (every route biased to the honest-calibration goal); Selection-creep (no winner picked); Process-coupling (no control-flow moves).
- **Self-assessment: PROCEED** — the onward field is typed, goal-biased, centered on the honesty core (R2+R4+R6) with its empirical validation (R9).
