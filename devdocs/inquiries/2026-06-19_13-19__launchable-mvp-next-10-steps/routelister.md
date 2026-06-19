# Routelister — Launchable MVP: Onward Route-Field

## User Input

territory: `/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_13-19__launchable-mvp-next-10-steps/` (this inquiry's artifacts — _branch.md + the six discipline outputs). goal: "the onward route-field for executing the launchable-MVP 10-step roadmap — enumerate the directions the inquiry's conclusion opens, grounded in the verified code state. The MVP is ONE automated loop-engine {S1 SETTLEMENT_BACKEND flag · S3 operator cockpit · S4 exactly-once settlement · S5 money state machine} wrapped by two operator-manual edges {S2 funding-confirm, S9 TON rail-send} and protected by ONE before-real-money safety gate (E6); points-first (M1) validates the engine at zero money-risk before the flag flips the SAME engine onto irreversible TON (M2). Critical path S1→S3→S4→S6→S7[USER]→S9→S10. Carry: S4 is a genuinely-new automated build; E5 skip-points offerable ONLY bound to E6 + a low cap + the irreversibility caveat; E4 rail-is-days-not-weeks IFF S4 backend-agnostic (FP1); pull a minimal exactly-once test into S4/S6. The launch-stance (S7) is the open USER decision gating M2. Serve: direction/zoom-out + prioritization/critical-path + progress/distance-to-launch." Save route-map → routelister.md; index → _route.md (fresh).

---

## Map Header

- **Run mode:** root / project-space (breadth) · **Entry:** fresh
- **Identities enumerated:** 15 routes · **Excluded:** 2
- **High-priority:** 8 (the critical path S1→S3→S4→S6→S7→S9→S10 + the safety gate E6)
- **At-a-glance distance-to-launch:** M1 (the points engine, S1–S6) is buildable NOW with zero external deps; M2 (S7–S10) is gated on the USER launch-stance + TON creds + legal. **The immediate next move is R1 (S1, the flag).**

---

## Route Index

| # | Direction | grain | kind | engagement | Priority | Milestone |
|---|---|---|---|---|---|---|
| R1 | the `SETTLEMENT_BACKEND` flag + points backend | project | teleological | DEVELOP | **HIGH** | M1 · step 1 |
| R2 | task funding + escrow-hold | project | teleological | DEVELOP | MED | M1 · step 2 |
| R3 | the operator cockpit (verdict + review console) | project | teleological | DEVELOP | **HIGH** | M1 · step 3 |
| R4 | exactly-once settlement (the release engine) | project | teleological | DEVELOP | **HIGH** | M1 · step 4 |
| R5 | the money state machine + notifications | project | teleological | DEVELOP | MED | M1 · step 5 |
| R6 | the end-to-end points pilot | project | epistemic | TEST | **HIGH** | M1 · step 6 |
| R7 | the launch-stance decision | project | teleological | PURSUE-SEED | **HIGH** | gate · step 7 [USER] |
| R8 | wallet linkage (receive TON) | project | teleological | DEVELOP | MED | M2 · step 8 |
| R9 | the TON rail (flip to `ton`) | project | teleological | DEVELOP | **HIGH** | M2 · step 9 |
| R10 | the trust/legal floor + launch | project | teleological | DEVELOP | **HIGH** | M2 · step 10 |
| R11 | the single before-real-money safety gate | project | epistemic | CONSOLIDATE | **HIGH** | cross-cutting |
| R12 | the skip-points launch option | project | epistemic | REFRAME | MED | cross-cutting (user-decision) |
| R13 | the gateway first-boot + healthcheck harden | project | teleological | DEEPEN | MED | infra prereq (enables R3) |
| R14 | the automated money-loop integration test | project | epistemic | TEST | LOW | deferred (minimal slice → R4/R6) |
| R15 | the graduations (deposit-watcher → send-signer → AI pre-screen) | project | teleological | INVESTIGATE-FRONTIER | LOW | post-MVP frontier |

---

## Per-Route Records

### R1 — the `SETTLEMENT_BACKEND` flag + points backend  ·  **the immediate next move**
- **Goal:** the launchable MVP's money spine · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build the `SETTLEMENT_BACKEND = off|points|ton` selector + a points ledger op (credit/debit a points balance) the whole money loop writes through.
- **WHY (territory-evidence):** sensemaking fixed step-1 = the flag (the verdict *triggers* settlement, which needs the engine + a funded hold); critique confirmed via anchor — `SETTLEMENT_BACKEND` is **absent in `src/`**, and the `CLARIFIER_BACKEND` selector-with-validation pattern (`config.py:77,99`) is the proven template to mirror. The spine every other money route hangs off.
- **Priority:** HIGH  ·  **Confidence:** HIGH (design is settled; pattern exists)
- **Guidance Mode:** full
  - · "mirror `CLARIFIER_BACKEND`'s selector + validation guard" (bc it's the proven in-repo pattern — `config.py:77,99`)
  - · "write the loop through the selector, never a hardcoded backend" (bc the flag-flip to `ton` (R9) only works if every money write goes via the selector)
  - **Meaning-gaps:**
    - the points-balance storage (derive from the Payment ledger vs a new balance field) — mid — the ledger model already has the type vocabulary (DEPOSIT/PAYOUT/etc., `payment.py:11-16`); decide derive-vs-store before R2/R4 build on it
    - the `off` vs `points` boot semantics — low — safely stubbable; `off` = today's behavior
- **Depth-link:** none (not yet drilled)

### R3 — the operator cockpit (verdict + review console)  ·  **THE central build**
- **Goal:** the human-in-loop verdict that triggers settlement · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** flip `PROOF_UPLOAD_ENABLED` on; build an operator screen showing the recording vs the expected outcome → approve/reject → Jump SUBMITTED→VERIFIED/REJECTED.
- **WHY:** critique ranked this the load-bearing new component (E3 SURVIVE-strong); the auth substrate exists (anchor: `OPERATOR_USER_IDS` at `config.py:90` — an allow-list, not RBAC, which is sufficient). The one-operator manual review is the *launch form* (AI pre-screen is the R15 graduation), so the seam must stay AI-replaceable.
- **Priority:** HIGH  ·  **Confidence:** MED (UI shape open; the verdict→settlement contract is clear)
- **Guidance Mode:** full
  - · "keep the verdict logic separable from the UI" (bc R15's AI pre-screen replaces the human at exactly this seam — decomposition S3 criteria)
  - · "the gateway first-boot (R13) is the small prereq" (bc the verdict needs proof actually flowing through the `--local` path)
  - **Meaning-gaps:**
    - the verdict→settlement trigger contract (what R4 receives) — high — it's the load-bearing seam between the cockpit and the exactly-once engine; wrong here reworks both
    - the operator-review UX (web vs Telegram-side; queue model) — low — safely deferrable; start minimal
    - the SUBMITTED→VERIFIED/REJECTED state authority (cockpit vs R5 state machine) — mid — decide who owns the transition before R5
- **Depth-link:** none

### R4 — exactly-once settlement (the release engine)  ·  **critique-corrected: a genuinely-new automated build**
- **Goal:** the verdict releases the hold, exactly once · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** verified → PAYOUT (− COMMISSION) to the Jumper; rejected/expiry → refund the Launcher; built **backend-agnostic** against R1, with exactly-once enforced.
- **WHY:** **critique's headline correction (E2 REFINE):** S4 is NOT operator-manual-light — its exactly-once release (unique constraint on the release key + a row-lock) is the load-bearing money-correctness code, automated regardless of backend. The settlement finding's "points ships almost everything" holds at the *architecture* level (anchor: `tx_ref` + DEPOSIT/WITHDRAWAL types exist) but does NOT make S4 a manual edge.
- **Priority:** HIGH  ·  **Confidence:** MED (the exactly-once mechanism is the open risk)
- **Guidance Mode:** full
  - · "define the release-key + unique-constraint + row-lock first" (bc exactly-once is the bug class points-first (R6) exists to catch cheaply)
  - · "build it backend-agnostic NOW (FP1)" (bc R9 reuses this engine by flipping the flag — if it's not backend-agnostic, R9 balloons from days to weeks)
  - **Meaning-gaps:**
    - the release-key definition (what makes a settlement idempotent — jump-id? verdict-id?) — high — the correctness invariant; a wrong key admits double-pay
    - the backend-agnostic interface shape (where points/ton differ — only the send) — high — FP1; getting the seam wrong is what makes R9 a real build instead of a flag-flip
    - commission-at-payout calc — low — derivable from the held amount; safely deferrable
- **Depth-link:** none

### R6 — the end-to-end points pilot  ·  **the zero-cost validation (M1 capstone)**
- **Goal:** prove the loop works before any money risk · **grain:** project-space · **kind:** epistemic · **engagement-type:** TEST
- **Movement:** a real run — post a points-funded task → jump → record + submit proof → operator reviews → points settle → notifications fire.
- **WHY:** this is *why points-first exists* (critique sharpened FP2) — it validates the R1–R5 engine, especially R4's exactly-once path, at zero irreversible-money risk. It is the M1/M2 boundary's left side.
- **Priority:** HIGH  ·  **Confidence:** HIGH (it's a validation run, not a build)
- **Guidance Mode:** compact
  - · "pull a minimal exactly-once / double-submit test into here (and R4)" (bc critique's E7 REFINE — the full integration test (R14) defers, but the exactly-once slice is the highest-value guard and belongs at M1)
- **Depth-link:** none

### R7 — the launch-stance decision  ·  **the open USER decision · the M1/M2 gate**
- **Goal:** set the weight of the real-money floor · **grain:** project-space · **kind:** teleological · **engagement-type:** PURSUE-SEED
- **Movement:** decide real-money-public vs controlled-capped/invite vs points-only (controlled recommended); a recorded decision that gates M2 and sets R10's weight.
- **WHY:** the ONE genuine open decision (sensemaking's single OPEN; surfacing E1). It gates building the rail (R9) and the floor (R10). Routelister lists it as a direction; **the user takes it** (not routelister's to decide — NOT-list).
- **Priority:** HIGH  ·  **Confidence:** HIGH (3 named options; the recommendation is controlled-capped)
- **Guidance Mode:** compact
  - · "surface it DURING M1 so it's decided by the time M1 finishes" (bc it gates M2's start — decomposition dependency order)
  - · "it is a cousin of R12 (skip-points)" (bc both are launch-pacing decisions; decide them together)
- **Depth-link:** none

### R9 — the TON rail (flip to `ton`)  ·  **the real-money backend**
- **Goal:** move real value · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** the custodial hot-wallet + an operator runbook; flip `SETTLEMENT_BACKEND=ton`; the refund/payout SEND is the only on-chain delta (operator signs by hand, records `tx_ref`).
- **WHY:** critique E4 SURVIVE-conditional — "days not weeks **IFF** R4 is backend-agnostic (FP1)"; anchor confirms `tx_ref` exists (the field the runbook records). The rail's launch form is a runbook + a `tx_ref` write, NOT platform TON code.
- **Priority:** HIGH  ·  **Confidence:** MED (custody/signing + the FP1 dependency are the risks)
- **Guidance Mode:** full
  - · "depends on R4 being backend-agnostic — verify that BEFORE starting R9" (bc FP1; if violated, the rail reverts to a real on-chain build)
  - · "the send is operator-manual at launch (sign + record `tx_ref`)" (bc the rail finding's zero-platform-TON-code launch form)
  - **Meaning-gaps:**
    - custodial key custody + signing flow — high — the real-money trust root; needs a deliberate decision (hot-wallet handling, who signs)
    - the hot-cap + sweep mechanics — mid — part of R11's gate; bounds blast radius
    - the deposit-confirm runbook (watch-the-chain → write ESCROW_HOLD) — mid — the S2/funding edge on the `ton` backend
- **Depth-link:** none

### R10 — the trust/legal floor + launch  ·  **the launch gate**
- **Goal:** make real money safe enough to launch · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** identity floor + payout-approval (operator approves above a threshold); platform ToS + crypto-risk disclosure (accepted at funding); the two-phase claw-back hold; the operator runbook; first **capped** real funds.
- **WHY:** the only protection for irreversible crypto payouts (surfacing D2–D4); its weight is set by R7. Several of its parts are also R11's gate-bars.
- **Priority:** HIGH  ·  **Confidence:** MED (legal content needs real input)
- **Guidance Mode:** full
  - · "its weight is set by R7 (the stance)" (bc a capped/invite launch needs a lighter floor than a public one)
  - · "share the irreversibility safeguards with R11" (bc payout-approval + two-phase hold are both floor-parts and gate-bars)
  - **Meaning-gaps:**
    - the ToS + crypto-risk disclosure content — high — needs real legal review; not a code task
    - the payout-approval threshold — mid — a policy number; decide with R7
    - the two-phase claw-back window length — mid — the only remedy for an irreversible mis-pay; calibrate to dispute-resolution time
- **Depth-link:** none

### R11 — the single before-real-money safety gate  ·  **the E2/E5 convergence**
- **Goal:** one checklist that gates the flag-flip to irreversible money · **grain:** project-space · **kind:** epistemic · **engagement-type:** CONSOLIDATE
- **Movement:** gather the scattered irreversibility safeguards — hot-cap + two-phase hold + payout-approval + **idempotent settlement** — into ONE gate crossed before `SETTLEMENT_BACKEND=ton`.
- **WHY:** critique E6 SURVIVE-elevated — the convergence point of the two focus-findings: R4's exactly-once makes "idempotent settlement" a concrete bar, and R12 (skip-points) makes the whole gate *mandatory*. Today these safeguards are scattered across R4/R9/R10.
- **Priority:** HIGH  ·  **Confidence:** MED (the bars exist; the consolidation is new)
- **Guidance Mode:** compact
  - · "make it a literal pre-flip checklist" (bc its value is being ONE crossing-point, not four scattered properties)
  - **Meaning-gaps:**
    - which bars are mandatory vs cap-dependent — mid — a low cap (R7) may relax some; decide with the stance
    - the gate's enforcement form (a runbook step vs a code guard) — low — start as a runbook checklist; harden later
- **Depth-link:** none

### R2 — task funding + escrow-hold  *(operator-manual-light edge)*
- **Goal:** hold a Launcher's budget against a task · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP · **Priority:** MED · **Confidence:** HIGH
- **Movement:** a funding service writes an `ESCROW_HOLD` (points) tied to the task; "err toward not-funded" (the funding finding).
- **WHY:** parallel to R3 after R1 (decomposition: S2∥S3); a simpler ledger write than R4 (a reversible hold, no exactly-once-release invariant) — confirms critique's placement of S2 as a light edge.
- **Guidance Mode:** compact · "ESCROW_HOLD type already exists (`payment.py:14`)" (bc the ledger vocabulary is built; this is a service over it)
- **Depth-link:** none

### R5 — the money state machine + notifications  *(the connective tissue)*
- **Goal:** thread the loop's states + notify the right person · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP · **Priority:** MED · **Confidence:** MED
- **Movement:** `funded → submitted → under_review → verified|rejected → paid|refunded`; each transition notifies via the existing notifier.
- **WHY:** decomposition's "connective tissue" alongside R2–R4; critique confirmed it as a genuine automated build (part of the engine, with R4).
- **Guidance Mode:** compact · "reuse the existing `notifier.py`" (bc notifications infra is built — surfacing A1) · "settle the state authority with R3" (bc the cockpit also writes SUBMITTED→VERIFIED)
- **Depth-link:** none

### R8 — wallet linkage (receive TON)
- **Goal:** where a Jumper/Launcher receives TON · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP · **Priority:** MED · **Confidence:** HIGH
- **Movement:** capture a TON address / @username; paste-an-address is the lean form (nothing stored).
- **WHY:** no code dep on M1 — can be prepped during M1; needed by R9. The wallet-linkage finding: pay-to-@username with a paste fallback.
- **Guidance Mode:** compact · "paste-an-address is the lean launch form" (bc the wallet-linkage finding — defer @username resolution)
- **Depth-link:** none

### R12 — the skip-points launch option  *(caveat-bound user-decision)*
- **Goal:** a faster (riskier) path to real money · **grain:** project-space · **kind:** epistemic · **engagement-type:** REFRAME · **Priority:** MED · **Confidence:** MED
- **Movement:** reframe the M1→M2 sequence — skip the points pilot (R6) and launch directly on operator-manual `ton`.
- **WHY:** critique E5 **REFINE** — offerable **ONLY** bound to R11 (the gate) + a low cap + the explicit irreversibility caveat; it trades away the loop's only zero-cost validation, so it is NOT equal-safety to points-first. A cousin of R7.
- **Guidance Mode:** compact · "never present as equal-safety to points-first" (bc it removes R6's zero-cost validation of R4's exactly-once engine) · "bind to R11 + a low cap" (bc skipping the cheap validation makes the safety gate mandatory). **The user decides; routelister only lists it.**
- **Depth-link:** none

### R13 — the gateway first-boot + healthcheck harden  *(infra prereq, enables R3)*
- **Goal:** the proof path actually flows · **grain:** project-space · **kind:** teleological · **engagement-type:** DEEPEN · **Priority:** MED · **Confidence:** HIGH
- **Movement:** the first real `--build` boot of the committed gateway stack; verify the gateway `nc` healthcheck line; harden `depends_on` service_started → service_healthy (closes R4 of the prior inquiry).
- **WHY:** the just-committed work's next step (surfacing E3); R3 (the cockpit) needs proof flowing through the `--local` path, and `PROOF_UPLOAD_ENABLED` flips on as part of R3 — so this is the small infra gate before R3.
- **Guidance Mode:** compact · "this is a prereq for R3, not money-loop" (bc it enables proof flow; sequence it just before/with R3)
- **Depth-link:** the prior inquiry `2026-06-19_12-33__healthcheck-integration-harmony/` (the staged gate to harden)

### R14 — the automated money-loop integration test  *(deferred; minimal slice pulled forward)*
- **Goal:** catch loop regressions automatically · **grain:** project-space · **kind:** epistemic · **engagement-type:** TEST · **Priority:** LOW · **Confidence:** MED
- **Movement:** a scripted end-to-end test of the whole money loop (the automated form of R6's manual pilot).
- **WHY:** critique E7 **REFINE** — the *full* test defers post-launch, but the **minimal exactly-once / double-submit slice pulls forward into R4/R6** (the highest-value guard). Listed here so the full form isn't lost.
- **Guidance Mode:** compact · "the minimal exactly-once slice belongs at M1 (R4/R6); the full integration test is post-launch" (bc critique's pull-forward)
- **Depth-link:** none

### R15 — the graduations (deposit-watcher → send-signer → AI pre-screen)  *(post-MVP frontier)*
- **Goal:** scale the manual launch as volume proves it · **grain:** project-space · **kind:** teleological · **engagement-type:** INVESTIGATE-FRONTIER · **Priority:** LOW · **Confidence:** HIGH
- **Movement:** the automations the manual launch SEEDS — automate the deposit-watcher (the rail's first automation), then the send-signer, then AI pre-screen the verdict (R3's seam).
- **WHY:** innovation E8 / extrapolation — the launch form is the manual seed of each automation; forward-compatible, explicitly post-MVP (out of the 10 steps). Listed as a frontier so the scale-path is visible without entering it.
- **Guidance Mode:** compact · "do NOT enter before launch" (bc each graduation is seeded by — and justified by the saturation of — its manual launch form)
- **Depth-link:** none

---

## Excluded (candidate-concepts considered + rejected, with reasons)

- **The clarifier (task-consumer LLM)** — `CLARIFIER_BACKEND=off`, in-progress. **Excluded:** engaging it does NOT advance the launch-MVP goal — sensemaking + critique both confirm it is substrate / parallel polish, NOT on the money-loop critical path (tasks post directly). It re-enters scope only if the user reopens the product-quality frontier. *(Its selector pattern IS reused by R1 — but that's R1's guidance, not a route of its own.)*
- **The build-once-flip coupling (FP1) as a standalone route** — **Excluded as a separate identity:** it is not a distinct direction but a *how-to-build constraint* on R4 (build backend-agnostic) and a *precondition* on R9 (verify before starting). Folded into R4's and R9's guidance rather than over-split into its own route.

---

## Telemetry

- **Mode:** root / project-space (breadth) · **Entry:** fresh
- **Identities enumerated:** 15 · **routes by kind:** teleological 10 (R1–R5, R7–R10, R13, R15), epistemic 5 (R6, R11, R12, R14) · **high-priority:** 8
- **Individuations made:** 15 · **uncertain-individuations flagged:** 1 (R14 integration-test vs R6 pilot — kept split per lean-to-split; the minimal slice folds into R4/R6, the full form stays R14) · **stale entries:** 0 (fresh)
- **Convergence:** reached — territory swept at identity resolution; the 10 roadmap steps + 5 cross-cutting/deferred survivors all enumerated; a re-sweep yields no new identities.
- **Frontier flags:** 1 (R15 — the post-MVP automation frontier, listed-not-entered)
- **LAYER 1 checked:** Over-merge (no — leaned to split, e.g. R14≠R6, R12≠R7) · Under-coverage (no — all 10 steps + the 8 survivors covered) · Wrong-grain (no — identities not manifestations; the 10 steps are distinct concepts) · Goal-loss (no — every route typed against the execute-the-roadmap goal) · Type-misassignment (no — kinds verified against the membership test) · Index-drift (n/a — fresh)
- **LAYER 2 checked:** Selection-creep (no — R7/R12 explicitly left to the USER; no winner picked) · Process-coupling (no — routes engage concepts, not the traverse loop; no terminate/widen moves) · Description-collapse (no — all prescriptive) · Manifestation-dump (no — compact, one route per identity)
- **Self-assessment: PROCEED** — the onward route-field is enumerated, typed, and grounded in verified code; the critical path is the 8 HIGH routes (S1→S3→S4→S6→S7→S9→S10 + E6); the immediate next move is R1 (the flag).
