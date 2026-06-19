# Innovation — Launchable MVP: Next 10 Steps

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_13-19__launchable-mvp-next-10-steps/_branch.md` (+ prior `surfacing.md`, `sensemaking.md`, `decomposition.md`)

---

## Seed + Methodology Mode

**Seed (Dissatisfaction/Gap):** is the 10-step roadmap the leanest/fastest path to a launchable MVP? The decomposition flagged S3 (the operator console), S9 (the rail), S10 (the floor) as the "heavy three" — and the "build-once-flip-to-ton" coupling. Can the effort be reshaped?

**Methodology-mode consideration:**
- **Inherited mode:** Standard default — elaborate the committed 10-step roadmap.
- **Alternative named:** Contrarian-rethink — challenge whether the *full points loop first* / *10 automated builds* is the leanest path.
- **What follows under the alternative:** the candidate space foregrounds "the launch form of the money half is operator-manual + ledger, not automated payments" + "skip points, launch on operator-manual ton."
- **Decision:** **default mode**, with the contrarian force-applied via the **Inherited Frame Audit** (challenge "build the full automated loop first").

---

## Generate (7 mechanisms)

### Lens Shifting (Framer)
- **generic:** the lens is **product-proof vs real-money-now** — under "prove the product," M1 (points) is essential; under "the user wants real money now," M1 looks like a detour.
- **focused:** under the "**one operator does everything manually at launch**" lens, the FIRST version of every money step is MANUAL (the rail finding's runbook; the verdict = an operator screen; funding = the operator confirms) → the leanest MVP is "the operator runs the loop; the platform records it."
- **contrarian:** reframe "launchable MVP" → a **concierge/manual MVP** (the operator runs the loop semi-manually for the first N tasks) BEFORE automating — humans in MORE seats than the roadmap assumes, automate as volume proves it.

### Combination (Generator)
- **generic:** S3 (verdict) + S4 (settlement) + the operator → **the operator cockpit** (one screen: review → approve/reject → fires settlement). Minimal-launch already named this.
- **focused (a real insight):** S1 (the flag) + S9 (the rail-as-runbook) → the `ton` backend's **LAUNCH FORM is ALSO manual** (the operator signs sends by hand — "zero platform TON code at launch"). So `SETTLEMENT_BACKEND=ton` at launch = the operator sends + records `tx_ref` (which the Payment model **already has**). **S9 is a runbook + a tx_ref field, NOT a crypto-integration build — days, not weeks.**
- **contrarian:** points + real money → could you **SKIP points** and run the loop on operator-manual `ton` from day 1? Minimal-launch says "the architecture also supports launching directly on TON." So points-first is the SAFE validation, not a hard prerequisite.

### Inversion (Framer)
- **L1:** "build the loop then add real money" → "build the loop with real money from the start (operator-manual)."
- **L2 (system):** "the platform must MOVE the money" → "**the OPERATOR moves the money; the platform RECORDS it**" — the money loop's launch form is record-keeping over an operator's manual actions, not an automated payment system. The MVP's money half is a **LEDGER + an OPERATOR COCKPIT**, not a payment integration.
- **existence-axis (could the count of NEW automated subsystems be ZERO?):** nearly YES — the launch form is a ledger (a model that exists) + a backend-flag + an operator cockpit + the manual operator. **The only genuinely-new automated code is the flag (S1) + the cockpit (S3) + the state machine (S5).** Funding (S2), settlement-send, and the rail (S9) are operator-manual + ledger ops at launch.

### Constraint Manipulation (Framer) — both directions
- **ADD:** "ONE operator does everything manually at launch" → forces the leanest form of every step (cockpit + ledger; no automation).
- **REMOVE:** "drop the must-prove-on-points-first constraint" → opens launching directly on operator-manual `ton` (skip M1's pilot) or a tiny real-money operator pilot. The points stage is removable if the user accepts more risk / wants real money faster.

### Absence Recognition (Generator) — both levels
- **patch-level:** ABSENT — **a single "before-real-money safety gate"** (the irreversibility safeguards — the hot-cap, the two-phase hold, payout-approval, idempotent settlement — are scattered across S4/S9/S10; gather them as ONE gate before real funds).
- **redesign-level:** ABSENT — an **automated money-loop integration test** (the points pilot S6 is its manual seed; a scripted end-to-end test is the automated form). Deferred.
- **already-present-in-different-form:** `OPERATOR_USER_IDS` is **already in config** + the Payment model has `tx_ref` + the operator role exists → the operator-cockpit substrate is partly there.

### Domain Transfer (Generator) — native + different
- **native (marketplaces — early Airbnb/Uber):** "**do things that don't scale**" / the concierge MVP — early marketplaces ran ops manually (matching, payouts) before automating. → operator-manual launch is the standard marketplace-MVP pattern.
- **different (real-estate escrow agent):** a human escrow agent holds funds + releases on sign-off. → the operator IS the escrow agent at launch; the platform is the ledger + the cockpit. Custodial-manual is the proven pattern.

### Extrapolation (Generator)
- at launch: operator-manual loop (cockpit + ledger + runbook). At 10×: the manual review + sends saturate → automate the **deposit-watcher** (the rail's first automation), then the **send-signer**, then **AI pre-screen** the verdict. The launch form is the manual SEED of each automation; the roadmap's "graduations" are exactly these → forward-compatible.

---

## Inherited Frame Audit — FIRED + SATISFIED (the effort reshape)

**Seed central assumption:** "build the full points loop first (M1), then flip to real money (M2) — a 10-step sequence of automated builds."
**Challenged?** YES — the Inversion existence-axis, the Combination contrarian (skip points), Constraint REMOVE, and the Domain concierge-MVP all challenge it. Making it explicit + testing:

- **Challenge candidate:** "Don't build a 10-step *automated* loop. The launch form is a **LEDGER-BACKED OPERATOR COCKPIT + a manual runbook**: the operator confirms funding, reviews proof, clicks approve/reject, and (on `ton`) signs the send by hand + records `tx_ref`. The only genuinely-new automated code is the **backend-flag (S1) + the cockpit (S3) + the state machine (S5)**; funding (S2), settlement (S4), and the rail (S9) are operator-manual + ledger ops at launch. Points is the optional safe pilot, not a prerequisite."
- **Test / counter:** is skipping points too aggressive? Points proves the product with ZERO money risk; skipping it launches real money against an unproven product (fraud/dispute risk). So the SAFE default keeps M1 (points pilot) — BUT the **insight holds and reshapes the effort**: the heavy-looking steps (funding, settlement, rail) are mostly operator-manual + ledger at launch.
- **RESOLUTION (the sharpening):** the 10 steps stand, but their **WEIGHT is reshaped** — the only genuinely-new automated builds are **S1 (flag), S3 (operator cockpit — THE central build), S5 (state machine)**; **S2/S4/S9 are mostly operator-manual + ledger ops (cheap)**. The points-first sequence is the SAFE default; launching directly on operator-manual `ton` (skip points) is a viable faster-but-riskier alternative (a cousin of the launch-stance decision). The roadmap is **lighter + faster than "10 big builds" suggests.**

---

## Test (5-test cycle) + Disposition

| # | Output | Novel | Survives | Fertile | Actionable | Mech-indep | Disposition |
|---|---|---|---|---|---|---|---|
| **E1** | the 10-step two-milestone roadmap (M1→M2) | (from sensemaking) | yes | the plan | the sequence | grounded | **ACTIONABLE** |
| **E2** | **the money half's launch form = operator-manual + ledger; only S1/S3/S5 are new automated builds** | yes (reshapes effort) | survived the frame audit | lighter estimate | re-weight the plan | inversion + combination + domain converge | **ACTIONABLE** |
| **E3** | **the operator cockpit (S3) is THE central build** (review→verdict→settlement + manual fund/payout/refund) | yes | yes | the human-in-loop seam | build it well | combination + the existing OPERATOR_USER_IDS | **ACTIONABLE** |
| **E4** | **the rail (S9) at launch = a runbook + `tx_ref`, NOT a crypto build** (days, not weeks) | yes | yes | de-risks the scary step | the runbook | combination (rail-is-a-runbook) | **ACTIONABLE** |
| **E5** | **the skip-points option** — launch directly on operator-manual `ton` (faster, riskier) | yes | yes (as an option) | a faster path | a user choice | constraint REMOVE + contrarian | **ACTIONABLE (user-decision; a cousin of the stance)** |
| **E6** | **a single before-real-money safety gate** (hot-cap + two-phase hold + payout-approval + idempotent settlement) | yes | yes | one checklist | gather S4/S9/S10's safeguards | absence-patch | **ACTIONABLE** |
| **E7** | an automated money-loop integration test (S6's automated form) | redesign | yes | catches regressions | — | absence-redesign | **DEFERRED** — revive post-launch |
| **E8** | the graduations = the automations the manual launch seeds (deposit-watcher, send-signer, AI pre-screen) | (confirms) | yes | the scale path | post-MVP | extrapolation | **ACTIONABLE (post-MVP, already in the roadmap)** |

---

## Assembly Check

The survivors reshape the roadmap's MEANING (the headline):

> The 10 steps stand, but **the launchable MVP's money half is a LEDGER-BACKED OPERATOR COCKPIT + a manual runbook, not an automated payment system.** The only genuinely-new automated code is the backend-flag **(S1)**, the operator cockpit **(S3 — THE central build)**, and the money state machine **(S5)**. Funding **(S2)**, settlement **(S4)**, and the rail **(S9)** are operator-manual + ledger ops at launch — **cheap** (the rail is a runbook + `tx_ref`, days not weeks). So the roadmap is **lighter + faster than "10 big builds"** suggests. The safe path proves the loop on points **(M1)** before flipping to real money **(M2)**; the faster-riskier alternative **(E5)** skips points and runs operator-manual `ton` from day 1 (the user's call). Gather the irreversibility safeguards into one **before-real-money safety gate (E6)**.

Emergent value: the frame audit didn't flip the sequence — it **reshaped the effort** (the money half is light + operator-manual), identified **the cockpit (S3) as the load-bearing build**, **de-risked the rail (S9)** (a runbook, not crypto code), and surfaced the **skip-points faster path (E5)**. Net additions beyond sensemaking/decomposition: E2 (the effort reshape), E3 (the cockpit is THE build), E4 (the rail is a runbook), E5 (the skip-points option), E6 (the single safety gate).

---

## Telemetry

- Generators applied: **4/4** (Combination, Absence, Domain-Transfer, Extrapolation) · Framers applied: **3/3** (Lens, Inversion, Constraint)
- Convergence: **YES** — "the money half is operator-manual + ledger; the cockpit is THE build" converges from Inversion (existence-axis) + Combination (rail-is-a-runbook) + Domain (concierge MVP) + Constraint ADD (one operator) — ≥3 independent grounds.
- Survivors tested: **8** (7 ACTIONABLE · 1 DEFERRED).
- Inherited Frame Audit: **fired + satisfied** — the contrarian "skip the automated loop / skip points" was generated AND tested, reshaping the effort (avoids Survival Bias) while keeping the safe points-first default.
- Failure modes observed: **none** (generated before testing; 7 mechanisms; the audit forced the contrarian; all tested; no exhaustion; the uncomfortable operator-manual + skip-points alternatives surfaced).
- **Overall: PROCEED** — sufficient coverage + convergence + tested survivors. Critique focus: stress-test E2 (is the money half REALLY operator-manual-light, or does settlement's exactly-once + the state machine carry real automation weight?) + E5 (is skipping points actually safe enough to offer?).
