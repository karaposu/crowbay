# Innovation — Criterion Kinds: filling the gaps

## User Input

```
_branch.md + sensemaking.md + decomposition.md + surfacing.md. Non-obvious moves on: the NEGATIVE/anti-gaming kind (F4 — can't prove a negative from a recording), the intrinsic-meta RUBRIC engine, and per-kind automation/verdict-routing. Leverage: content-moderation = reputation+sampling+signals; CJ-K4 transforms-to-a-checkable-proxy; grading rubrics use anchor exemplars; the generator-LLM and the semantic-judge can be the same model (write-then-run the rubric).
```

**Seed (Gap):** "the negative/anti-gaming kind can't be proven from a recording — so the whole 'the recording is the proof' frame has a hole. What fills it, and what does that reveal about how the verdict should be *routed* per kind?"

**Methodology mode:** Generator-weighted exploration (fill the gap + surface routing leverage). Decision: Generator-weighted with strong Framer presence.

---

## Phase 2 — Generate (mechanism outputs)

### Domain Transfer → **C1 (fills F4): anti-gaming is a JUMPER-REPUTATION + sampling system, NOT a per-proof check.**
From trust & safety: platforms don't prove "no bot" *per item* — they track **per-actor reputation**, **sample-audit**, and **flag anomalies** (velocity, device, duplicate-face). So the negative kind is handled at the **Jumper level, not the task level.** You can't prove "this Jumper didn't use a bot" from one recording — but you *can* maintain a Jumper trust score that rises with clean verdicts and falls on flags, gate payouts on it, and sample-audit. **This is the real answer to F4:** the recording proves the positive criteria; anti-gaming is a separate **reputation/sampling subsystem.**

### Lens Shifting → **C2: convert a NEGATIVE into a POSITIVE observable proxy where possible.**
Shift "prove the absence" → "show a present proxy of genuineness." "No bot" → *"the recording shows natural human interaction — hesitation, scrolling, reading time."* "Not a fake account" → *"the account shows age/history — existing posts, followers."* Many negatives have a **positive observable proxy** the recording *can* show. So the negative kind splits: **proxy-able negatives** (→ a positive criterion the verdict checks) and **non-proxy-able** (→ C1 reputation).

### Combination → **C3: the verdict is a per-slot DISPATCHER (auto / rubric-judge / reputation).**
Combine {kind-tagged slots} + {per-kind check-mode}. The verdict isn't one thing — it **routes each slot by kind**: mechanical → **auto-check** (cheap, high-confidence); semantic → **apply the rubric** (a judge); negative → **the reputation/sampling subsystem** (C1). A single task's verdict is **partially automated** (the 3 likes auto-checked, the comment-quality rubric-judged, the no-bot deferred to reputation). The 9 kinds collapse, at the verdict, to **3 routes.**

### Combination → **C4: the rubric is a WRITE-THEN-RUN artifact — the generator writes it, the same LLM runs it as the judge.**
The criterion-generator (post-time) and the semantic-verdict judge (verdict-time) can be the **same model, two invocations.** The rubric the generator writes ("relevant = names something in the post; generic = applies to any post") **is the prompt the judge runs.** So generation and semantic-verdict share one artifact — write-it-at-post, run-it-at-verdict. This also *tests* the rubric at generation ("would I, the judge, be able to apply this?").

### Inversion
- **C5: "the verdict checks whatever kind the task has" → "the CLARIFIER steers the task toward checkable kinds."** When a criterion is hard-semantic, the clarifier offers a **mechanical proxy** at post-time: *"'good comments' — do you mean comments that mention the product? that's checkable."* This **generalizes CJ-K4's existing transform-to-proxy** from "unverifiable" to "expensive-to-verify." Push tasks down the mechanical↔semantic axis where the Launcher allows.
- **C6 (system-level): "more kinds = better" → the 9 kinds are a GENERATION vocabulary; the verdict needs only 3 routes.** The rich typology helps the *generator* write good criteria; the *verdict* only needs auto / rubric / reputation. Don't build 9 verdict paths — build 3 routes + a kind→route map.

### Constraint Manipulation
- **ADD "every criterion must reduce to observable claims or a reputation signal"** → forces the negative→proxy conversion (C2) + the semantic→rubric operationalization + the reputation fallback (C1). The CJ-K4 floor *is* this constraint, generalized.
- **REMOVE "the recording is the only evidence"** → opens supra-recording signals (device/timing) + the reputation subsystem (C1) — the move that fills F4.

