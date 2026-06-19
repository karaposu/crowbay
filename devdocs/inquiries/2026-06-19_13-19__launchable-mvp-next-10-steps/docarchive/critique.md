# Critique — Launchable MVP: Next 10 Steps

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_13-19__launchable-mvp-next-10-steps/_branch.md` (consume ALL prior outputs: articulate_simple.md, surfacing.md, sensemaking.md, decomposition.md, innovation.md). Candidates = the 10-step roadmap [E1] + Innovation's 8 survivors (esp. E2 the effort-reshape, E3 cockpit-is-THE-build, E4 rail-is-a-runbook, E5 skip-points, E6 the single safety gate). **Critique focus:** stress-test E2 (is the money half REALLY operator-manual-light, or do settlement's exactly-once + the state machine carry real automation weight?) + E5 (is skipping points safe enough to offer?) + the Synthesis re-test of the inherited commitments (build-order / points-first / proof-done-verify-next / settlement-ships-almost-everything).

---

## Phase 0 — Dimension Construction

### External-anchor checks (run BEFORE evaluating — these are empirical claims about the code)

Per the External-anchor dimension requirement, the roadmap's load-bearing claims about the actual artifact were checked against `src/`, not argued structurally:

| Claim (candidate) | Anchor | Result |
|---|---|---|
| `SETTLEMENT_BACKEND` flag NOT built (B1/S1) | `grep -rn SETTLEMENT_BACKEND src/` | **empty → CONFIRMED unbuilt** |
| money engine unbuilt (no settle/fund/rail service) | `ls src/services/` | only `proofs.py` + `blobstore.py` money-adjacent → **CONFIRMED** |
| `OPERATOR_USER_IDS` already in config (E3 substrate) | `config.py:90` | `OPERATOR_USER_IDS: list[int] = []` → **CONFIRMED** |
| Payment model has `tx_ref` (E4 substrate) | `payment.py:39` | `tx_ref = Column(String(128), nullable=True)` → **CONFIRMED** |
| ledger vocabulary exists | `payment.py:11-16` | ESCROW_HOLD / PAYOUT / COMMISSION / DEPOSIT / WITHDRAWAL → **CONFIRMED (full)** |
| `PROOF_UPLOAD_ENABLED=False` (gated, not removed) | `config.py:37` | `PROOF_UPLOAD_ENABLED: bool = False` → **CONFIRMED** |
| proof-capture built (R4) | filesystem | `proofs.py`, `blobstore.py`, `db/models/proof.py` all present → **CONFIRMED** |
| backend-selector pattern to mirror (S1) | `config.py:77,99` | `CLARIFIER_BACKEND: str = "off"` + a validation guard → **CONFIRMED (proven pattern)** |

**One nuance surfaced by the anchor check:** the "operator role" is an **allow-list in config** (`OPERATOR_USER_IDS`), NOT a DB-level RBAC role. This is sufficient for the cockpit (S3) gate and actually *reinforces* E3 (the auth substrate already exists), but the roadmap should say "operator allow-list," not imply a richer role model.

→ Mechanism-independence: **VALIDATED** (the surviving candidates cite empirical artifacts, not just structural argument).

### Frame-premise test (MANDATORY — Synthesis Trigger; candidate-space rests on 7 inherited priors)

The candidate-space rests on inherited commitments. Per the Frame-premise test, name the load-bearing premises and prosecute each **independently of the candidates**:

- **FP1 — build-once-flip-to-ton** (settlement S4 built backend-agnostic, reused by the flag-flip, NOT rebuilt; "points ships almost everything; only the refund-send differs"). *What-if-wrong:* if settlement is NOT genuinely backend-agnostic, the rail (S9) re-implements the release engine on-chain → S9 balloons from "days" to "weeks," and E4 collapses. *Surfacing evidence:* the settlement finding + the decomposition interface-map both flag this as the load-bearing coupling. **Prosecutable, not yet falsified — held as a conditional (see Sequencing-Reversibility dimension).**
- **FP2 — points-first-is-safe-validation** (points proves the loop with ~zero money risk). *What-if-wrong:* if points behaves materially differently from ton (e.g., the exactly-once path only matters under real concurrency/irreversibility that points never exercises), points-validation gives false confidence and the first real-money run still hits fresh bugs. **Prosecutable — see E5 + Robustness.**
- **FP3 — proof-done-verify-next** (proof-capture R4 built; the verdict is the immediate gap). *What-if-wrong:* if proof-capture is NOT actually built, "verify next" is wrong and step 3 has a hidden prerequisite. *Anchor result: proof artifacts present + `PROOF_UPLOAD_ENABLED=False` → premise HOLDS.*
- **FP4 — rail-is-a-runbook** (launch form = operator signs sends + records tx_ref; zero platform TON code). *What-if-wrong:* if a custodial hot-wallet legally/operationally requires platform-side code (key custody, signing service) before ANY real send, the "runbook" is not zero-code. *Anchor result: tx_ref field exists; depends on FP1. Held as conditional.*

The frame's load-bearing premises ARE nameable (the frame is visible to the prosecutor) → no upstream frame-exit re-pass required.

### Dimensions (weighted by purpose-fitness)

| # | Dimension | Weight | What it asks | Extracted from |
|---|---|---|---|---|
| D1 | **Correctness** | CRITICAL | Does the roadmap reach the smallest end-to-end money loop? Is step-1 really the flag? | sensemaking SV6, meaning-nodes |
| D2 | **Completeness** | CRITICAL | Does it cover fund→prove→verify→settle→withdraw? Anything load-bearing missing/under-weighted? | sensemaking, the loop closure |
| D3 | **Empirical-Grounding** (external anchor) | CRITICAL | Are the claims about the code TRUE? | the anchor checks above |
| D4 | **Sequencing-&-Reversibility-Fit** (project risk) | CRITICAL | Least-reversible (irreversible TON) behind the gate? Does build-once (FP1) hold? | project risk axes, ton-rail finding |
| D5 | **Effort-Weight Accuracy** (the E2 axis) | HIGH | Is "only S1/S3/S5 are real automated builds" accurate, or under-counted? | innovation E2, settlement finding |
| D6 | **Robustness** | HIGH | Survives irreversible-crypto / double-settle / fraud? (E5, E6 live here) | constraints, two-phase-hold |
| D7 | **Inherited-Frame-Soundness** (Synthesis) | CRITICAL | Do FP1–FP4 hold against current evidence? | the 7 priors |
| D8 | **Feasibility** | HIGH | M1 starts now (no external deps)? Cockpit buildable? Rail days-not-weeks? | resource perspective |

*Elegance folded into D1/D5 (the "one loop, two backends" parsimony). Project-specific risk axes present (D4, D5). Frame-premise axis present (D7). External-anchor axis present (D3) and actually exercised. Dimension space spans the failure space — no Axis Absence.*

---

## Phase 1 — Fitness Landscape

- **Viable region** — grounded sequencing + loop-closure + the build-once coupling + the safety gate. Candidates that (a) match the verified code state, (b) close the full loop, (c) put irreversible money behind points-validation + the gate, and (d) classify effort accurately, land here.
- **Dead region** — anything that (a) puts irreversible TON before the loop is validated with no safeguard, (b) mis-states the code, or (c) breaks the build-once coupling (rebuilding settlement on-chain).
- **Boundary region** — candidates that are right in substance but mis-weighted or under-caveated: **E2 (effort mis-bucket on S4)**, **E5 (skip-points needs caveats)**, **E7 (fully-deferred vs pull-one-test-forward)**.
- **Unexplored** — the M1 points-pilot's success *criteria* (internal validation vs real external users) — flagged OPEN in sensemaking, not a roadmap-step defect; out of this critique's candidate set.

---

## Phase 2 — Adversarial Evaluation

### E2 — "the money half is operator-manual + ledger; only S1/S3/S5 are genuinely-new automated builds; S2/S4/S9 are operator-manual-light" — **THE focus**

**Prosecution (strongest case against — substance-axis, applying the claim literally to S4):**
Settlement (S4) is **mis-classified** as operator-manual-light. The settlement finding itself requires S4 to be **exactly-once** — "a unique constraint on the release key + a row-lock." That is genuinely-new automated code with a hard money-correctness invariant: the operator clicks "approve" (that's S3, the verdict), but the **release** — debit escrow → credit Jumper minus commission, atomically, never twice, never pay-AND-refund — is an automated ledger transaction the operator *cannot* perform by hand and *cannot* guarantee idempotent across concurrent clicks/retries. Double-settlement is a real-money bug **on points too**. So S4's *trigger* is operator-manual (the verdict), but S4's *engine* is automated, invariant-bearing code. Placing S4 in the same "operator-manual-light" bucket as S2 (a reversible hold) and S9 (a hand-signed send) under-counts the build.

**Defense (strongest case for):**
E2's *headline* is independently true and survives: the money half IS lighter than "10 big builds" — funding-confirm (S2) and the rail-send (S9) really are operator-manual + a `tx_ref` write (anchor-confirmed: `tx_ref` exists), the cockpit (S3) really is the load-bearing build, and the points→ton delta really is small (the loop is built once). The mis-bucket is one step, not the thesis.

**Collision → REFINE.** The headline holds; the effort-classification is corrected. **S4 moves from "operator-manual-light" to "genuinely-new automated build."** Corrected partition:
- **Genuinely-new automated builds: {S1 flag, S3 cockpit, S4 exactly-once settlement, S5 state machine}** — the loop's automated *engine* (4 pieces, not 3).
- **Operator-manual-light edges: {S2 funding-confirm, S9 rail-send}** — a deposit-confirm + a hold-write; a hand-signed send + a `tx_ref` write.
This is a sharpening, not a kill: "lighter + faster than 10 big builds" survives, but it is **4 automated builds wrapped by 2 manual edges**, not 3 builds with everything else manual. *Purpose-fitness: with the defect left in, the roadmap still does its job (sequence + weight), but the weighting would mislead the user into under-budgeting S4 — the single most correctness-critical piece. The fix lives inside E2's own frame → REFINE.*

### E5 — "skip points; launch directly on operator-manual ton (faster, riskier)" — **the focus**

**Prosecution (high stakes → guilty-until-proven-innocent; user-perspective + failure-case axes):**
Skipping points means the **first** time the end-to-end money loop ever runs, it runs with **real, irreversible TON** against an **unproven** product. Every bug class — the S4 exactly-once bug the E2 analysis just surfaced, a wrong verdict, an escrow mismatch, a fraud ring — now costs real money on day 1, with no chargeback (crypto is irreversible). Points exists precisely to shake out the loop's correctness with **zero money at risk**; the exactly-once invariant is exactly the bug you want surfaced on points, not on-chain. The user said "real money" — but that's the *destination*, and minimal-launch is explicit that points is "the safer first step, not a deferral." Trading the loop's only zero-cost validation for a few days' speed, on a solo-operator launch, inverts the risk.

**Defense (strongest case for):**
E5 is offered as a **user-decision option** (a cousin of the launch-stance), NOT a recommendation — the SAFE default keeps points-first. Bounded by a low cap (a tiny invite pilot at $1–5/task), the blast radius of a first-run bug is small, and the user genuinely may value speed-to-real-money over a points dry-run.

**Collision → REFINE.** E5 survives only **as a flagged option with the irreversibility risk made explicit and bound to E6**. Skipping points *removes the cheap validation*, which makes the before-real-money safety gate (E6) **mandatory, not optional**, and makes a **low cap** a condition of offering it. Corrected framing: E5 is *not* "a viable faster path" of equal safety — it is "a riskier path that trades away the loop's only zero-cost correctness validation; offerable **only** with E6 in place + capped + the irreversibility caveat stated to the user." *Purpose-fitness: presented raw, prosecution wins on D6 Robustness (a money-correctness risk); presented with the caveats, defense holds (it's the user's risk call). The fix is a framing/binding change inside E5's frame → REFINE.*

### E1 — the 10-step two-milestone roadmap (M1→M2)

**Prosecution:** the sequence could be wrong on step-1 (verdict-first feels more "immediate" since proof is built). **Defense + collision:** sensemaking already refuted verdict-first structurally (the verdict *triggers* settlement, which needs the flag + engine + a funded hold) and the anchor confirms `SETTLEMENT_BACKEND` is absent → the flag genuinely is the spine. Critical path S1→S3→S4→S6→S7→S9→S10 is sound. **SURVIVE** — caveat: E1 inherits E2's effort-weighting, so apply the S4 correction (budget S4 as an automated engine, not a manual op).

### E3 — the operator cockpit (S3) is THE central build

**Prosecution:** the one-operator manual-review is a scale bottleneck. **Defense + collision:** that's a *launch form*, not a defect (AI pre-screen is the named graduation E8); the verdict logic is kept separable from the UI (decomposition S3 criteria) so the seam is AI-replaceable. Anchor confirms `OPERATOR_USER_IDS` exists → the auth substrate is there. **SURVIVE — strongly** (reinforced by the E2 finding: the cockpit is where the human renders the verdict that *triggers* the now-correctly-weighted S4 engine).

### E4 — the rail (S9) at launch = a runbook + `tx_ref`, NOT a crypto build (days, not weeks)

**Prosecution (frame-premise FP1/FP4):** "days not weeks" is true **only if** settlement (S4) is genuinely backend-agnostic; if not, S9 re-implements the release on-chain and balloons. **Defense + collision:** anchor confirms `tx_ref` + DEPOSIT/WITHDRAWAL types exist (the runbook's record substrate), and the decomposition explicitly builds S4 once, backend-agnostic, reused by the flag-flip. **SURVIVE — conditional:** make the conditionality explicit — *the rail is days-not-weeks **provided S4 is built backend-agnostic at S1/S4** (FP1); if that coupling is violated, S9 reverts to a real build.* The condition is already in the plan; surface it as the load-bearing assumption.

### E6 — a single before-real-money safety gate (hot-cap + two-phase hold + payout-approval + idempotent settlement)

**Prosecution:** is consolidating four safeguards into "one gate" just relabeling? **Defense + collision:** no — it converts scattered S4/S9/S10 safeguards into one checklist that gates the flag-flip to irreversible money, and the E2 finding (S4's exactly-once is real, invariant-bearing code) makes "idempotent settlement" a concrete gate-bar, while the E5 stress-test makes the whole gate *mandatory* if points is skipped. **SURVIVE — elevated** (load-bearing; it's the convergence point of the E2 and E5 findings).

### E7 — automated money-loop integration test (DEFERRED)

**Prosecution:** full deferral leaves the exactly-once path (now known to be the sharpest bug class) untested by automation through M1. **Defense + collision:** the *full* end-to-end integration test is correctly post-launch (the points pilot S6 is its manual seed). **REFINE (light):** defer the full integration test, but **pull a minimal settlement-idempotency/exactly-once unit test forward into S4/S6** — exactly-once is the bug class points-first exists to catch, so it deserves an automated guard at M1, not post-launch.

### E8 — graduations = the automations the manual launch seeds (deposit-watcher → send-signer → AI pre-screen)

**Prosecution:** none material (post-MVP, out of the launch scope). **Defense + collision:** forward-compatible; the manual launch form IS the seed of each automation. **SURVIVE-as-confirm** (post-MVP; correctly out of the 10 steps).

---

## Phase 3.5 — Assembly Check

The survivors combine into an **emergent, sharper headline** than any single candidate — E2(corrected) + E3 + E4 + E6 assemble:

> **The launchable MVP is ONE automated loop-engine — {S1 flag · S3 cockpit · S4 exactly-once settlement · S5 state machine} — wrapped by two operator-manual edges (S2 funding-confirm, S9 rail-send) and protected by ONE before-real-money safety gate (E6). Points-first validates the engine at zero money-risk before the flag flips the same engine onto irreversible TON.**

The emergent correction to Innovation's headline: the "operator-manual + ledger" framing is right about the **edges** but the **core is a genuinely-automated 4-piece engine** whose exactly-once correctness is *precisely* what points-first (FP2) and the safety gate (E6) exist to protect. This assembly binds the two focus-findings (E2's S4-reclassification and E5's gate-dependency) into one structure. **Assembly SURVIVES** — it is the load-bearing synthesis for the finding.

---

## Phase 3 — Verdicts (summary)

| Candidate | Verdict | Constructive output |
|---|---|---|
| **E1** roadmap | **SURVIVE** | apply the S4 effort-correction to the weighting |
| **E2** effort-reshape | **REFINE** | move **S4 → genuinely-new automated build**; automated engine = {S1,S3,S4,S5}, manual edges = {S2,S9} |
| **E3** cockpit-is-THE-build | **SURVIVE (strong)** | keep verdict logic separable from UI; "operator allow-list" not RBAC role |
| **E4** rail-is-a-runbook | **SURVIVE (conditional)** | explicit: days-not-weeks **iff** S4 built backend-agnostic (FP1) |
| **E5** skip-points | **REFINE** | offer ONLY bound to E6 + a low cap + the irreversibility caveat; not equal-safety to points-first |
| **E6** single safety gate | **SURVIVE (elevated)** | the convergence of E2+E5; idempotent-settlement is a concrete bar; mandatory if points skipped |
| **E7** integration test | **REFINE (light)** | defer the full test; pull a minimal exactly-once unit test forward into S4/S6 |
| **E8** graduations | **SURVIVE-as-confirm** | post-MVP; out of the 10 steps |

---

## Inherited Commitments Re-test (Synthesis Trigger — carried to CONCLUDE)

All five re-tested against **current external evidence**; none inherited-without-re-test.

1. **Build order (proof→verify→settle→rail)** — **HOLDS.** Anchor: proof artifacts present, `PROOF_UPLOAD_ENABLED=False` (gated not removed), no settlement service → settle is genuinely next-unbuilt.
2. **Points-first** — **HOLDS, sharpened.** Anchor: `SETTLEMENT_BACKEND` absent, `CLARIFIER_BACKEND` selector pattern present to mirror. The E2/E5 findings sharpen *why* it matters: points is the zero-cost validation of S4's exactly-once engine.
3. **Proof-done-verify-next** — **HOLDS.** Anchor: proof code present + no verdict mechanism + `PROOF_UPLOAD_ENABLED=False` → the verdict (S3) is the immediate gap.
4. **Settlement "points ships almost everything; only the refund-send differs"** — **HOLDS at the architecture level, REFINED at the effort level.** Anchor: `tx_ref` + DEPOSIT/WITHDRAWAL types exist; settlement built once, reused by the flag-flip. **Correction:** "ships almost everything" is true of the LOOP (points→ton delta is small) but does NOT mean settlement is operator-manual-light — S4's exactly-once engine is genuinely-new automated code regardless of backend.
5. **Rail-is-a-runbook (zero platform TON code at launch)** — **HOLDS, conditional.** Anchor: `tx_ref` (the field the runbook records) exists. Conditional on FP1 (S4 backend-agnostic); if violated, S9 reverts to a real build.

---

## Phase 4 — Coverage + Convergence + Telemetry

**Coverage map:** 8 candidates evaluated (E1–E8); all 8 dimensions exercised; the two focus candidates (E2, E5) given substance-axis + user-perspective + failure-case prosecution; frame-premise prosecution run on FP1–FP4; external anchors checked on every empirical claim.

**Signal: TERMINATE with ranked survivors** (no iteration needed — the candidates were generated + 5-test-cycled in Innovation; Critique confirms-and-corrects rather than overturns).

**Ranked survivors:**
1. **The Assembly** (one automated engine + two manual edges + one safety gate; points-first validates the engine before the irreversible flag-flip) — the load-bearing synthesis.
2. **E1** the roadmap (with the S4 correction) · **E3** the cockpit · **E6** the safety gate — the three pillars.
3. **E4** (conditional on FP1) · **E2** (S4-corrected) · **E5** (caveat-bound) · **E7** (pull-one-test-forward) · **E8** (post-MVP).

**Convergence Telemetry:**
- **Dimension coverage:** COMPLETE — default + project-risk (D4,D5) + frame-premise (D7) + external-anchor (D3, exercised).
- **Adversarial strength:** **STRONG** — produced 3 substantive REFINEs (E2 S4-reclassification; E5 gate-binding; E7 pull-forward), not a rubber-stamp; the headline survived, so not nitpicking.
- **Landscape stability:** **STABLE** — confirms-and-sharpens Innovation; no candidate overturned.
- **Clean SURVIVE exists:** **YES** — E3, E6 (and the Assembly) survive with no critical-dimension caveats.
- **Mechanism-independence:** **VALIDATED** (external anchors cited throughout — actual code checks).
- **Failure modes observed:** **none** — not Rubber-Stamping (real prosecution wins), not Nitpicking (headline + 5 candidates survive), not Wrong-Dimensions/Axis-Absence (frame-premise + external-anchor axes present and exercised), not External-Grounding-Absence (anchors checked).

**Output: PROCEED.** The 10-step roadmap is sound and grounded; the two focus claims are corrected, not killed (E2: S4 is an automated engine, not a manual edge; E5: skip-points is offerable only caveat-bound to E6 + a cap); all five inherited commitments hold against verified code evidence with two sharpenings.
