# Critique — Dispute model (R6), the meaning layer

## User Input

Consume surfacing/sensemaking/decomposition/innovation. MEANING layer. Evaluate the load-bearing claims grounded in the REAL code + the settled findings + solo-founder reality. Especially: (1) the two-regime router; (2) the fault-default (M5) — the sharpest, may oversimplify the fault landscape; (3) auto_release-as-the-dispute-window (M2) — meaning vs a timer that isn't built; (4) DEFLECT-no-object (M1) — claim-record/audit; (5) right-sizedness. [Full guidance in the invocation.]

---

## (a) Dimensions (weighted)

| # | Dimension | Weight | Extracted from | Success = |
|---|---|---|---|---|
| D1 | **Invariant-fit** | CRITICAL | anti-god-mode (never-edit) + exactly-once + the no-debt ledger + conservation | the model never requires an edit, a re-settlement, or a negative balance |
| D2 | **Code-grounding (external anchor)** | CRITICAL | the user's "check code first" | claims true against the built auto_release/settlement/ledger/solvency + the settled mechanics |
| D3 | **Fault-coherence** | HIGH | the marketplace's trust structure (verdict-error / jumper-fraud / launcher-frivolous) | the loss-allocation covers the real fault landscape; no party is punished for another's fault |
| D4 | **Right-sizedness** | HIGH | solo-founder cold-start; meaning-now vs build-now | minimum-sufficient CONCEPT; nothing built; no premature machinery |
| D5 | **Completeness** | MED | the whole concept (essence/regimes/cells/lifecycle/invariants + leaves) | covers the model + the preserved policy decisions |
| D6 | **Honesty** | MED | don't claim a build that doesn't exist | the model distinguishes settled-meaning from unbuilt-mechanism |

**Frame-premise test (inherited frame = the two-regime money-state model).** Premises: (P-a) the money-state is the right routing axis (not operator intent); (P-b) DEFLECT genuinely reuses built machinery; (P-c) the operator owns the loss-allocation by policy. Each gets a what-if-wrong prosecution below (C1, C2). **External-anchor:** D2 demands checking the built auto_release (a bool, no timer), the no-debt ledger, the settled dispute mechanics — all checked firsthand.

## (b) Fitness Landscape

- **Viable:** the essence (jump-attached claim-of-wrong-outcome); the two-regime router (C1); DEFLECT-no-object (C4); the event-not-entity shape; the regime-conditioned cells; 1-settlement + N-events; cap-at-balance.
- **Boundary (REFINE):** the fault-default (C2 — three-outcome, not two; + the verdict-quality→solvency feedback); auto_release-as-window (C3 — meaning yes, *timed* window not built).
- **Dead (innovation-rejected; confirmed):** the regime-collapse (one regime); always-claw-the-jumper; the free 3×2 grid; a mutable PAID→REVERSED flip (an edit).
- **Unexplored:** party-INITIATED dispute intake (the claim record when a launcher/jumper *files*, vs the operator acting); the exact dispute-window duration policy.

## (c) Candidate Verdicts

### C1 — The TWO-REGIME ROUTER (money-state → DEFLECT / REVERSE) → **SURVIVE**
- **Prosecution (what-if-wrong on P-a):** this over-elaborates "give the money back." A dispute is just "the operator moves money to the right party"; splitting by money-state is academic — the operator knows what to do.
- **Defense (external anchor):** the split is forced by the CODE, not by elegance. A held share is *undrawn escrow*: steering it is `release_jump` (pay jumper) or `close_out`/`REFUND` (refund launcher) — built, conservation-safe, no system account. A paid share is *gone from the hold*: there is nothing to steer, so making someone whole REQUIRES a new compensating event (the `DISPUTE_*` pair + system-User). These are mechanically different operations; the boundary between them is exactly whether a `Settlement` PAYOUT row exists. The operator's *intent* ("make the launcher whole") is identical across both — only the *mechanism* differs — so routing on intent is impossible; routing on money-state is the only coherent axis.
- **Collision:** defense wins on D1/D2. The innovation's regime-collapse (always-REVERSE) is correctly DEAD — it forces the `DISPUTE_*`/system-User/`_SIGN`-landmine surface onto held money that needs none. SURVIVE. This is the model's load-bearing center and exactly what a plain build gets wrong.

