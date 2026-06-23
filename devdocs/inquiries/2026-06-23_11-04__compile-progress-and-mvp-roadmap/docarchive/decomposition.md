# Decomposition — compile progress + MVP roadmap

## User Input

`_branch.md` + CONSUME `sensemaking.md` (SV6 + 6 claims + the Inherited-Commitments re-test) + `surfacing.md` (build-state map). Decompose into TWO structures: (I1) the COMPILE (inversion + build-state map + prior-step reconcile) and (I2) the ROADMAP as ~12-14 dependency-ordered STEP-PIECES — the dependency order IS the roadmap sequence; the question-tree IS each step's what+done-definition. Coupling map + question-tree + interfaces + dependency order + self-eval. SETTLED vs OPEN. A roadmap, NOT executing it. (Full whole + candidate 13 steps + hidden coupling + interfaces + settled/open supplied.)

**The whole, in one paragraph (Step-1 prerequisite — from SV6):** The money loop the last two reviews called "the largest gap" is now built, wired to a real endpoint, and unit-tested — but switched off and never run live (WIRED-NOT-RUN). So the path to a launchable MVP is overwhelmingly *activation and proving*, not building: turn on the flags, boot the Telegram gateway, run a live points pilot to prove the seams unit tests can't, then — gated on one founder decision (the launch-stance) — stand up the small real-money delta (wallet-linkage, a TON send runbook, a legal floor, a safety gate) and launch capped real money. The compile is the substrate that makes the roadmap activation-heavy.

---

## Step 1 — Coupling Map (coupling topology)

