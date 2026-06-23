# Critique — compile progress + MVP roadmap

## User Input

`_branch.md` + CONSUME all priors (surfacing/sensemaking/decomposition/innovation). STRUCTURAL + PROCESS — adversarially evaluate the load-bearing claims of the COMPILE (I1) + the ROADMAP (I2), grounded in the live code+git + solo-founder/pre-launch. SETTLED: the MVP definition / the inversion / SV6. Render SURVIVE/REFINE/KILL; special attention to claim #3 (the 20MB leaner pilot — is it real?) + claim #2 (WIRED-NOT-RUN honesty); re-test the Synthesis-Trigger inherited commitments. (Full confirmed code facts + the 7 claims + the 5 commitments supplied.)

---

## (a) Dimensions + Weights

| # | Dimension | Asks | Weight | Success criterion |
|---|---|---|---|---|
| D1 | **Code-accuracy** | Does the claim match the live code/git? | **CRITICAL** | Cited to settlement.py/verdict.py/the endpoint/343 tests/the flags |
| D2 | **Right-sizedness (phase-fit)** | Scoped to solo-founder/pre-launch; not over-scoped? | **CRITICAL** (project risk axis) | Deferred clusters out; the cheapest path; no premature build |
| D3 | **Actionability** | Can the founder act on the step / is the next-move concrete? | HIGH | Each step has a what + a done-definition |
| D4 | **Honesty / non-overclaim** | Avoids over-claiming (demand, the leaner pilot, the dispute scope)? | HIGH | Claims carry their bound |
| D5 | **Reality-robustness** | Does a real-world claim survive the actual constraint? | HIGH (claim #3) | The 20MB claim tested against real recording sizes |
| D6 | **Ask-fidelity** | Does the deliverable satisfy the literal "10-15 steps"? | MEDIUM (claim #5) | A definite numbered list in the band |

**Frame-premise test (the candidate-space rests on the inversion + the MVP definition):**
- **FP-1 "the money loop is built+wired."** If-wrong: the whole inversion + activation-heavy roadmap collapses. Evidence: settlement.py / verdict.py / the wired endpoint / 343 tests / commit 8f3dfc1. *Tested in Claim 1.*
- **FP-2 "the points pilot is feasible without a major build."** If-wrong: the pilot needs the never-booted gateway → M1 isn't cheap. *Tested in Claim 3 (the 20MB leaner pilot).*
- **FP-3 "controlled real-money is the endpoint."** If-wrong: points-only is the real MVP → M2 is out of scope. *Tested in Claim 5 (the phased shape preserves the points-only branch).*

**External-anchor (D1/D5):** the claims are about code (cited verbatim-in-behavior: settlement.py / the wired endpoint / the off-flags) + a real-world fact (Telegram's 20MB cap vs recording sizes). External-anchor satisfied — not quarantined.

---

## (b) Fitness Landscape

- **VIABLE:** claims code-accurate + phase-fit + honestly-bounded (the inversion, the scope, the phased shape with the list-constraint).
- **BOUNDARY (→ REFINE):** accurate-but-over-claims-without-a-bound (the leaner pilot without the size-bound; the demand-signal without the friendly-user caveat; "stale" without the tail-credit; the dispute system without the scope-bound).
- **DEAD:** mischaracterize the code / over-scope / break against reality — none of the claims land here (the leaner pilot was nearly here but the bound rescues it).
- **UNEXPLORED (correctly):** the full dispute system (volume-gated); demand validation at public scale.

---

## (c) Candidate Verdicts (prosecution → defense → collision)

### Claim 1 — THE INVERSION (the compile's spine)
- **Prosecution:** "the priors are stale" is too strong — their real-money TAIL (launch-stance / wallet / TON / legal / safety gate, the 2026-06-19 steps 7-11) is still valid and load-bearing; calling the whole prior stale discards its still-good half.
- **Defense:** the inversion is code-accurate — settlement.py (the exactly-once engine), verdict.py wired to `POST …/verdict`, the points faucet, 343 tests, commit 8f3dfc1 all confirm the loop is built. "Stale" was scoped to the loop-is-the-gap claim, not the whole prior.
- **Collision:** the inversion SURVIVES (D1✓ — cited). But "stale" must be PRECISE. **Verdict: SURVIVE-refined** — stale on *"the money loop is the gap / build the flag first"*; the priors' real-money TAIL (steps 7-11) is exactly what the new roadmap's M2 inherits. The compile must credit the tail, not blanket-discard the priors.

### Claim 2 — WIRED-NOT-RUN ≠ PROVEN (the precision)
- **Prosecution:** it under-rates "built" — the loop has 343 tests, so settlement-correctness IS proven; "not proven" overstates the risk and could read as fear-mongering.
- **Defense:** the precision is that the UNIT tests prove the engine (exactly-once via the row-lock + per-jump anchor), but NOT the live end-to-end seams — the gateway file flow, the bot, the console wiring, notifications, real concurrency. WIRED-NOT-RUN names the seams-unproven state.
- **Collision:** **Verdict: SURVIVE-refined** (D1✓ D4✓) — the honest middle: **the exactly-once engine is unit-proven (343 tests); what's unproven is the LIVE END-TO-END SEAMS.** The pilot proves the *seams*, not the exactly-once (already tested). This sharpens the precision so it doesn't read as "the money code is unverified" (it is verified) — it's the integration that's unrun. FP-1 survives.

### Claim 3 — THE NATIVE-TELEGRAM LEANER PILOT (the sharpest new claim)
- **Prosecution (reality-robustness D5):** screen-recordings often EXCEED 20MB — a 1080p or >60s recording is 15-40MB+. If the pilot's tasks intrinsically produce large recordings, the 20MB native cap breaks the pilot and the gateway is right back on the critical path. "Run the pilot without the gateway" is fragile.
- **Defense:** a SHORT (30-60s), modest-resolution (720p, H.264) task recording fits in ≈5-15MB — under 20MB. For a PILOT, the founder controls task design and can pick tasks that produce small recordings.
- **Collision:** the claim is REAL but BOUNDED. **Verdict: SURVIVE-with-named-bound** (D5◐→fixed) — it is a genuine de-risk **IF the first pilot's tasks are scoped short + modest-resolution** (which the founder controls); it is NOT "the gateway is eliminated." The bound that MUST ride with it: *the native-20MB pilot works for short/modest-res recordings; the gateway returns to the critical path the moment tasks need long or HD recordings.* Present it as "the first pilot CAN run without the gateway by scoping pilot tasks small," not "skip the gateway." (FP-2 survives, conditionally.)

### Claim 4 — DOGFOOD-FIRST + PILOT-AS-PRODUCT-TEST
- **Prosecution:** a solo dogfood (founder = Launcher + Jumper + operator) MASKS the multi-user bugs — real cross-user notifications between two distinct people, two sessions, the operator as a genuine third party. The dogfood can't catch those.
- **Defense:** the dogfood catches the TECHNICAL seams (the file flow, the verdict→settle path, the ledger math) at zero coordination cost; the INVITED pilot (R5b) catches the multi-user reality. Sequenced, not substituted.
- **Collision:** **Verdict: SURVIVE-refined** (D4✓) — the dogfood catches the technical seams but NOT the multi-user reality, so **R5b (the invited pilot) is STILL REQUIRED** (don't let the dogfood's cheapness tempt skipping it). And the demand-signal is **preliminary** (friendly users ≠ market demand). Dogfood = the cheap technical gate; invited pilot = the multi-user + (weak) demand gate.

### Claim 5 — THE PHASED-CONDITIONAL SHAPE
- **Prosecution (ask-fidelity D6):** making the step-count conditional (M1=6 / full=13) DODGES the user's literal "10-15 steps" — the user wants a definite list, not "it depends."
- **Defense:** the roadmap IS a definite ~13-14 numbered list (M1's 6 + M2's 7-8); the "conditional" is only about where the founder STOPS (after M1 if points-only), not about the list being vague. The phasing ADDS information (M1 ships independently).
- **Collision:** **Verdict: SURVIVE-with-a-constraint** (D3✓ D6◐→fixed) — the finding MUST present **a single definite numbered ~13-14 list** (satisfying the literal ask), WITH the M1/M2 grouping + the note that M1 is independently shippable + the launch-stance as the explicit fork after M1. NOT "two conditional lists." One numbered list, grouped, with the fork called out.

### Claim 6 — THE OPERATOR-REVERSAL = DISPUTE SYSTEM
- **Prosecution:** it's a fraud hole — the operator can't catch every bad actor; a Jumper submitting plausible-but-fake proof, or collusion, slips through.
- **Defense:** at the CONTROLLED launch (capped amounts + invite-only + the operator already watches every recording + rules every verdict), the operator IS positioned to catch disputes (low volume, full visibility); the claw-back window + the cap bound the damage. Right-sized for the controlled launch.
- **Collision:** **Verdict: SURVIVE-scope-bound** (D2✓) — it is the right-sized dispute system for the CONTROLLED launch (capped / invite-only / operator-in-every-loop); the FULL dispute system graduates when volume saturates the operator OR the launch goes public. The scope-bound is load-bearing — present it as the controlled-launch dispute system, not a dispute system for any scale. (Reuses the built flag pattern — actionable.)

### Claim 7 — THE RIGHT-SIZING / SCOPE
- **Prosecution:** is the full dispute system or the clarifier wrongly excluded? The dispute path is "absent" and becomes load-bearing at real money.
- **Defense:** the dispute path's MINIMAL form (operator-reversal, Claim 6) IS in the roadmap (R11); the FULL system is correctly volume-gated. The clarifier / AI pre-screen / niche / face-match are genuinely not loop-critical. The roadmap is ~13-14 steps in the band.
- **Collision:** **Verdict: SURVIVE** (D2✓) — scope is right-sized: the dispute path's minimal form is IN, the full system out (graduated); the quality/trust clusters correctly out (named post-MVP). FP-3's points-only branch is preserved as the M1-stop.

### Phase 3.5 — Assembly Check
The survivors assemble into the finding's spine, evaluated as a candidate:
> *The compile is the inversion-reconciliation (precise: stale on the loop-is-the-gap claim, the real-money tail still stands) + the build-state table + the prior-step reconcile; WIRED-NOT-RUN means the engine is unit-proven but the live seams aren't. The roadmap is ONE numbered ~13-14-step list grouped M1(always)+M2(stance-conditional): M1 = activate → run the first pilot on native-20MB (short/modest-res tasks; gateway deferred) → dogfood-then-invited-pilot; M2 = the real-money delta with operator-reversal as the controlled-launch dispute system. The launch-stance is the gate + the fork.*
- **Prosecution:** does the assembly over-claim the de-risking? **Defense:** every de-risk carries its bound (the 20MB size-limit, the dogfood-doesn't-replace-invited, the dispute scope-bound). **Collision: the assembly SURVIVES** — coherent, code-accurate, phase-fit, honestly-bounded. Ranked-top.

---

## (d) Coverage Map

| Claim | D1 code | D2 phase-fit | D3 action | D4 honesty | D5 reality | D6 ask | Verdict |
|---|---|---|---|---|---|---|---|
| 1 Inversion | ✓ | ✓ | ✓ | ✓ | — | — | SURVIVE-refined (precise "stale"; credit the tail) |
| 2 WIRED-NOT-RUN | ✓ | ✓ | — | ✓ | — | — | SURVIVE-refined (engine proven; seams unproven) |
| 3 Leaner pilot | ✓ | ✓ | ✓ | ◐→✓ | ◐→✓ | — | SURVIVE-bound (short/modest-res; gateway returns for HD/long) |
| 4 Dogfood+pilot | ✓ | ✓ | ✓ | ◐→✓ | — | — | SURVIVE-refined (dogfood=technical; invited still required; demand preliminary) |
| 5 Phased shape | ✓ | ✓ | ✓ | ✓ | — | ◐→✓ | SURVIVE-constraint (ONE numbered ~13-14 list, grouped + fork) |
| 6 Operator-dispute | ✓ | ✓ | ✓ | ✓ | — | — | SURVIVE-scope-bound (controlled-launch only; full system graduates) |
| 7 Scope | ✓ | ✓ | — | ✓ | — | — | SURVIVE |
| Assembly | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | SURVIVE (ranked top) |

Unexplored (correctly out): the full dispute system (volume-gated); public-scale demand validation. Phase-fit (D2, the project risk axis) carried no kill but bounded claims 3/6.

### Inherited Commitments Re-test (Synthesis Trigger — cited)
- **(a) 2026-06-19 "build the `SETTLEMENT_BACKEND` flag first":** **RE-TESTED — INVALID/done.** The flag exists (`config.py:118`) and the loop it gates is built (settlement.py/funding.py/verdict.py, commit 8f3dfc1). The new roadmap's first move is to ACTIVATE the flag, not build it.
- **(b) 2026-06-20 "the money loop is the largest gap, only Step 1 built":** **RE-TESTED — INVALID (the inversion).** settlement.py (exactly-once), verdict.py wired to the endpoint, the points faucet, 343 tests all exist. The gap moved to activation + the live pilot + the real-money floor. The compile's headline.
- **(c) The MVP definition (controlled real-money via points-first; scaling out):** **RE-TESTED — confirmed.** The points faucet + the backend-agnostic engine ARE that design; it still bounds the endpoint + scope.
- **(d) "Prove settlement FIRST before the recording pipe":** **RE-TESTED — confirmed but frame revised.** Settlement is unit-proven (test_settlement/test_release/test_money_loop) — the de-risk-the-hard-piece intent is met. Revision: the *next* proof is the LIVE pilot (the seams, Claim 2), and the recording pipe (the gateway) is now the gating prerequisite for the pilot's real proof flow — though Claim 3 shows the FIRST pilot can defer it via the 20MB path.
- **(e) "Settlement backend-agnostic → the TON rail is a runbook":** **RE-TESTED — confirmed.** The points/crypto delta is confined to the final send; the Payment model carries `tx_ref`. The rail stays a runbook.

---

## (e) Signal + Convergence Telemetry

- **Signal: TERMINATE / PROCEED** — ranked survivors: Assembly (top) ▸ Claim 1 (inversion) ▸ Claim 2 (WIRED-NOT-RUN) ▸ Claim 5 (phased shape) ▸ Claims 3/4/6 (survive-bounded) ▸ Claim 7 (scope).
- **Dimension coverage:** 6 dimensions, all discriminating; the project risk axis (D2 phase-fit) present and bounding claims 3/6.
- **Adversarial strength:** **STRONG** — prosecution materially refined every claim: precised "stale" (1), split engine-vs-seams (2), bounded the leaner pilot to short/modest-res (3), kept the invited pilot required (4), constrained the deliverable to one numbered list (5), scope-bounded the dispute system (6). Not rubber-stamping; not nitpicking (the bounds are load-bearing, not cosmetic).
- **Landscape stability:** STABLE — the claims converge on "the inversion-reconciliation + a bounded numbered phased-conditional roadmap."
- **Clean SURVIVE exists:** YES (Claim 7 + the Assembly with bounds; claims 1/2/5 survive-refined with no critical-dim caveats).
- **External-grounding:** satisfied — cited settlement.py/the wired endpoint/the off-flags + the real 20MB constraint; NOT quarantined.
- **Failure modes observed:** none (no Wrong-Dimensions — phase-fit + reality-robustness present; no Rubber-Stamping — every claim bounded; no Nitpicking — the bounds are severity-real; no Dimension-Blindness — frame-premise + external-anchor ran; no False-Convergence — clean SURVIVE + stable; no Self-Reference — product; no External-Grounding-Absence — code + the 20MB fact cited).
- **Overall: PROCEED** to Routelister → CONCLUDE. **The corrections CONCLUDE must carry:** (1) precise "stale" to the loop-claim + credit the priors' real-money tail; (2) WIRED-NOT-RUN = engine-proven / seams-unproven; (3) the 20MB leaner pilot is bounded to short/modest-res tasks (the gateway returns for HD/long); (4) the dogfood doesn't replace the invited pilot; (5) deliver ONE numbered ~13-14-step list (grouped + the fork); (6) the operator-reversal dispute system is controlled-launch-scoped.