### C2 — The FAULT-DEFAULT (system-absorbs-unless-jumper-fraud) → **REFINE (the sharp one)**
- **Prosecution (what-if-wrong on P-c / fault-coherence):** "system absorbs by default" oversimplifies the fault landscape. There are at least THREE fault scenarios, and the binary (system | jumper) names only two:
  1. **Verdict error** — the operator wrongly verified weak work → platform fault → system→launcher (make the launcher whole). But the jumper KEEPS the wrongly-paid money (the default doesn't claw them) — the platform pays for the jumper's unearned share. Defensible (the platform owns its verdict) but a real, recurring cost.
  2. **Jumper fraud** — a faked proof fooled the verdict → jumper fault → claw back (capped). The exception M5 names.
  3. **Launcher frivolous/fraudulent dispute** — the launcher disputes GOOD work to recover money. M5 doesn't address this at all — there's no make-whole here; the right outcome is **reject the dispute (no money moves)**.
  So the binary "system | jumper" omits the **reject** outcome entirely — and "system absorbs by default" silently assumes every dispute is *valid*. Also: "platform always eats verdict errors" makes system-loss a function of verdict quality, which the solvency view only *surfaces*, not floors → an unbounded-bleed exposure if verdicts degrade (a careless operator, or a gamed AI verdict later).
- **Defense:** the kernel is right — a wrong verdict IS the platform's fault, so punishing the jumper for it (the always-claw default) is wrong; never-claw-by-default correctly relocates the burden of proof onto a fraud finding. And the make-whole party is correctly modeled (system→launcher makes the launcher whole without touching the jumper).
- **Collision → REFINE:** the fault model is a **three-outcome** decision, not a two-cell default. Restate as: a dispute resolution is first **valid or rejected** (a frivolous/unfounded claim → REJECTED, no money moves — the launcher-frivolous case); *for valid claims*, the loss-bearer tracks fault — **platform/verdict-error → system absorbs (default); jumper-fraud → claw back (capped)**. Two further refinements: (i) name that the jumper KEEPS wrongly-paid money under the system-absorbs default (the platform eats the jumper's unearned share — a deliberate cost, the price of owning the verdict); (ii) name that system-absorbs makes **verdict-quality a solvency input** (bad verdicts drain the reserve) — which is actually a healthy *feedback loop* (it prices verdict errors), and the solvency-surfaced-not-floored decision is what lets the platform SEE the bleed. The "reject" branch is the prior gate the model must add; the rest of M5 holds.
- **Why load-bearing:** without the reject branch a naive build treats every dispute as a transfer (so a frivolous launcher dispute would *move money*); without the fault-default a naive build always claws the jumper (→ the no-debt wall). Both are real plain-build errors.

### C3 — AUTO_RELEASE-AS-THE-DISPUTE-WINDOW (M2) → **REFINE**
- **Prosecution (external anchor / honesty):** `auto_release` is a **bool**, built for manual-vs-auto release. There is **no timer, no duration, no scheduler** — so "a dispute WINDOW (hold for N, then release)" describes a build that doesn't exist. Calling the flag "the dispute window" implies a timed mechanism the code can't perform.
- **Defense:** the MEANING is true *now* — holding money (auto_release=false) keeps a dispute in the cheap DEFLECT regime, and that IS the dispute model's biggest lever. The chargeback-window prior-art is the right *direction*.
- **Collision → REFINE:** split the claim cleanly. **NOW (true, built):** `auto_release=false` is a *manual hold* — the operator decides when to release, and while held every correction is a cheap re-verdict. The lever is real. **GRADUATION (not built):** a *timed* dispute window (auto-release after a dispute period) needs a duration + a scheduler — a clean future addition, not a re-reading of the existing bool. So M2 survives as "holding is the lever" but must NOT imply a timer exists. (Honesty dimension: the meaning ships; the timed window is a named graduation.)

### C4 — DEFLECT-NO-OBJECT (M1) → **SURVIVE (with a scope caveat)**
- **Prosecution:** dropping the `Dispute` object for held corrections loses the CLAIM RECORD — who disputed, why.
- **Defense (external anchor):** a held correction IS a re-verdict, and the existing `audit.record` stream already captures every operator action with an actor + target jump + a reason payload — so the "who/why" is recorded without a `Dispute` row. The `Dispute` object earns its place only in REVERSE (where a multi-step compensating event + a loss-bearer choice need a home).
- **Collision → SURVIVE with a caveat:** "no object" is coherent for **operator-initiated** held corrections (audit covers them). The caveat: a **party-initiated** dispute *intake* (a launcher/jumper FILES a claim) is itself a small record regardless of regime — so "no object" is about the RESOLUTION mechanism in DEFLECT, not about a future claim-intake. Since who-opens is a preserved policy leaf (operator-only at launch), the no-object claim holds now; flag that party-initiated intake reintroduces a claim record even for held disputes.

### C5 — Right-sizedness (the whole dispute MEANING) → **SURVIVE (FLAG build-vs-meaning)**
- **Prosecution:** the whole thing is premature — there are no disputes at points-scale; why model it at all?
- **Defense:** the user explicitly asked (R6); the structural finding deferred the dispute BUILD precisely because the CONCEPT wasn't settled; fixing the meaning now is what stops the eventual build being wrong. And the model's value is concentrated in exactly the two things a plain build gets WRONG: the money-state routing (a plain build forces REVERSE machinery onto held money, or claws into a debt) and the fault-default + reject branch (a plain build moves money on a frivolous dispute, or always claws the jumper).
- **Collision → SURVIVE + FLAG:** the MEANING is in scope and right-sized; **nothing is built or should be built now** (the dispute build stays deferred). The model's deliverable is the concept + the two plain-build-error guards. Don't let "the meaning is settled" become "build the dispute now."

## (d) Coverage Map

- **Evaluated:** all 5 load-bearing claim-clusters (C1–C5) across D1–D6; the innovation-rejected alternatives (regime-collapse, always-claw, free-grid, mutable-flip) confirmed DEAD.
- **External-anchor checked:** `auto_release` is a bool (no timer); the no-debt ledger; the settled dispute mechanics; `audit.record` covers operator actions; `close_out`/`release_jump` are the DEFLECT tools. → mechanism-independence **VALIDATED** (not quarantined).
- **Unexplored (flagged):** party-initiated dispute intake (the claim record); the dispute-window duration policy.

## (e) Signal — **TERMINATE with survivors (PROCEED)**

Ranked survivors:
1. **The two-regime router (C1)** — SURVIVE; the load-bearing center; what the plain build gets wrong.
2. **The fault model (C2)** — REFINE→adopt: a THREE-outcome decision (reject | system-absorbs | claw-jumper-capped), not a two-cell default; name the jumper-keeps-wrongly-paid cost + the verdict-quality→solvency feedback.
3. **DEFLECT-no-object (C4)** + **the event-not-entity shape** + **regime-conditioned cells** + **cap-at-balance** + **essence** — SURVIVE.
4. **auto_release-as-the-lever (C3)** — REFINE: holding is the lever (built, bool); a *timed* window is a named graduation, not the existing flag.
5. **Right-sizedness (C5)** — SURVIVE/FLAG: meaning-now, build-deferred.

0 KILLs of the model's own claims; 2 REFINEs (the fault landscape — load-bearing; the window-vs-timer — honesty); the model's rejected alternatives stay dead.

## (f) Convergence Telemetry

- **Dimension coverage:** full (D1–D6; invariant-fit + code-grounding weighted CRITICAL; fault-coherence HIGH).
- **Adversarial strength:** STRONG — the fault-landscape prosecution forced a real REFINE (the missing reject branch); the window prosecution forced an honesty REFINE; the C1 what-if-wrong tested the inherited router-frame.
- **Landscape stability:** STABLE (the two-regime frame held; only the fault-cell and the window-claim moved).
- **Clean SURVIVE exists:** yes (C1, C4, the essence).
- **External-grounding:** VALIDATED (auto_release-is-a-bool / no-debt-ledger / settled-mechanics / audit-stream cited firsthand) — no quarantine.
- **Failure modes observed:** none (not rubber-stamping — two REFINEs forced; not nitpicking — defenses preserved the core; not external-grounding-absence — code anchored).
- **Signal: PROCEED.**
