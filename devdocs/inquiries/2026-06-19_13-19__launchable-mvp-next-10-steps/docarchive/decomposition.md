# Decomposition — Launchable MVP: Next 10 Steps

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_13-19__launchable-mvp-next-10-steps/_branch.md` (+ prior `surfacing.md`, `sensemaking.md`)

**The whole (from SV6):** the 10-step roadmap to a controlled real-money MVP — **M1 (the points loop, steps 1–6)** + **M2 (real money, steps 7–10)**, boundary = the launch-stance decision + the `SETTLEMENT_BACKEND` flag-flip.

---

## 1. Coupling Map

**Two clusters** (tight coupling within, low coupling across):
- **M1 — the points loop (1–6):** the `SETTLEMENT_BACKEND` flag (1) is the **spine** every money piece writes to; funding (2) + verdict/console (3) + settlement (4) are the loop; the money state machine (5) is the **connective tissue** threading 2–4; the pilot (6) validates the whole.
- **M2 — the real-money delta (7–10):** the stance (7) **gates**; wallet (8) + the rail (9) move real value; the floor (10) protects it.

**Boundary (B1):** the **launch-stance decision (7) + the points→ton flag-flip** — the only thing crossing M1→M2.

**The load-bearing coupling to make explicit:** settlement (4) is built **ONCE** against the flag (1), backend-agnostic — per the settlement finding, "points ships almost everything; only the refund-send differs." So the rail (9) **reuses settlement (4) by flipping the flag**, it does NOT rebuild it. This is the "build the loop once" insight — the hidden coupling that makes M2 cheap.

---

## 2. Question Tree (the 10 steps)

### M1 — the points loop (buildable NOW, no external deps)

**S1 — the `SETTLEMENT_BACKEND` flag + points backend.** *Q:* what is the backend-selector the whole money loop hangs off? *Verify:* `SETTLEMENT_BACKEND = off|points|ton` in config (mirrors `CLARIFIER_BACKEND`); a points ledger op (credit/debit a points balance) behind it; the loop writes via the selector, not a hardcoded backend.

**S2 — task funding + escrow-hold.** *Q:* how does a Launcher's budget get held against a task? *Verify:* a funding service writes an `ESCROW_HOLD` (points) tied to the task; the held amount is derivable; "err toward not-funded" (the funding finding).

**S3 — the verification verdict + operator review console.** *Q:* how does a human render the verdict that triggers settlement? *Verify:* flip `PROOF_UPLOAD_ENABLED` on (proof flows — the gateway first-boot is the small prereq); an operator screen shows the recording vs the expected outcome; approve/reject → Jump SUBMITTED→VERIFIED/REJECTED; **the verdict logic kept separable from the UI** (so AI can later replace the human at that seam).

**S4 — settlement (payout/refund).** *Q:* how does a verdict release the hold? *Verify:* verified → `PAYOUT` (− `COMMISSION`) to the Jumper's points balance; rejected/expiry → refund the Launcher; **exactly-once** (a unique constraint on the release key + a row-lock); built backend-agnostic against S1.

**S5 — the money state machine + notifications.** *Q:* what threads the states + tells the right person? *Verify:* `funded → submitted → under_review → verified|rejected → paid|refunded`; each transition notifies via the existing notifier.

**S6 — the end-to-end points pilot.** *Q:* does the loop actually work? *Verify:* a real run — post a task (funded with points) → jump → record + submit proof → operator reviews → points settle → notifications fire. Proves the product hypothesis.

### M2 — flip to real money (gated on the stance + TON creds + legal)

**S7 — decide the launch stance.** *Q:* real-money-public vs controlled (capped/invite) vs points-only? *Verify:* a recorded decision (controlled recommended); it sets the weight of S10. **USER decision** — the M1/M2 gate.

**S8 — wallet linkage.** *Q:* where does a Jumper/Launcher receive TON? *Verify:* capture a TON address / @username; paste-an-address is the lean form (nothing stored).

**S9 — the TON rail.** *Q:* how does real value move? *Verify:* the custodial hot-wallet + an operator runbook (zero platform TON code at launch — the rail finding); flip `SETTLEMENT_BACKEND=ton`; **the refund-send is the only on-chain delta** (settlement S4 is reused, not rebuilt); a hot-cap + sweep.

**S10 — the trust/legal floor + launch.** *Q:* what makes real money safe enough to launch? *Verify:* identity floor + payout-approval (operator approves above a threshold); platform ToS + crypto-risk disclosure (accepted at funding); the two-phase claw-back hold (N-day before withdrawal); the operator runbook; first **capped** real funds.

---

## 3. Interface Map

| Source → Target | What flows | Direction | Assumptions-not-data check |
|---|---|---|---|
| **S1 → S2/S3/S4/S5** | the `SETTLEMENT_BACKEND` selector + the ledger | one-way (spine) | every money piece writes via the selector — NOT a hardcoded backend (else the flag-flip to ton doesn't work). |
| **S2 → S4** | the escrow-hold (to release) | one-way | S4 assumes held = budget (commission-at-payout). |
| **S3 → S4** | the verdict (to act on) | one-way | the verdict triggers settlement; **the verdict logic must be separable** so AI can replace it later. |
| **S5 ↔ S2/S3/S4** | the task/jump status | bidirectional | the state machine threads the loop; co-evolves with S2–S4. |
| **S1–S5 → S6** | the working loop | one-way | the pilot needs the loop complete. |
| **S7 → S9/S10** | the stance (gate) | one-way | S9/S10's weight + timing depend on S7. |
| **S8 → S9** | the payout destination | one-way | the rail sends to the linked wallet. |
| **S4 → S9** | **settlement reused (flag-flip), NOT rebuilt** | one-way (the load-bearing coupling) | S9 is `SETTLEMENT_BACKEND=ton` over the SAME S4 engine; only the refund-send is new. If S4 isn't backend-agnostic, S9 balloons — make S4 backend-agnostic at S1/S4. |

---

## 4. Dependency Order

- **S1 first** (the spine).
- **S2 ∥ S3** after S1 (independent — funding writes a hold; the verdict/console reads proof + writes the verdict); **S5 alongside** S2–S4 (the connective status field).
- **S4** after S2 + S3 (it releases the hold on the verdict).
- **S6** after S1–S5 — **M1 done** (a working points loop).
- **S7 anytime** (a USER decision) — but it **gates M2**; surface it DURING M1 so it's decided by the time M1 finishes.
- **S8** can be prepped during M1 (no code dep); needed by S9.
- **S9** after S7 + S8 + the loop (S1–S5) — the flag-flip to ton.
- **S10** after S7 — alongside S9 for the real-money launch.

**Critical path:** **S1 → S3 → S4 → S6 → S7 → S9 → S10** (flag → verdict → settlement → pilot → stance → rail → floor). No circular dependencies. The parallelizable slack: S2∥S3, S5 alongside, S8 prepped early.

---

## 5. Self-Evaluation

**Minimum (3):**
- **Independence — PASS.** Each step is a distinct piece via its interface (S2/S3 parallel via S1; S9 via the flag-flip over S4).
- **Completeness — PASS.** Covers the loop (fund→prove→verify→settle), the connective spine (S5), the product proof (S6), the real-money flip (S8/S9), and the trust/legal floor (S10). The clarifier (correctly) gets no step — it's substrate.
- **Reassembly — PASS.** S1–S6 = a working points loop; S7–S10 = real money + launch → the launchable MVP. Determination-mechanism check: the runtime determination "points vs ton" has its mechanism in S1 (the flag) — addressed, not presupposed.

**Full (4 more):**
- **Tractability — PASS** (mostly): each step is a focused milestone; the heaviest individual steps are **S3 (verdict+console — a new component), S9 (the rail), S10 (the floor cluster)** — each may warrant its own sub-decomposition at build time.
- **Interface clarity — PASS** (the one load-bearing coupling named): settlement (S4) is built once + reused by the flag-flip (S9), not rebuilt.
- **Balance — PASS** (roughly): M1 has more steps (6) but M2's steps (S9, S10) are heavier individually; the complexity is reasonably spread, with S3/S9/S10 as the heavy three.
- **Confidence — HIGH.** Top-down clusters (M1/M2) and bottom-up atoms agree; the boundary (the stance + the flag-flip) is clean.

**Heaviest pieces / Innovation focus:** the **M1/M2 boundary** (the "build the loop once, flip to ton" mechanism — the coupling that makes S9 cheap) and **S3 (the verdict/operator console — the load-bearing new component)**. Emergent note: the 10 steps are NOT 10 independent builds — they're a loop (S1–S5) proven once (S6) then flipped to real money (S9) behind a floor (S10); the structure is "one loop, two backends." Failure modes checked: premature-decomposition (no — sensemaking sequenced first), wrong-boundaries (no — cut at the milestone/stance boundary), hidden-coupling (caught — settlement-built-once-reused-by-flag-flip), missing-pieces (no — reassembly holds; the clarifier correctly excluded), over-decomposition (no — 10 for a 10-ask), ignoring-dependencies (no — the critical path + the parallel slack are explicit), imbalanced (mild — S3/S9/S10 are heavier, flagged for build-time sub-decomposition). **Verdict: PASS (7/7).**
