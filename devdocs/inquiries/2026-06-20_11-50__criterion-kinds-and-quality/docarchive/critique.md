# Critique — Criterion Kinds + Reconciliation

## User Input

```
_branch.md + all prior outputs. Evaluate: the 3-axis kind model, the synthesis re-test (3 HOLD / 6 REFINE / 0 BREAK), and the innovation — the 3-route verdict dispatcher (mechanical→auto / semantic→rubric / negative→reputation), the reputation-fills-F4 claim, the write-then-run rubric. Stress-test: is "0 BREAK" too comfortable? does reputation actually solve anti-gaming (cold-start? circularity)? is the kind→route map 1:1? is this over-engineered for a manual launch? Ground in the priors + code.
```

---

## (a) Dimensions + Weights

| Dim | What it asks | Weight |
|---|---|---|
| **D1 — Grounding** (external-anchor) | Matches the prior findings + the code (CJ-K4 transform, the per-slot object)? | CRITICAL |
| **D2 — Synthesis-correctness** | Is "0 BREAK" right — does anything actually break, or is it under-claimed? | CRITICAL |
| **D3 — F4-fill efficacy** | Does reputation actually solve anti-gaming (cold-start, circularity)? | CRITICAL |
| **D4 — Right-sized** | Is the 3-route dispatcher + reputation over-engineered for a manual launch? | HIGH |
| **D5 — Frame-premise** | Do "the priors hold" + "reputation fills F4" hold? | CRITICAL |
| **D6 — Coverage** | Does the 3-route model cover the 9-kind space cleanly? | HIGH |

**Frame-premise test (D5).** Premises: **FP-a** the prior spines are right (re-confirmed across two prior inquiries); **FP-b** reputation fills the negative-kind gap; **FP-c** kind→route is clean. FP-b is the load-bearing one — prosecuted below.

---

## (b) Fitness Landscape

- **Viable:** a kind *typology* that improves criterion-generation + a *conceptual* 3-route verdict, with anti-gaming as a reputation system (cold-start-aware), right-sized to launch-vs-scale.
- **Dead:** "0 BREAK" used to mean "nothing new to build" (false — reputation is a new subsystem); reputation treated as a silver bullet (cold-start + circularity); a full 3-route dispatcher built for a one-operator capped launch.
- **Boundary:** the kind→route map (mostly clean, but the negative kind splits); the same-model write-then-run judge (an AI-graduation, not a launch thing).

---

## (c) Candidate Verdicts

### CANDIDATE 1 — The synthesis re-test ("3 HOLD / 6 REFINE / 0 BREAK")
**Prosecution (D2):** "0 BREAK" is comfortable to the point of under-claiming. The **reputation subsystem (C1)** the design needs for anti-gaming is a genuinely **new component** (a Jumper trust score + sampling + anomaly detection) — that's not a "refine," it's a **new build** the prior designs never had. Calling everything "REFINE/EXTEND" hides a meaningful new piece.
**Defense:** "BREAK" means *a prior commitment is invalidated* — and none is. Reputation is *additive* (it extends the deferred per-task-proof-modality + adds a sibling subsystem), not contradictory.
**Collision:** **SURVIVE + REFINE the framing.** "0 BREAK" is **correct** (no prior commitment is invalidated — important, it means the two prior findings stand). But be honest: the negative kind **adds one non-trivial new subsystem (reputation/anti-gaming)**, not just a tweak. So: *0 BREAK, but +1 new subsystem.*

### CANDIDATE 2 — Reputation fills F4 (C1)
**Prosecution (D3 + D5, the core):** reputation has a **cold-start hole** — a brand-new Jumper has *no* reputation, so the first tasks can't be gated on it, which is **exactly when fraud is easiest** (spin up a fake account, do one scam task, cash out). And it's **circular**: reputation is built on verdicts, so if the semantic verdict is gameable, the reputation built on it is too. So reputation doesn't *fill* F4 — it *manages* it after history accrues.
**Defense:** that's how the entire industry handles it — no one proves "no bot" per item; the cold-start is handled with **caps + heavier sampling for low-reputation actors** (which dovetails with the capped/invite launch stance), and positive proxies (C2) catch some new-account fraud at proof-time.
**Collision:** **SURVIVE + REFINE.** Reputation is the right *frame*, but it's a **system with explicit cold-start handling** — new/low-reputation Jumpers get **low caps + high sampling + the positive-proxy checks**, not trust. It *manages* anti-gaming, never *eliminates* it. And it ties directly to the launch's **capped/invite** stance (low blast radius is the cold-start mitigation).

### CANDIDATE 3 — The 3-route dispatcher (C3) + kind→route map (C6)
**Prosecution (D6):** "9 kinds → 3 routes" isn't clean — the **negative kind splits** (proxy-able → mechanical/semantic route via C2; non-proxy-able → reputation route). So a kind doesn't map to *one* route; the map is kind **+ context**.
**Defense:** the routes themselves (auto / rubric / reputation) are sound and exhaustive; only the negative kind is a 2-way split.
**Collision:** **SURVIVE + REFINE.** The 3 routes are right; the map is **mostly kind→route, with the negative kind as a 2-way split** (proxy-able vs not). Minor, but state it so the dispatcher isn't built as a naive 1:1 lookup.

