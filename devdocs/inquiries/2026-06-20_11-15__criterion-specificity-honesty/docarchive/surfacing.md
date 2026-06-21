# Surfacing — Criterion-Generation: specificity + honesty

## User Input

```
_branch.md + TERRITORY NOTE: mostly POSSIBILITY (the calibrated-criterion-generation design space) + ARTIFACT (the clarifier detection codes + the task-meta normal form). Surface the specificity levels + floor, the knowledge sources (+ the clarifier already asks), the invariant-targeting reframe, the honesty/calibration/anti-hallucination constraint, and the verdict-side per level. Center on: matching specificity to honestly-available knowledge.
```

**Mode:** dual (possibility-dominant + artifact) · **Entry:** signal-first · **Territory:** explicit-bounded.

---

## Traversal Trace

| # | Region | Item(s) | Relevance | Conf | Note |
|---|---|---|---|---|---|
| 1 | The propose-and-confirm loop (ALREADY BUILT) | `clarifier_registry.py` CJ-I2 (`proposal: "Target: ⟨inferred URL⟩?"` + `question: "paste the link"`), CJ-I3 (`"⟨derived action list⟩"` + "step by step?"), CJ-I4 (`"Done when: ⟨candidate end-states⟩"` + "what's visible on screen when complete?") | **core** | HIGH | THE find: the clarifier is *already* an LLM-proposes + Launcher-confirms loop — exactly the knowledge-source-routing the user wants. The design refines its PROPOSE half (calibrate it honestly) |
| 2 | The observability framing (ALREADY BUILT) | CJ-I4 question: *"What will be **visible on the Jumper's screen** when the task is complete?"* | **core** | HIGH | the criterion is already framed as on-RECORDING-observable — the right frame for a verdict-checkable bar |
| 3 | The verifiable-in-principle FLOOR (ALREADY BUILT) | CJ-K4 (GATE): *"has no on-screen moment a recording could show, so it can't be verified"* + transform-to-proxy | **core** | HIGH | the floor below which a too-vague (meta) criterion is rejected or transformed — the bottom of the specificity ladder |
| 4 | The self-contained constraint | CJ-K2 (GATE): "Jumpers work only from their own accounts" | **sub** | HIGH | the signup example must be the Jumper's OWN account (not the Launcher's creds) — bounds the example |
| P1 | SPECIFICITY LEVELS | L1 concrete-instance ("example.com/register, email filled, 'Create account' clicked, welcome shown") / L2 meta-pattern ("a signup completed on <target>: form filled+submitted, post-signup success state reached") / L3 too-vague→reject (CJ-K4) | **core** | HIGH | the ladder; L2 is the honest middle the user names |
| P2 | KNOWLEDGE SOURCES of concreteness | (a) LLM trained knowledge (popular sites) / (b) the Launcher's task text / (c) ASK the Launcher (the propose-confirm question) | **core** | HIGH | meta (L2) is the fallback only when ALL three fail; the Launcher is the BEST source for obscure sites (they know theirs) |
| P3 | INVARIANT-TARGETING (the reframe) | concretize the judging-LOAD-BEARING specifics (which target site; the outcome state) + abstract the INCIDENTAL (exact UI path, button color) | **core** | HIGH | the "unknown signup screen" is incidental; "an account was created on <target>" is the invariant — knowable from the general pattern without the UI |
| P4 | HONESTY / calibration / abstention (the governing constraint) | propose only confident specifics / abstain → ask-or-meta for unknowns / never fabricate / criterion carries its specificity-level + provenance | **core** | HIGH | the user's core: a confident-but-WRONG concrete criterion is the worst outcome (judges the Jumper against fabricated specifics) |
| P5 | The VERDICT-SIDE per level | concrete → check the specific steps; meta → check the INVARIANT ("did a signup happen on <target>?", a general judge can from the recording without the URL); the level tells the verdict how strict | **core** | HIGH | the meta level is judgeable but looser → more judge judgment |
| P6 | The anti-hallucination self-assessment problem | an LLM's *self-reported* confidence is itself unreliable (LLMs are confidently wrong) → honesty needs STRUCTURAL support, not just "the LLM says it's sure" | **core** | HIGH | a real tension for the honesty mechanism — surfaced for critique |
| P7 | The task normal form (the slots' specificity) | `[do action] on [target] until [observable end-state]` — `[target]`+`[end-state]` are the load-bearing slots; the criterion's concreteness = how concretely these are filled | **sub** | HIGH | the normal form already separates load-bearing (target/end-state) from incidental — supports invariant-targeting |

---

## State Summary

**Territory:** the calibrated-criterion-generation design space + the clarifier detection codes (CJ-I2/I3/I4/K2/K4) + the task-meta normal form.

**Coverage map:**
- The propose-and-confirm loop — **confirmed, already built** (CJ-I2/I3/I4 propose + ask).
- The observability framing + the floor — **confirmed, already built** (CJ-I4 "visible on screen", CJ-K4 gate).
- The specificity ladder (concrete / meta / reject) — **enumerated** (possibility), with the floor grounded in CJ-K4.
- The knowledge sources + invariant-targeting + honesty constraint + verdict-side — **enumerated** (possibility).

**Confirmed-absent regions:** no explicit *calibration / confidence / specificity-level* field on the criterion today (the proposals exist but don't carry "how sure / what level"); no explicit *meta-vs-concrete* distinction in the generated criterion.

**Concept-names (provenance → gloss):**
- `propose-and-confirm` (#1) — the existing LLM-infers + Launcher-confirms loop; the spine to refine.
- `observable-on-screen framing` (#2) — the criterion is already "what's visible on the recording."
- `verifiable-in-principle floor` (#3) — CJ-K4 rejects/transforms when nothing's observable.
- `specificity ladder` (P1) — concrete → meta → reject.
- `invariant-targeting` (P3) — concretize load-bearing, abstract incidental.
- `honest abstention` (P4) — propose-confident / ask-or-meta-for-unknown / never-fabricate.
- `calibration-unreliability` (P6) — the LLM's self-reported confidence can't be the sole honesty mechanism.

**Frontier flags (for sensemaking — surfaced, not interpreted):**
- F1 — The user's design is **NOT greenfield**: the clarifier is already a *propose-and-confirm* loop (LLM infers a target/action/end-state + asks the Launcher to confirm/paste), already framed as *on-screen-observable*, already floored by *verifiable-in-principle* (CJ-K4). The contribution is to **calibrate the PROPOSE half honestly** + name the **meta form** + make the **specificity-level explicit**.
- F2 — The **meta criterion = the task's observable INVARIANT** (concretize the load-bearing `[target]`/`[end-state]` slots, abstract the incidental UI). The normal form already separates these. The "unknown signup screen" is incidental; "an account created on <target>" is the invariant, knowable from the general pattern.
- F3 — The **Launcher is the best source** for obscure-task specifics (they know their own site); the propose-and-confirm loop should **lean on the Launcher to concretize**, with meta as the *fallback* when even the Launcher can't/won't. **Meta is the honest floor, not the goal** — it's looser, so it shifts more work to the verdict's judgment (the thing the frozen-criterion design tried to minimize).
- F4 — **Honesty can't rest on the LLM's self-reported confidence** (LLMs are confidently wrong). It needs *structural* support: the propose-and-confirm loop (the Launcher catches a wrong inference), and grounding (assert concrete specifics only when derivable from the Launcher's text or genuinely-known sites). A tension for critique.

**Workspace-populated:** `{populated: true, populated-at: 2026-06-20_11-18, extent: clarifier detection codes + normal form + the specificity-ladder/knowledge-source/invariant/honesty/verdict-side option-space all read}`

---

## Telemetry

- Mode: dual (possibility-dominant + artifact) · entry: signal-first
- Cycles: 3 regions (existing-mechanism / specificity-space / honesty-and-verdict) · items: ~12 · core: 9 · sub: 2
- Boundary-discovery: not fired (explicit-bounded)
- Convergence: reached (the design maps onto the existing propose-and-confirm loop; the option-space enumerated)
- Failure modes checked: Missed-relevance (CJ-I2/I3/I4 propose-and-confirm surfaced — the key one), Surfaced-irrelevance, Recency-Equates-Idleness (avoided)
- **Self-assessment: PROCEED** — the user's insight maps onto an already-built loop (F1); the meta-form (F2), the Launcher-leans (F3), and the calibration-unreliability tension (F4) are surfaced for sensemaking.