### Absence Recognition
- **Patch → C7a:** there's no **verdict-route tag** on the criterion (auto / human / reputation per slot).
- **Redesign → C7b:** each slot should carry `{value, level, provenance, kind, ROUTE}` — the route (how it's verified) is derivable from the kind but worth making explicit, so the verdict is a pure **dispatcher**.
- **Already-present → C7c:** the clarifier's CJ-K4 `transform` ("if what you want is ⟨per-Jumper reading⟩, this works: ⟨proxy preview⟩") is **already** the convert-to-checkable move — C2/C5 generalize it.

### Domain Transfer → **C8: grading rubrics use ANCHOR EXEMPLARS.**
Education/grading keep human graders consistent with a **pass-exemplar + fail-exemplar** per rubric. The intrinsic-meta rubric should carry **anchors**: *"PASS: 'love how you captured the sunset over the harbor'. FAIL: 'nice 🔥'."* Anchors make a semantic verdict reproducible across judges (human or AI).

### Extrapolation → **C9: at scale, verdict cost concentrates in the semantic + negative kinds.**
Mechanical kinds automate to ~0 cost; human/AI attention concentrates on semantic (rubric) + negative (reputation). So invest the AI judge in the semantic route, and the reputation system in the negative route — the mechanical route is solved early.

---

## Phase 3 — Test (5-test survival)

| Cand | Novelty | Scrutiny | Fertility | Actionable | Mech-indep | Verdict |
|---|---|---|---|---|---|---|
| **C1** anti-gaming = reputation/sampling (fills F4) | HIGH | Strong — industry-standard; you genuinely can't prove a negative per-item | the real F4 answer | YES — a Jumper trust score + sampling | Domain+Constraint | **ACTIONABLE** |
| **C3** verdict = per-slot dispatcher (auto/rubric/reputation) | HIGH | Strong — the 9 kinds → 3 routes | the verdict architecture | YES — route by kind | Combination+Absence+Inversion | **ACTIONABLE** |
| **C2** negative → positive proxy | HIGH | Strong for proxy-able; not all negatives proxy | splits the negative kind | YES — generate a proxy criterion | Lens+Constraint | **ACTIONABLE** |
| **C4** rubric = write-then-run (one model, two ends) | MED | Strong — same model, the rubric is the shared prompt | unifies generation + semantic-verdict | YES | Combination | **ACTIONABLE** |
| **C5** clarifier steers toward checkable kinds | MED | Strong — generalizes CJ-K4 | cheapens the verdict upfront | YES (a clarifier transform) | Inversion+Absence(C7c) | **ACTIONABLE** |
| **C6** kinds = generation vocab; verdict = 3 routes | MED | Strong — avoids 9 verdict paths | simplifies the build | YES (kind→route map) | Inversion | **ACTIONABLE** |
| **C8** rubric anchor exemplars | MED | Strong — grading-proven | makes semantic verdicts reproducible | YES (pass/fail anchors) | Domain | **ACTIONABLE** |
| **C7b** per-slot ROUTE tag | MED | Strong — the dispatcher needs it | makes C3 concrete | YES | Absence | **ACTIONABLE** |
| **C9** cost concentrates semantic+negative | MED | Strong — the automation curve | guides AI investment | YES (a why) | Extrapolation | **ACTIONABLE (as a why)** |

---

## Assembly Check — the emergent architecture

The survivors converge on **the verdict as a 3-route dispatcher, with the negative-kind gap filled by reputation:**

> ### The verdict routes each kind-tagged slot to one of THREE verification routes — and that fills F4.
>
> 1. **MECHANICAL route → auto-check.** State/count/threshold/existence/sequence/identity slots are observable facts — checked cheaply, automatable first.
> 2. **SEMANTIC route → rubric-judge.** Match/quality slots are judged against a **rubric the generator wrote and the same LLM runs** (C4), kept consistent with **anchor exemplars** (C8). Human now, AI later.
> 3. **NEGATIVE/anti-gaming route → reputation + sampling (C1) + positive proxies (C2).** You *can't* prove "no bot" per recording — so anti-gaming lives at the **Jumper level**: a trust score that gates payout, sample-audits, anomaly flags (velocity/device/duplicate-face), **plus** positive observable proxies where they exist ("natural interaction", "account age"). **This is the F4 fix.**
>
> The 9 kinds are a **generation vocabulary** (they help the clarifier write good, checkable criteria — and **steer tasks toward the mechanical end where possible**, C5/C6); the **verdict only implements 3 routes** + a kind→route map. Each slot carries `{value, level, provenance, kind, route}`.

**The synthesis payoff:** F4 is not a hole in the design — it's a **third verdict route** (reputation) the design didn't yet name. The negative kind doesn't break "the recording is the proof"; it reveals that *the recording is the proof for the mechanical + semantic routes, and reputation is the proof for the anti-gaming route.* All three hang off the same kind-tagged criterion.

**On the priors (re-confirming the sensemaking re-test):** still 0 BREAK. C3 (dispatcher) and C1 (reputation) *extend* the proof-verdict's per-task-proof-modality + add a Jumper-reputation subsystem (new, but additive). C4/C8 (write-then-run rubric + anchors) operationalize the intrinsic-meta honesty. C5 generalizes CJ-K4. Nothing rebuilt.

---

## Telemetry

- Coverage: all 7 mechanisms fired (4 Generators + 3 Framers).
- Convergence: C3 (dispatcher) + C1 (reputation) reached by Combination + Domain + Inversion + Absence → high confidence on the 3-route architecture + the F4 fix.
- Inherited-frame audit: the seed's assumption "the recording is THE proof" was explicitly challenged (C1 reputation; C2 proxy; the REMOVE-constraint). Audit does not fire.
- Survivors: 9 ACTIONABLE.
- Failure modes checked: premature-evaluation (held to Phase 3); innovation-without-grounding (every candidate cites a real anchor: CJ-K4 transform, content-moderation, grading rubrics, the per-slot object); survival-bias (C2 noted "not all negatives proxy" → the reputation fallback covers the rest).