```
┌─ I1 COMPILE (the substrate) ──────────────────────────────┐
│  PC-INVERSION ── PC-BUILD-STATE-MAP ── PC-PRIOR-RECONCILE  │
│  (tightly coupled — one status picture)                   │
└───────────────┬───────────────────────────────────────────┘
        (the build-state map feeds the activate-vs-build tagging — thin, one-way)
                ▼
┌─ I2 ROADMAP ──────────────────────────────────────────────────────────────────────┐
│                                                                                     │
│  M1 ACTIVATE + PROVE (no external deps)                                             │
│     R1 points-backend ──┐                                                           │
│     R2 gateway → R3 proof-upload → R4 console-verify ──┤                            │
│                                                        ├─▶ R5 PILOT → R6 harden     │
│                              (the gateway dependency chain — strong)                │
│                                              │ (proven loop)                        │
│                                              ▼                                      │
│              ╔═══ R7 LAUNCH-STANCE (decision-node; decide-during-M1) ═══╗  ── gates ─┐
│              ║  fans out to ALL of M2 + sizes R10's weight             ║            │ │
│              ╚═══════════════════════════════════════════════════════╝            │ │
│                                                                                    ▼ │
│  M2 REAL-MONEY FLOOR + LAUNCH (gated on R7)                                          │
│     R8 wallet-linkage (PARALLEL — no code dep; prep during M1) ──▶ R9 TON rail      │
│     R9 TON-rail ─┐                                                                  │
│     R10 legal-floor ─┼──▶ R12 SAFETY GATE (consolidation node; + the built          │
│     R11 clawback+dispute ─┘     exactly-once) ──▶ R13 capped real-money LAUNCH       │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

**Coupling gradients found:**
- **I1 internal — STRONG:** the inversion, the build-state map, and the prior-reconcile are one status picture (change one → the others move).
- **I1 → I2 — WEAK/one-way:** the build-state map feeds the roadmap's activate-vs-build tagging. The compile is the substrate; the roadmap consumes its conclusions. (This is why the roadmap is activation-heavy.)
- **The gateway chain (R2→R3→R4→R5) — STRONG, nested:** boot the gateway → files flow → proof-upload on → the console has real proof to rule → the pilot is runnable. R2 is the infra prerequisite the whole pilot hangs off (a flaky external dependency — real risk).
- **R1 (points backend) — WEAK to the chain:** independent activation; only converges with the gateway chain at R5 (the pilot needs both money-on and proof-flowing).
- **R5 → R6 — STRONG:** the pilot surfaces seams; R6 fixes them (one prove-then-fix pair).
- **R7 (launch-stance) — DECISION-NODE, high fan-out:** gates all of M2 (R8-R13) and sizes R10's legal weight. Thin interface out (a stance value), high reach.
- **R9/R10/R11 → R12 — STRONG, converging:** the three floor builds + the already-built exactly-once converge into one safety-gate checklist.
- **R8 (wallet) — WEAK/parallel:** no code dependency on M1; prep-able anytime, feeds R9 a send-destination.

**Boundaries (low-coupling cuts):** COMPILE│ROADMAP (the build-state map, one-way) · M1│M2 (the launch-stance gate R7 + the proven loop R6) · within-M1 (R1 ∥ the gateway chain, converge at R5) · within-M2 (R8 parallel; R9/R10/R11 converge at R12). All thin, well-defined.

---

## Step 2 — Boundaries (top-down)

1. **COMPILE (I1)** = {PC-INVERSION, PC-BUILD-STATE-MAP, PC-PRIOR-RECONCILE} — the status substrate.
2. **M1 ACTIVATE+PROVE** = {R1, R2, R3, R4, R5, R6} — turn the built loop on and prove it live, zero money.
3. **THE GATE** = {R7} — the one founder decision bridging M1→M2.
4. **M2 FLOOR+LAUNCH** = {R8, R9, R10, R11, R12, R13} — the real-money delta + the capped launch.

## Step 3 — Validate boundaries (bottom-up)

Atoms + cluster: a flag-flip (R1/R3 → M1-activate) · a gateway boot (R2 → M1-infra) · a UI-wiring check (R4 → M1-verify) · a live run (R5 → M1-prove) · a code fix (R6 → M1-prove) · a founder decision (R7 → THE GATE) · a model field + capture flow (R8 → M2) · a custodial wallet + runbook (R9 → M2) · terms + controls (R10 → M2) · a hold + reversal (R11 → M2) · a checklist (R12 → M2) · a capped launch event (R13 → M2). Atoms group cleanly into the four clusters; no atom is split across a boundary; R7 is correctly its own node (a decision, not a build). **Confidence: HIGH** (top-down + bottom-up agree).

---

## Step 4 — Question Tree (each piece as a question + verification criteria)

### I1 — THE COMPILE

**Q-INVERSION.** "What single headline corrects the stale priors?"
- [ ] states the money loop moved from gap → built+wired+tested-but-off
- [ ] cites the evidence (settlement.py/verdict.py/the wired endpoint/343 tests/commit 8f3dfc1)
- [ ] flags the 2026-06-19 + 2026-06-20 findings as stale on this point

**Q-BUILD-STATE-MAP.** "What is each subsystem's build-state?"
- [ ] every subsystem tagged {BUILT / BUILT-OFF / WIRED-NOT-RUN / STUBBED / ABSENT}
- [ ] money loop = WIRED-NOT-RUN; verification/dashboard/backbone = BUILT(-OFF); rail/floor = ABSENT
- [ ] the four off-flags listed (`SETTLEMENT_BACKEND`, `PROOF_UPLOAD_ENABLED`, `CLARIFIER_BACKEND`, `COMMISSION_RATE`) + the un-booted gateway

**Q-PRIOR-RECONCILE.** "Which prior-roadmap steps are now done?"
- [ ] the 2026-06-19 steps 1-6 (the points loop) mapped to built code
- [ ] steps 7-11 (launch-stance / wallet / TON / legal / gate) marked remaining = the roadmap's actual content

### I2 — THE ROADMAP — M1 (activate + prove)

**Q-R1 — Turn on the points money backend.** "Is the loop switched on for points?"
- [ ] `SETTLEMENT_BACKEND` set `off`→`points`; the loop writes through the points backend
- [ ] (optional/OPEN) `COMMISSION_RATE` set if the pilot should take commission (0% is a valid pilot)
- [ ] verification: a funded task can hold + settle points end-to-end in a dev run

**Q-R2 — Boot the self-hosted Telegram gateway.** "Do real recordings reach the backend?"
- [ ] `TELEGRAM_API_BASE` wired; the gateway booted (`--local`); the 20MB file cap lifted
- [ ] verification: a real screen-recording uploads through the bot and lands as bytes the backend can read

**Q-R3 — Enable proof + recording upload.** "Is upload live (not stubbed)?"
- [ ] `PROOF_UPLOAD_ENABLED=True`; jump recordings + KYC proofs flow
- [ ] *gated by R2* (the gateway must be up first)
- [ ] verification: a Jumper's submitted recording appears in the operator's verdict queue

**Q-R4 — Verify the verdict console end-to-end.** "Can an operator watch a real recording and rule it?"
- [ ] the fe-admin verdict console plays a real recording from `/worklist/verdicts/{jump_id}/recording` and posts a verdict to the wired endpoint
- [ ] *gated by R3* — this is VERIFY (the backend queue/endpoints exist), not build
- [ ] verification: an operator approve/reject moves the jump SUBMITTED→VERIFIED/REJECTED and triggers settlement

**Q-R5 — Run the end-to-end POINTS PILOT.** "Does the whole loop run live, at zero money?"
- [ ] a few invited users: operator grants points → Launcher funds a task → Jumper claims+records+submits → operator rules verdict → points settle exactly-once → notifications fire
- [ ] *gated by R1 + R3 + R4* — the PROVING step (turns WIRED-NOT-RUN → proven)
- [ ] verification: ≥1 full task completes paid AND ≥1 completes refunded (reject path), with correct ledger balances

**Q-R6 — Harden from the pilot.** "Are the live seams the pilot surfaced fixed?"
- [ ] the integration-seam bugs the live run exposed (gateway flow, bot, console wiring, notifications) are fixed
- [ ] a live can't-double-pay / can't-double-submit check added (the exactly-once guarantee exercised under real concurrency)
- [ ] *gated by R5*

### I2 — THE ROADMAP — THE GATE

**Q-R7 — Decide the launch-stance.** "Which launch posture: controlled / public / points-only?"
- [ ] one of: controlled-capped-invite-only (recommended) / fully-public / points-only-for-now
- [ ] *decide DURING M1* (no code dependency); it gates all of M2 and sizes R10's legal weight
- [ ] verification: the stance is recorded and the M2 scope (esp. the floor weight) is set from it
- [ ] *OPEN: the CHOICE is the founder's, not this roadmap's; "points-only" branch ends the roadmap at R6*

### I2 — THE ROADMAP — M2 (real-money floor + launch; gated on R7)

**Q-R8 — Wallet-linkage.** "Where does a Jumper receive TON?"
- [ ] capture a TON receive-address per user (a pasted address is the lean form)
- [ ] *PARALLELIZABLE — prep during M1 (no code dep)*; feeds R9 a send-destination
- [ ] verification: a user can save a TON address; it's readable at payout time

**Q-R9 — Stand up the TON rail.** "Can real crypto pay out?"
- [ ] a custodial hot-wallet + an operator send-runbook; flip `SETTLEMENT_BACKEND=real_crypto`
- [ ] the send is operator-by-hand, recorded as `tx_ref` (zero on-chain platform code at launch — the engine is backend-agnostic)
- [ ] *gated by R7 + R8*; verification: a payout sends real TON to the linked address and records `tx_ref`

**Q-R10 — The legal / ToS floor.** "Is the irreversible-money legal floor in place?"
- [ ] platform terms + a crypto-risk disclosure accepted at funding time
- [ ] payout-approval for amounts over a threshold (operator approves)
- [ ] *gated by R7* (its weight is set by the stance — lighter for capped/invite-only)
- [ ] verification: funding is blocked until terms accepted; over-threshold payouts require approval

**Q-R11 — The claw-back hold + the minimal dispute form.** "Is there a reversal window for the absent dispute path?"
- [ ] an N-day claw-back window before a withdrawal finalizes
- [ ] an operator-mediated reversal within that window (the minimal form of the absent dispute system)
- [ ] *gated by R7*; verification: a withdrawal holds N days; an operator can reverse a flagged payout in-window
- [ ] *OPEN: the exact dispute form is a design choice; the FULL dispute system is a named post-MVP monitored gap, not a step*

**Q-R12 — The before-real-money SAFETY GATE.** "Is every irreversibility safeguard present before the flag flips?"
- [ ] one checklist consolidating: a spending hot-cap + the claw-back (R11) + payout-approval (R10) + the exactly-once guarantee (already built — settlement)
- [ ] *CONSOLIDATION node — gated by R9 + R10 + R11*; it is a checklist, not a new build
- [ ] verification: real money cannot turn on with any checklist item missing

**Q-R13 — The capped controlled real-money LAUNCH.** "Is the first real money live, bounded?"
- [ ] first real funds, a low cap, invite-only (per the stance)
- [ ] *gated by R12*; verification: a real task completes paid in real TON within the cap, with the safety gate satisfied

---

## Step 5 — Interface Map (what flows; + assumptions-not-data check)

| Source | Target | What flows | Type |
|---|---|---|---|
| I1 build-state map | the whole roadmap | the activate-vs-build tagging (what's built → what's left) | substrate (one-way) |
| R2 gateway | R3 proof-upload | file flow (the lifted cap) | prerequisite |
| R3 proof-upload | R4 console | real proof to rule on | data |
| R1 + R4 | R5 pilot | money-on + a rulable console → the loop is runnable | prerequisite |
| R5 pilot | R6 harden | the surfaced integration-seam bugs | data (findings) |
| R7 launch-stance | R8–R13 (all M2) | the gate (fire/hold) + the floor-weight sizing | decision/gate |
| R8 wallet | R9 TON rail | the send-destination address | data |
| R9 + R10 + R11 | R12 safety gate | the safeguards to checklist | prerequisite (converging) |
| R12 safety gate | R13 launch | the crossed checklist (go/no-go) | gate |

**Assumptions-not-data check (hidden coupling):**
- **H-1 (gateway risk):** R3/R4/R5 assume R2 (the gateway) actually boots and stays up — it never has. The flaky external dependency is the pilot's biggest unknown; captured as the R2→R3 prerequisite, flagged real risk.
- **H-2 (WIRED-NOT-RUN seams):** R4/R5 assume the console + loop are correct because they're built+wired — but the live seams (gateway file flow, bot, notifications) are exactly what unit tests don't cover. The pilot's purpose IS this assumption-test; R6 is the fix-pass.
- **H-3 (backend-agnostic):** R9 assumes settlement is backend-agnostic (so the rail is a runbook). The code confirms it (the points/crypto delta is the final send) — but if a later change couples them, R9 balloons. Flagged.
- **H-4 (stance sizes the floor):** R10/R11's weight assumes R7's stance is decided first — a capped/invite-only launch needs a lighter floor than public. Captured as R7→R10.

---

## Step 6 — Dependency Order (the roadmap sequence)

```
I1 COMPILE (the substrate — publish first; it makes the rest activation-heavy)
   │
   ▼
