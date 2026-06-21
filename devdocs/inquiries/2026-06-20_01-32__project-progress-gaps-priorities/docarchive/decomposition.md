# Decomposition — Closing the Gaps to a Launchable MVP

## User Input

```
_branch.md + sensemaking.md + surfacing.md. Decompose the GAPS + PRIORITIES into a coupling map + question tree + dependency order so the priority sequence falls out of the structure; surface where pieces couple (S3 needs the gateway boot; S4 backend-agnostic for S9; launch-stance gates M2).
```

**Whole being decomposed:** *the work that turns the current state into a launchable money loop* (and the surrounding built-but-off / off-path state). Sensemaking clarified it (SV6) — so coupling perception operates on an understood whole.

---

## 1. Coupling Map

Five clusters, by "if I change A, must B change?":

- **Cluster A — THE VERDICT PATH (the loop's input edge).** `gateway-boot → proof-capture-on → proof-verdict-console`. Strongly coupled: the verdict needs a real recording in front of the operator; the recording needs proof-capture live; that needs the gateway booted. *This is roadmap S3 + its infra prereqs.*
- **Cluster B — THE SETTLEMENT ENGINE (the money core).** `funding/escrow-hold + exactly-once-settlement + money-state-machine`. Strongly coupled: they share the Payment ledger and the task money-state. `settlement` is the high-correctness heart. *This is S2 + S4 + S5.*
- **Cluster C — THE PILOT (proof-of-life).** `end-to-end points pilot`. Couples to A+B (it exercises the whole loop). *This is S6 — the capstone of M1.*
- **Cluster D — THE REAL-MONEY DELTA (M2).** `launch-stance[USER] → {wallet-linkage, TON-rail, legal-floor, safety-gate}`. Gated on the stance. *This is S7–S11.*
- **Cluster E — OFF-CRITICAL-PATH.** `clarifier-on (dormant value)` + `trust-depth (face-embedding, R4 cockpit — ahead-of-sequence)`. Weakly coupled — does not block the loop. *This is where the recent attribute-verification burst lives.*

**Boundaries (low-coupling cut points):**
- A│B — the **verdict event** (approve/reject). A produces it; B consumes it. Clean *iff* the verdict logic is kept separable from the UI (the roadmap's explicit design rule).
- B│C — "the loop is built." C just runs it.
- M1(A+B+C)│M2(D) — the **launch-stance decision + the points→TON flag**. A clean gate.
- loop│E — near-zero coupling. E can be done anytime or deferred.

---

## 2. Question Tree (pieces + verification criteria)

**P1 — The Verdict Path: "How does a gradeable task-proof reach an operator who rules pass/fail?"** *(roadmap S3 + prereqs)*
- P1a — Gateway first-boot. ✔ a real file uploaded via the bot lands on the shared volume + the backend reads it (the live byte path runs, not stubbed).
- P1b — Turn on proof-capture (`PROOF_UPLOAD_ENABLED=True`). ✔ a Jumper's recording becomes a stored `UserProof` + blob.
- P1c — The proof-verdict console. ✔ an operator views the recording vs the task's expected outcome → approve/reject moves the Jump `submitted→verified|rejected` and **emits a verdict event**; verdict logic separable from UI. *(NOT `approve_jump` = Jumper selection.)*

**P2 — The Settlement Engine: "How does a verdict move money exactly once?"** *(S2 + S4 + S5)*
- P2a — Funding / escrow-hold. ✔ a funded task has a reversible `ESCROW_HOLD` row written through the settlement spine.
- P2b — Settlement-release (exactly-once, backend-agnostic). ✔ on verified → pay Jumper − commission; on rejected/expiry → refund Launcher; **unique release key + row-lock** so concurrent clicks/retries can't double-pay or both-pay-and-refund; points-vs-crypto difference confined to the final send.
- P2c — Money state machine + notifications. ✔ `funded→submitted→under-review→verified|rejected→paid|refunded` threaded; each transition notifies the right party; `submitted→verified` ownership settled with P1c.

**P3 — The Points Pilot: "Does the whole loop run end-to-end on points at zero risk?"** *(S6)*
- ✔ `SETTLEMENT_BACKEND=points`; one real run post→fund→jump→record→verdict→settle→notify completes; the minimal can't-double-pay / can't-double-submit check passes. **M1 done.**

**P4 — The Launch-Stance Decision: "On what terms does real money turn on?"** *(S7 — USER)*
- ✔ a decision exists: controlled/capped vs public vs points-only; it sets the weight of P6.

**P5 — The Real-Money Rail: "How does the same loop run on TON?"** *(S8 + S9 — gated on P4)*
- P5a — Wallet linkage (paste a TON address). ✔ a destination is captured.
- P5b — TON rail (custodial hot-wallet + operator runbook; flip to `ton`; send is operator-manual + `tx_ref`). ✔ a real send is recorded — **depends on P2b being backend-agnostic.**

**P6 — The Trust/Legal Floor + Safety Gate: "What protects irreversible money + real identity?"** *(S10 + S11 — gated on P4)*
- ✔ ToS + crypto-risk disclosure; identity floor (**partially pre-built by Proof Uploading**); payout-approval; two-phase claw-back; KYC retention determination (GDPR-vs-AML); biometric consent (if face-embedding); all consolidated into **one before-real-money safety-gate checklist** crossed before the flag flips to `ton`.

**P7 — Off-Critical-Path: "What dormant / ahead-of-sequence value waits?"** *(no loop dependency)*
- P7a — Turn on the clarifier (task-consumer LLM quality) — dormant value.
- P7b — Extend the trust layer (face-embedding fraud, R4 cockpit) — **ahead-of-sequence; defer until the loop runs.**

---

## 3. Interface Map

| Source → Target | What flows | Direction | Note |
|---|---|---|---|
| P1c → P2 | the **verdict event** (approve/reject) | one-way | the clean A│B interface; "keep verdict separable" protects it |
| P2a → P2b | the **escrow-hold** | one-way | settlement releases/refunds what funding held |
| P1 + P2 → P3 | the **built loop** | prerequisite | P3 is the reassembly test |
| P3 → P4 | the **validated loop** | prerequisite/info | stance surfaced during M1, settled by M1's end |
| P4 → P5, P6 | the **stance** | one-way (gate) | gates M2; sets P6's weight |
| **P2b → P5b** | the **backend-agnostic property** (an *assumption*, not data) | one-way | **HIDDEN-COUPLING RISK:** if P2b violated it, P5b balloons from a runbook into a real on-chain build. Enforce when building P2b. |
| Proof Uploading (done) → P6 | the **identity floor** (partially pre-built) | one-way | the recent burst's real M2 credit |
| E (P7) → loop | — | none | independent; confirms off-critical-path |

---

## 4. Dependency Order (the priority sequence, falling out of the structure)

```
M1 (the launchable loop — buildable now):
  ① P1a gateway-boot ─→ P1b proof-capture-on ─→ P1c verdict-console        ┐
     (∥ in parallel)                                                        ├─→ ② P3 points pilot  →  M1 DONE
  ① P2a funding/hold ─→ P2b settlement(exactly-once) ─→ P2c state-machine  ┘
        (P2b needs P1c's verdict-event interface defined + P2a's hold)

       … surface P4 launch-stance DURING M1, settle by M1's end …

M2 (real money — gated on P4):
  ③ P4 stance[USER] ─→ ④ P5 rail (needs P2b backend-agnostic) + P6 legal-floor/safety-gate  →  M2 DONE

Off-path (anytime / deferred, NOT on the critical path):
  P7a clarifier-on   ·   P7b trust-depth (face-embedding, R4 cockpit)
```

- **First, in parallel:** P1 (verdict path — and P1a gateway-boot is the hard infra prereq) ∥ P2a (funding has no P1 dependency — just the done spine).
- **Then:** P2b settlement (consumes P1c's verdict event + P2a's hold) + P2c state machine.
- **Then:** P3 points pilot — the reassembly test; **M1 done**.
- **Decided during M1:** P4 launch-stance (USER) — gates everything after.
- **Then (M2):** P5 rail + P6 legal floor.
- **Never blocking:** P7 (off-path) — including the trust-depth extension the recent burst would continue.

**The priority answer falls straight out:** the single highest-priority cluster is **P1+P2 (the verdict-path → settlement-engine)** — it is the money loop's missing heart and everything downstream waits on it. P3 proves it. P4 is the one USER decision to settle in parallel. P7 (where further attribute-verification work lives) is explicitly last.

---

## 5. Self-Evaluation

| Dimension | Verdict | Evidence |
|---|---|---|
| **Independence** | PASS | Each piece is a standalone question (get a proof graded / move money on verdict / run it / decide stance / real-money / dormant). Cross-piece needs are captured as explicit interfaces (verdict-event, hold, stance, backend-agnostic). |
| **Completeness** | PASS | Covers every SV6 gap: (1) S3+S4 = P1c+P2b; (2) S2+S5 = P2a+P2c; (3) pilot = P3; (4) gating = P4+P6; (5) dormant = P7. Built-but-off (gateway/proof-capture/clarifier) mapped to P1a/P1b/P7a. |
| **Reassembly** | PASS | P1+P2+P3 = M1 (loop runs on points); +P4+P5+P6 = controlled M2 = "launchable MVP." **Determination-mechanism check:** the runtime determination is "does the proof pass?" — P1c addresses HOW (operator grades) — so no presupposed-determination gap. |
| **Tractability** | PASS | Each sub-piece is a single focused build; P2b (exactly-once) is the densest — correctly isolated as its own piece. |
| **Interface clarity** | PASS (with 1 flagged risk) | All flows explicit; the **P2b→P5b backend-agnostic assumption** is the one hidden-coupling risk, surfaced and assigned to P2b's build-time. |
| **Balance** | PASS | Complexity concentrates in P1+P2 (correctly — that's the heart); P4 is a decision not a build; P7 is deferrable. Not falsely flattened. |
| **Confidence** | HIGH | Top-down clusters (verdict-path / settlement / pilot / M2 / off-path) agree with bottom-up atoms (gateway, funding, settlement, stance) and with the roadmap's own critical path S1→S3→S4→S6→S7→S9→S10. |

**Failure modes checked:** Wrong-boundaries (cut at the verdict-event, a genuine low-coupling seam, not through the settlement engine); Hidden-coupling (the P2b→P5b backend-agnostic assumption surfaced, not buried); Missing-pieces (the gateway-boot prereq + the pilot-as-reassembly-test both included, not dropped); Ignoring-dependencies (the order is the deliverable).
