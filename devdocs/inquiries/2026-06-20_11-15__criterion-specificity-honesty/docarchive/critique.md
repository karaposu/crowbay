# Critique — Calibrated Criterion-Generation

## User Input

```
_branch.md + all prior outputs. Evaluate the honesty architecture: per-slot calibrated criterion (C6b), cite-or-abstain / schema-forbids-ungrounded (C7/C4), three-party concreteness assembly (C1/C2), minimal-invariant (C3). Stress-test: does cite-or-abstain actually escape the circularity (the grounding check is itself an LLM judgment)? is per-slot structure over-engineered for launch? does the recording-supplies-concreteness re-introduce verdict-time judgment? does minimal-invariant under-specify (gameability)? Ground in the clarifier/LLM reality.
```

---

## (a) Dimensions + Weights

| Dim | What it asks | Weight |
|---|---|---|
| **D1 — Grounding** (external-anchor) | Matches the clarifier/LLM reality (⟨inferred⟩ syntax, LLM miscalibration)? | CRITICAL |
| **D2 — Honesty-efficacy** | Does the mechanism actually curb hallucination, given the grounding check is itself an LLM judgment? | CRITICAL |
| **D3 — Validatability / non-gameability** | Does a meta criterion stay judgeable AND not gameable? | CRITICAL |
| **D4 — Right-sized** | Is the per-slot structure appropriate for a manual launch? | HIGH |
| **D5 — Frame-premise: grounding-is-reliable** | Is cite-or-abstain reliable? are the grounding sources equal? | CRITICAL |
| **D6 — Coverage** | Handles the dynamic task space? | HIGH |

**Frame-premise test (D5).** Premises: **FP-a** grounding is more reliable than correctness-self-assessment; **FP-b** the recording reliably supplies the missing concreteness; **FP-c** per-slot calibration is the right representation. FP-a is the load-bearing one — prosecuted below.

---

## (b) Fitness Landscape

- **Viable:** a per-slot criterion where concreteness requires a *checkable, confirmable* source, meta is the minimal observable invariant, and the human/recording are the real backstops.
- **Dead:** any claim that grounding *eliminates* hallucination (the grounding check is itself LLM); any criterion that abstracts the *load-bearing* (gameable); any prose-only criterion that hides which specifics are inferred.
- **Boundary:** the full per-slot structured object (right at scale, maybe heavy at a manual launch); known-referent grounding (weaker than Launcher-text grounding).

---

## (c) Candidate Verdicts

### CANDIDATE 1 — Cite-or-abstain / "the schema forbids ungrounded concreteness" (C4 + C7)
**Prosecution (D2 + D5, the core):** This claims to break the circularity — but **the grounding check is itself an LLM judgment.** "Is this concrete value derivable from the Launcher's text?" is decided by the same model, which can hallucinate that the text supports a specific it doesn't, or claim a site is "known" when it isn't. Worse: the two grounding *sources are not equal* — **Launcher-text** grounding has an actual citable span (strong, confirmable), but **known-referent** grounding is the LLM's *parametric* knowledge — which is **exactly the unreliable thing the mechanism is trying to escape.** "Hallucination is un-representable" is too strong.
**Defense:** sourcing is genuinely *more checkable* than correctness — a provenance tag is **auditable and confirmable** in a way "trust me, it's right" is not; and the Launcher-confirm + the recording-at-verdict are real second checks.
**Collision:** **SURVIVE + REFINE.** Cite-or-abstain makes hallucination **harder, flagged, and confirmable — not impossible.** Two corrections: (i) "un-representable" → **"auditable + confirmable"**; the **Launcher's confirm and the recording are the actual guarantees**, grounding is the first filter. (ii) **The sources are not equal:** lean on **Launcher-text** grounding (citable); treat **known-referent** (parametric) grounding with suspicion — for an obscure target, *require* the Launcher to supply/confirm it rather than trust the LLM's "I know this site." This is the sharpest correction: the LLM's parametric "I know it" is the residual hallucination surface.

### CANDIDATE 2 — Per-slot structured criterion `{value, level, provenance}` (C6b)
**Prosecution (D4):** a full structured per-slot object is heavy for a **manual launch** where an operator just reads the criterion. The formalism may exceed what a one-operator launch needs.
**Defense:** calibration genuinely *is* per-slot (a concrete target + a meta path), and the clarifier's `⟨inferred⟩` placeholder is the structure half-built — so it's not invented.
**Collision:** **SURVIVE + REFINE (right-size).** The launch form is an **honest prose criterion that visibly marks inferred-vs-confirmed** (the `⟨...⟩` convention already does this — inferred specifics shown as confirmable placeholders); the **full structured per-slot object is the graduation** (when the verdict consumes the level programmatically). Same ladder as the proof-verdict checklist.

### CANDIDATE 3 — Three-party assembly / the recording supplies concreteness (C1 + C2)
**Prosecution (D3):** if a slot is meta ("a signup on <target>") and the **recording** supplies the concrete UI, then the **verdict** does the concrete matching at verdict-time — which is exactly the verdict-time judgment the frozen-criterion design tried to minimize. The more meta slots, the more the verdict leans on judgment.
**Defense:** the concreteness the LLM lacks genuinely *is* in the recording (the screen appears in the proof) and in the Launcher (the target) — distributing it to whoever holds it is correct; no single party needs it all.
**Collision:** **SURVIVE (caveat).** The division of epistemic labor is right, but it restates the meta-tension: **meta slots shift work to the verdict's judgment** → keep meta to the **genuinely-incidental** (the UI path), and ground the load-bearing (target, outcome) at post-time. Meta is the honest floor, not a license to under-specify.

