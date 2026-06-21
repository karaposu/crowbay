# Innovation — Dispute model (R6), the meaning layer

## User Input

Consume sensemaking.md + decomposition.md + surfacing.md. MEANING layer — non-obvious MOVES/REFRAMES on the dispute meaning model (P1 essence / P2 router / P3 DEFLECT / P4 REVERSE / P5 cells / P6 jumper-debt / P7 lifecycle / P8 invariants). Sharpen/harden/right-size, grounded in the codebase + auto_release + money/payments prior-art. [7 named targets + prior-art in the invocation.] Do NOT re-open the dispute MECHANICS or the dashboard/roles meaning.

**Methodology mode (seed-time):** inherited = Standard-default (elaborate the settled model) + a Framer lean (the seed asks to sharpen/right-size). Alternative = Contrarian-rethink (would invalidate the two-regime model); REJECTED as run-mode (the model is settled by sensemaking + the user wants to HARDEN/SHRINK it), honored via the two explicit contrarians (M6/M7). Decision: **Standard-default + 2 contrarians.**

---

## M1 — DEFLECT-is-not-a-dispute (right-size P3)
*(absence-recognition + constraint-manipulation REMOVE)*

- **Generic:** the Dispute OBJECT exists only for the hard case; the easy case needs no object.
- **Focused (codebase):** while money is HELD, a "dispute" is just **re-ruling the verdict** — the cleanest meaning gives the operator a `re_rule` capability on a held jump (verified→refund-the-launcher, or rejected→pay-the-jumper) that reuses `release_jump`/`close_out`. NO `Dispute` row, no `DISPUTE_*` types, no system-User. The `Dispute` object is born only in REVERSE (paid money).
- **Contrarian:** every dispute (even held) creates a `Dispute` object for uniformity. Tested → REJECT: it manufactures an entity for what is mechanically a re-verdict, and drags the REVERSE machinery (system-User, the pair) into a case that needs none.
- **5-test:** Novel? (the original treated all disputes as one transfer-object — yes). Survives? (a held jump's correction provably reuses built code; the decomposition's "DEFLECT ≈ re-verdict" + the assumptions-check back it). Fertile? (it relocates the `Dispute` object to where it earns its place — REVERSE only). Actionable? (a re-rule on held jumps; defer the object). Independent? (absence-recognition AND constraint-REMOVE land here).
- **Disposition: ACTIONABLE.** Shrinks the model: the `Dispute` entity is a REVERSE-only concept; held corrections are re-verdicts.

## M2 — auto_release as the DISPUTE WINDOW (the lever becomes the control)
*(domain-transfer: payment-processor chargeback windows / escrow release timers)*