M1 ACTIVATE + PROVE ───────────────────────────────────────────────────
   R1 points-backend ───────────────┐
   R2 gateway → R3 proof-upload → R4 console-verify ──┤
                                                      ├─▶ R5 PILOT → R6 harden
   ( R7 launch-stance: DECIDE here, during M1 — no code dep )
   │
   ▼  (loop proven; stance decided)
M2 REAL-MONEY FLOOR + LAUNCH (gated on R7) ─────────────────────────────
   R8 wallet-linkage ── PARALLEL (prep during M1) ──▶ feeds R9
   R9 TON-rail ─┐
   R10 legal-floor ─┼─▶ R12 SAFETY GATE ─▶ R13 capped real-money LAUNCH
   R11 clawback+dispute ─┘
```

- **Critical path:** I1 → R1 → R2 → R3 → R4 → R5 → R6 → [R7 decided] → R9/R10/R11 → R12 → R13.
- **Parallel:** R1 ∥ the gateway chain (R2-R4) within M1; R8 (wallet) ∥ all of M1; R7 decided during M1.
- **No circular dependencies.** The launch-stance (R7) is a decision-node resolved before M2 begins.
- **Step count:** 3 compile pieces + 13 roadmap steps = the roadmap lands at **13 steps** (within the 10-15 band). Packaging is OPEN: R1+R3 (two flag activations) could merge to compress toward ~11; the floor (R10/R11) could split to expand toward ~15.

---

## Step 7 — Self-Evaluation (full, 7 dimensions)

| Dimension | Check | Verdict |
|---|---|---|
| **Independence** | Each piece answerable via interfaces? | **PASS** — each R-step has its own done-criteria; the only tight pairs (R5→R6, R9/R10/R11→R12) are deliberately sequenced, not split. |
| **Completeness** | Cover the whole (compile + path to launch)? | **PASS** — the compile (3 pieces) covers the build-state; the roadmap (13 steps) covers activate→prove→floor→launch. Deferred clusters correctly NOT stepped (named post-MVP per SV6). |
| **Reassembly** | Pieces + interfaces = the whole? | **PASS** — running the dependency order produces a launchable controlled-real-money MVP. The compile-feeds-roadmap interface reconstructs the activation-heavy shape. |
| **Tractability** | Each piece a single focused pass? | **PASS** — each step is one focused move (a flag flip, a boot, a run, a decision, a bounded build). R9 (TON rail) is the heaviest but bounded by the runbook form. |
| **Interface clarity** | All cross-piece flows explicit? | **PASS** — the gateway chain, the stance fan-out, the safety-gate convergence, and the 4 hidden assumptions (H-1…H-4) are surfaced. |
| **Balance** | Complexity roughly proportional? | **HONEST IMBALANCE (flagged)** — M1 is light (activations + a run); M2's floor (R9/R10/R11) carries most genuine build. This mirrors the inversion (the loop is built; the remaining work is the real-money delta). Not a defect — it's the finding. |
| **Confidence** | Top-down + bottom-up agree? | **HIGH** for the activation half (M1) and the structure; **MED** for M2 effort estimates (the legal floor R10 needs external legal input; R9 needs TON credentials — both outside the code). |

**SETTLED (decomposition-confirmed):** the inversion; the I1→I2 substrate coupling; the activate-vs-build split; the two milestones + the launch-stance gate; the gateway dependency chain; WIRED-NOT-RUN = prove-not-build (R4-R6); the safety-gate consolidation.

**OPEN (preserved):** the granularity packaging (13 steps; mergeable to ~11 or splittable to ~15); the exact dispute form (R11); the launch-stance CHOICE (R7 — the founder's); whether to set `COMMISSION_RATE` for the pilot (R1).

**Verdict:** decomposition coherent — PASS on the minimum 3 + full 7. The dependency order is the roadmap; proceed to Innovation.