### CANDIDATE 4 — Minimal-invariant ("as abstract as judgeable") (C3 + C8)
**Prosecution (D3, gameability):** abstracting too aggressively makes the criterion **gameable** — "show a signup on <target>" could be satisfied by a *fake/throwaway* signup, or a signup on the *wrong* page, or an un-real one. "Minimal" can slide into "under-specified."
**Defense:** over-specifying the *incidental* UI is the active risk for variable interfaces (a pixel-exact criterion is wrong for some Jumpers); contract/TDD confirm that pinning the outcome while leaving the method is correct design.
**Collision:** **SURVIVE + REFINE.** "Minimal-invariant" means **abstract the *incidental* to the floor — but keep the *load-bearing* concrete and non-gameable:** the **right target identity** and a **genuine outcome** (not just "a signup" but "a signup *on <target>* reaching a real authenticated state"). The risk to guard is **under-specifying the load-bearing**, not over-abstracting the incidental.

### CANDIDATE 5 — The overall "concrete-isn't-always-possible-and-that's-fine" resolution
**Prosecution:** is this just licensing vagueness?
**Collision:** **SURVIVE (HIGH).** No — it's disciplined: concrete where *grounded and load-bearing*, meta (observable invariant) where incidental/unknown, reject below the CJ-K4 floor. The user's instinct holds, sharpened by "the unknown UI is incidental, so its absence mostly doesn't matter."

---

## (d) Coverage Map

| Region | Status |
|---|---|
| Cite-or-abstain / schema-forbids | Evaluated — SURVIVE + REFINE (auditable-not-impossible; Launcher-text > known-referent) |
| Per-slot structured criterion | Evaluated — SURVIVE + REFINE (right-size: prose-marked launch → structured graduation) |
| Three-party assembly | Evaluated — SURVIVE (caveat: meta shifts work to the verdict → keep meta incidental) |
| Minimal-invariant | Evaluated — SURVIVE + REFINE (keep the load-bearing concrete/non-gameable) |
| The core resolution | Evaluated — SURVIVE (HIGH) |
| Unexplored | The empirical grounding-reliability rate (how often the LLM's "I know this site" is wrong) — measurable once it runs |

---

## (e) Signal — TERMINATE with the architecture + corrections

**Clean SURVIVE:** the core — **concretize the grounded load-bearing, abstract the incidental to the observable invariant, never fabricate; honesty is structural (cite-or-abstain + confirm + the recording), not self-assessed confidence.**

**The architecture, with corrections:**
1. **Per-slot calibration** `{value, level, provenance}` — calibration is per-slot, not per-criterion. **Right-sized:** honest prose marking inferred-vs-confirmed (`⟨...⟩`) at launch; the full structured object at graduation.
2. **Cite-or-abstain grounding**, but honest about its limit: it makes hallucination **auditable + confirmable, not impossible** — the **Launcher's confirm and the recording are the real guarantees.** **Sources are unequal:** Launcher-text grounding is strong; **known-referent (parametric LLM) grounding is the residual hallucination surface — for obscure targets, require the Launcher to supply/confirm rather than trust "I know this site."**
3. **Three-party concreteness assembly** — LLM grounds the outcome-invariant, Launcher grounds the target, the recording grounds the UI at verdict-time. Caveat: **meta slots shift work to the verdict** → keep meta to the genuinely-incidental.
4. **Minimal-invariant** — abstract the incidental to the floor, **but keep the load-bearing (right target + a genuine, non-gameable outcome) concrete.** The risk is under-specifying the load-bearing, not over-abstracting the incidental.

---

## Convergence Telemetry

- **Dimension coverage:** 6; D2/D3/D5 (critical) each discriminated.
- **Adversarial strength:** STRONG — FP-a (grounding-is-reliable) prosecuted hard, yielding the "auditable-not-impossible" + "Launcher-text > known-referent" corrections (the sharpest one — the LLM's parametric "I know it" is the residual surface); the gameability prosecution sharpened minimal-invariant; the meta-shifts-to-verdict tension named.
- **External-anchor:** SATISFIED — cites the clarifier's `⟨inferred⟩` syntax, LLM miscalibration, the normal-form slots, the recording. Not quarantined.
- **Landscape stability:** STABLE — one clean SURVIVE (the core resolution) + the architecture refined on four points.
- **Failure modes checked:** Rubber-Stamping (avoided — 4 REFINEs + caveats); Nitpicking (avoided — survivors kept on real strengths); Inherited-Frame Preservation (caught — FP-a "grounding is reliable" prosecuted, yielding the auditable-not-impossible + unequal-sources corrections); Wrong-Dimensions (D5 frame-premise added).
- **Verdict: PROCEED** — the honesty architecture is sound; the key correction is that **grounding reduces + audits hallucination but doesn't eliminate it** (the LLM's parametric "I know this site" is the residual surface → lean on Launcher-text + confirm + the recording), and the per-slot structure is a launch-prose → graduation-structured ladder.