- **Generic:** a hold period IS a dispute window — disputes are free while money is held, so deliberately hold for a window.
- **Focused (codebase):** reframe `auto_release=false` from "manual release" to **"hold for a dispute WINDOW, then release"** — a configurable hold duration after the verdict during which corrections stay in the cheap DEFLECT regime (a re-verdict). After the window, the money releases (or auto-releases) and only THEN can a dispute reach REVERSE. This makes the just-built `auto_release` the dispute model's **primary control**: tune the window and most disputes never become reversals.
- **Contrarian:** no window — release instantly, handle all disputes as reversals. Tested → REJECT: it pushes every dispute into the expensive REVERSE regime (system-User, the pair, the `_SIGN` surface) for no reason; the window is nearly-free risk reduction.
- **5-test:** Novel? (recasts a release-config as the dispute model's main lever — yes). Survives? (chargeback windows are the proven prior-art; the engine already supports holding). Fertile? (a window-duration becomes the single tuning knob trading speed-of-pay vs dispute-safety; scales to real money). Actionable? (a hold duration on top of the built `auto_release` flag — deferred build, but the MEANING is now precise). Independent? (domain-transfer; the assembly re-derives it as the regime-keeper).
- **Disposition: ACTIONABLE.** The dispute model's primary control is the window, not the reversal — the reversal is the rare overflow.

## M3 — the REGIME-CONDITIONED cell-set (reframe P5)
*(absence-recognition + lens-shift)*

- **Generic:** the valid loss-bearer×beneficiary cells aren't a fixed grid — they depend on the money-state.
- **Focused (codebase):** the router (P2) determines not just the *mechanism* but the *available cells*:
  - **held** → steer launcher↔jumper (a re-verdict); **no system**, no clawback.
  - **paid + jumper-has-balance** → jumper-clawback OR system-absorbs.
  - **paid + spent** → **system-ONLY** (cap-at-balance + the no-debt ledger force it).
  So the "grid" is a *function* of state, not a free 3×2 the operator picks from blindly.
- **Contrarian:** present the full grid always; let the operator pick any cell. Tested → REJECT: it offers cells that are mechanically impossible (clawback from an empty jumper) — the UI would let the operator choose a transfer the ledger can't make.
- **5-test:** Novel? (the original showed a flat grid — yes). Survives? (the no-debt reality provably removes cells in the paid+spent state). Fertile? (the operator's choice-set narrows automatically by state — fewer wrong choices). Actionable? (the resolve-UI offers only the state-valid cells). Independent? (absence-recognition + lens-shift; consistent with M5).
- **Disposition: ACTIONABLE.** The cells are router-conditioned; the operator never sees an impossible transfer.

## M4 — the dispute as an EVENT, not an entity (P8 / P4)
*(domain-transfer: event-sourcing / append-only ledgers)*

- **Generic:** a dispute resolution IS a compensating ledger event; the "object" is just the record of the claim + that event.
- **Focused (codebase):** lean on the append-only ledger — a REVERSE resolution is "another row in the same story" (the balanced pair), and the `Dispute` is the audit record (claim + chosen cell + the resulting event), keyed `dispute_id`. This is the exact shape of anti-god-mode (never edit; append) + the exactly-once separation (settlement keyed `jump_id`; dispute keyed `dispute_id`).
- **Contrarian:** model the dispute as a mutable status on the jump that flips PAID→REVERSED. Tested → REJECT: a mutable flip IS the edit anti-god-mode forbids; it would also collide with `Settlement(jump_id)` exactly-once.
- **5-test:** Novel? (modest — names the existing invariant as the dispute's shape). Survives? (it's the only shape consistent with the append-only ledger). Fertile? (every correction is "another event"; the jump's full history = settlement + N dispute events). Actionable? (the meaning: a dispute is an event-with-an-audit-record). Independent? (domain-transfer; M1 and M8-invariant converge on it).
- **Disposition: ACTIONABLE** (confirms + names P8 as the dispute's structural shape).

## M5 — the FAULT-TRACKING default: system-absorbs-unless-jumper-fraud (sharpen P6/S4)
*(combination + inversion)*

- **Generic:** who eats the loss should track who was at fault.
- **Focused (codebase):** the OPERATOR makes the verdict, so **a wrong verdict is a PLATFORM error → the SYSTEM absorbs by default** (make the wronged party whole; never pull from the jumper). Clawback-from-jumper is reserved for **jumper-FRAUD** (a fabricated proof that fooled the verdict) — a *different* fault. So the default loss-bearer = **system**, and `loss-bearer=jumper` is the rare fraud branch (capped at balance). This sharpens fault⟂funding into a default that **largely removes the jumper-debt edge** (the common case never touches the jumper).
- **Contrarian:** always claw back from the jumper (the money was "theirs wrongly"). Tested → REJECT: most reversals are the platform's own verdict error, not jumper fraud; clawing back punishes the jumper for the operator's mistake (and hits the no-debt wall).
- **5-test:** Novel? (the original grid was fault-blind — yes). Survives? (just: the party at fault funds the correction; the operator was the verdict authority). Fertile? (it gives the operator a DEFAULT, not a blank grid; collapses the common case to system→wronged-party). Actionable? (a default loss-bearer = system; jumper-clawback gated to a fraud finding). Independent? (combination of fault⟂funding + the operator-is-the-verdict-authority; the inversion M6 converges on it).
- **Disposition: ACTIONABLE.** The default that shrinks P6: system-absorbs unless jumper-fraud.

## M6 — CONTRARIAN-adopt: NEVER claw back from the jumper (inversion → refines to M5)
- **Invert P6:** "a dispute never pulls from the jumper; the platform eats every wrong payout."
- **Tested → REFINE into M5.** The pure form is too strong (a fraudulent jumper who faked proof should not keep the money), but its KERNEL is right and survives: **the default is never-claw-the-jumper** (the platform absorbs its own verdict errors); clawback is the *exception* requiring a fraud finding, capped at balance. So the inversion correctly relocates the burden of proof — clawback must be justified by fraud, not assumed.
- **Disposition: REFINE → adopt as M5's framing** (never-claw-by-default; claw only on proven jumper-fraud).

## M7 — CONTRARIAN-reject: collapse to one regime + the amount question
- **Collapse the two regimes** into "always REVERSE via the DISPUTE pair" (ignore the held shortcut). **Tested → REJECT (confirms the router, P2):** it forces the `DISPUTE_*` types + the system-User + the `_SIGN`-landmine surface onto held money that needs none of it — strictly more machinery + risk for the common case. The router earns its place.
- **Amount (right-size P5):** full-share vs partial. **Lean full-only at launch** — the share (`you_earn`) is the engine's natural unit; partial reversal (a fraction of a share) complicates conservation + the cell math. Partial is a clean GRADUATION (e.g., half-done work), preserved as a flag, not built into the launch meaning.
- **Disposition:** the regime-collapse is REJECTED (confirms P2); full-only-at-launch is an ACTIONABLE right-sizing with partial as a deferred graduation.

---

## Inherited Frame Audit

Seed central assumption = "a dispute is a money correction routed by money-state (the two-regime model)." Challenged in the candidate set? YES — M7's regime-collapse explicitly inverts the router (and is rejected on structural grounds). Piece commitments: P5-as-fixed-grid challenged by M3 (regime-conditioned); P6-jumper-clawback challenged by M5/M6 (system-absorbs-default); P3-needs-an-object challenged by M1 (re-verdict, no object). Audit does NOT fire (every load-bearing commitment has an explicit challenge). Proceed.

## Assembly Check — the emergent right-sizing

Combine the survivors M1 + M2 + M3 + M5:

> **The dispute model right-sizes to a WINDOW + a RE-VERDICT + a DEFAULT — and the feared "hard core" mostly evaporates.** M2 makes `auto_release`-as-a-window keep the *common* dispute in the cheap DEFLECT regime; M1 makes that case a re-verdict with no `Dispute` object; M3 means even when money is paid the operator only sees the *state-valid* cells; and M5 makes the paid case DEFAULT to system-absorbs (no jumper-clawback, no debt) unless a fraud finding. 

**Emergent value none has alone:** the decomposition's hard REVERSE cluster (P4+P5+P6 ≈ 50% of the subtlety) **shrinks** — its scariest part (clawing back from a paid-and-spent jumper into a debt the ledger can't model) becomes a *rare, fraud-gated exception* rather than a core case. The dispute model's spine becomes: **hold for a window → correct via re-verdict while held → when paid, the system makes the wronged party whole by default**. The full grid + clawback + debt machinery is the jumper-fraud graduation. So the model is materially SMALLER + SAFER than the plain "operator-directed transfer (loss-bearer × beneficiary)" implied — and it leans entirely on already-built pieces (`auto_release`, `release_jump`, `close_out`, the solvency reserve) for everything except the rare reversal.

**Per-piece trace:** P1 (M4 names the event-shape), P2 (M7 confirms the router), P3 (M1 re-verdict), P4 (M2 window keeps most out of it; M4 event-shape), P5 (M3 regime-conditioned; M7 full-only), P6 (M5+M6 system-absorbs-default), P7 (M2 window = the lifecycle's clock), P8 (M4 event-not-edit). Every piece received mechanism work.

## Telemetry
- Mechanisms applied: 7 named targets across Absence-recognition, Domain-transfer (×2: chargeback-windows, event-sourcing), Constraint-manipulation (REMOVE), Lens-shift, Combination, Inversion. Generators + Framers both covered.
- Survivors: M1 (ACTIONABLE — DEFLECT-no-object), M2 (ACTIONABLE — window-as-control), M3 (ACTIONABLE — regime-conditioned cells), M4 (ACTIONABLE — event-not-entity), M5 (ACTIONABLE — fault-default system-absorbs), M6 (REFINE→M5), M7 (REJECT-collapse / ACTIONABLE-full-only).
- Convergence: M5 + M6 reach "don't claw the jumper by default" from combination + inversion (different grounds → robust, not spurious).
- Assembly emergent: the WINDOW+RE-VERDICT+DEFAULT right-sizing that SHRINKS the hard REVERSE cluster — the headline.
- Failure modes checked: innovation-without-grounding (every move cites a built piece or prior-art); survival-bias (2 contrarians run; M7-collapse rejected on structural grounds); single-mechanism-trap (7 targets, 2 generators + 3 framers); early-frame-lock (M7 inverted the router).
- **Self-assessment: PROCEED** — survivors are grounded + actionable; the assembly produces a genuinely smaller/safer dispute model; the contrarians confirm the router + relocate the clawback burden.