### CANDIDATE 4 — The write-then-run rubric / same-model judge (C4)
**Prosecution:** if one model writes *and* judges, it'll **agree with its own (possibly vague) rubric** — consistency without correctness.
**Defense:** write-then-run gives *consistency* (same interpreter); the **anchor exemplars (C8)** pin *correctness*; and at launch the **judge is a human** applying the LLM-written rubric — the same-model-judge is the AI graduation.
**Collision:** **SURVIVE (caveat).** At launch, a **human applies the LLM-written rubric** (with anchors); the same-model-judge is the later AI step. The lever for correctness is the **rubric + anchors**, not the model agreeing with itself.

### CANDIDATE 5 — Is the whole kinds elaboration over-engineered for launch? (D4)
**Prosecution:** 9 kinds, 3 routes, a reputation subsystem, rubric anchors — for a launch that hasn't run the money loop *once*, with one operator judging a few capped tasks holistically, this is premature machinery.
**Defense:** the kinds genuinely improve *criterion-writing* and give the operator a *mental model*, even before any dispatcher is built.
**Collision:** **SURVIVE + REFINE (the key right-sizing).** At **launch**, the kinds are a **generation-quality + mental-model win** — they help the clarifier write checkable criteria and **steer tasks toward the mechanical end** (C5), and they give the operator a checklist mindset. The **3-route dispatcher + the reputation subsystem are the SCALE graduation** (built when volume makes the operator a bottleneck). Don't build the machinery for a manual capped launch; *do* use the kinds to write better criteria now.

---

## (d) Coverage Map

| Region | Status |
|---|---|
| Synthesis re-test / 0 BREAK | Evaluated — SURVIVE + REFINE (correct, but +1 new subsystem) |
| Reputation fills F4 | Evaluated — SURVIVE + REFINE (cold-start + circularity → manages, not eliminates; ties to capped launch) |
| 3-route dispatcher + map | Evaluated — SURVIVE + REFINE (negative kind splits) |
| Write-then-run rubric | Evaluated — SURVIVE (caveat: human applies the rubric at launch; anchors are the lever) |
| Over-engineering / right-size | Evaluated — SURVIVE + REFINE (kinds = generation-win at launch; dispatcher+reputation = scale graduation) |
| Unexplored | The empirical rate of new-account fraud (sets how heavy the cold-start sampling must be) |

---

## (e) Signal — TERMINATE with the model + corrections

**Clean SURVIVE:** the **3-axis kind model + the synthesis verdict (nothing in the two prior findings breaks)** — the kinds *extend* the design; the prior spines (verdict-vs-frozen-criterion, basis⟂authority, honesty-is-structural) all hold.

**The model, with corrections:**
1. **Three axes** (KIND × CHECK-MODE × META-REASON) — confirmed; the slot gains `{… kind, route}`.
2. **The verdict is conceptually a 3-route dispatcher** — mechanical→auto, semantic→rubric (human-applies-LLM-rubric + anchors at launch; same-model-judge later), negative→reputation. **The negative kind splits** (proxy-able → mechanical/semantic; non-proxy-able → reputation).
3. **Reputation fills F4 — as a *system*, not a silver bullet.** It *manages* anti-gaming after history accrues; the **cold-start** (new accounts) is handled by **low caps + high sampling + positive proxies**, dovetailing with the capped/invite launch. It never *eliminates* gaming.
4. **0 BREAK is correct — but it includes one new subsystem** (reputation/anti-gaming). The two prior findings stand unmodified; this adds a sibling.
5. **Right-size:** at **launch**, the kinds are a **criterion-generation-quality + operator-mental-model win** (write checkable criteria, steer toward mechanical); the **dispatcher + reputation subsystem are the SCALE graduation.**

---

## Convergence Telemetry

- **Dimension coverage:** 6; D2/D3/D4/D5 (critical) each discriminated.
- **Adversarial strength:** STRONG — FP-b (reputation-fills-F4) prosecuted hard (cold-start + circularity → manages-not-eliminates); the "0 BREAK" framing caught as under-claiming a new subsystem; the right-size correction (kinds = launch generation-win, dispatcher = scale graduation) added.
- **External-anchor:** SATISFIED — cites CJ-K4 transform, the per-slot object, content-moderation practice, the capped-launch stance. Not quarantined.
- **Landscape stability:** STABLE — one clean SURVIVE (the 3-axis model + 0-BREAK) + the architecture refined on five points.
- **Failure modes checked:** Rubber-Stamping (avoided — 5 REFINEs); Nitpicking (avoided — survivors kept on real strengths); Inherited-Frame Preservation (caught — "reputation fills F4" prosecuted; "0 BREAK = nothing new" prosecuted); Wrong-Dimensions (D5 frame-premise added).
- **Verdict: PROCEED** — the synthesis is sound (the two prior findings HOLD; the kinds extend them, 0 BREAK), with the honest additions: a reputation/anti-gaming subsystem fills the negative-kind gap (cold-start-aware, ties to the capped launch), and at launch the kinds are a generation-quality win while the verdict-dispatcher + reputation are the scale graduation.
