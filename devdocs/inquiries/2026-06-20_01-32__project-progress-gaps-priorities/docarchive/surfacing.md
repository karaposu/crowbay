# Surfacing — Crowdjump Project State

## User Input

```
/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-20_01-32__project-progress-gaps-priorities/_branch.md
TERRITORY NOTE: the territory to surface is the Crowdjump PROJECT STATE itself — committed code (src/), prior inquiries + findings, memory, tests, git log, concept/roadmap. Surface items relevant to "progress + meaningful gaps + priorities," spanning the three lenses (launch-readiness / vision-completeness / correctness).
```

**Mode:** artifact · **Entry point:** signal-first · **Territory:** explicit-bounded (the Crowdjump repo + its inquiries + memory).

---

## Traversal Trace

| # | Region | Item(s) | Relevance | Conf | Note |
|---|---|---|---|---|---|
| 1 | Roadmap baseline | `launchable-mvp-next-10-steps/finding.md` + `_route.md` (R1–R15) | **core** | HIGH | THE progress baseline: M1 points loop (S1–S6) + M2 crypto (S7–S10) + safety gate (S11). Critical path S1→S3→S4→S6→S7→S9→S10 |
| 2 | Money loop — spine | `services/ledger.py` (record_payment/credit/balance), `services/settlement_backend.py` (PointsBackend/RealCryptoBackend/get_backend) | **core** | HIGH | Step 1 BUILT (542affe). But `SETTLEMENT_BACKEND="off"` (config.py:110) — the spine exists, is turned OFF |
| 3 | Money loop — S2 funding/escrow-hold | *(absent — no funding/escrow service)* | **core** | HIGH | Confirmed-absent. ESCROW_HOLD payment type exists but nothing writes a hold |
| 4 | Money loop — S3 proof verdict console | *(absent — no operator proof-review verdict)* | **core** | HIGH | `approve_jump`/`reject_jump` (tasks.py:159,174) = Launcher SELECTS a Jumper (claim stage), NOT the screen-recording pass/fail verdict that triggers money |
| 5 | Money loop — S4 settlement (exactly-once) | *(absent)* | **core** | HIGH | The single highest-correctness build per the roadmap; nothing writes PAYOUT/refund rows |
| 6 | Money loop — S5 state machine + S6 pilot | *(absent)* | **core** | HIGH | No funded→submitted→verified→paid thread; no end-to-end points pilot |
| 7 | Proof-capture (task recording) | `services/proofs.py`, `services/blobstore.py`, `bot/flows/submit.py`, `db/models/proof.py` | **core** | HIGH | Jumper CAN submit a recording — but `PROOF_UPLOAD_ENABLED=False` (config.py:42); gated off, no verdict downstream |
| 8 | Attribute verification (Proof Uploading R1/R2/R3) | `services/crypto.py`, `services/verification.py`, `routers/verification.py`, `bot/flows/verify.py`, `services/attributes.py`, migrations | **core** | HIGH | RECENT BURST (7bb8987, 4a82c5f): R1 encrypted blob + R2 consent/upload + R3 operator extract→VerificationData. **NOT on the roadmap's money-loop critical path** |
| 9 | Matching engine | `services/matching.py`, `services/regions.py`, `test_matching*.py` | **sub** | HIGH | Built; R3 "closes the loop" so matching reads real verified attrs. But matching is an audience-FILTER, not required for the minimal money loop |
| 10 | Infra — gateway | `TELEGRAM_API_BASE=None`, R13 (gateway-first-boot-harden), `gateway-healthcheck` inquiries | **core** | HIGH | Gateway never first-booted; needed for the live selfie/recording byte path. Prereq for S3 + the live proof flows |
| 11 | Clarifier (task-consumer LLM) | `services/clarifier*.py` (≈1300 lines), `bot/flows/card.py`, 8 clarifier test files | **side** | HIGH | Substantial + tested, but `CLARIFIER_BACKEND="off"`; roadmap EXCLUDED it from the money-loop critical path (substrate/polish) |
| 12 | Backbone substrate | `auth.py`, `phone.py`, `tasks.py`, `notifications.py`, `users.py`, bot flows (browse/launch/my_jumps/my_tasks/start) | **sub** | HIGH | Accounts, auth, task-post, jump, notifications, bot UX — the working backbone the loop rides on |
| 13 | Settlement decisions (committed) | `settlement-payout-refund`, `ton-rail-custodial-wallet`, `task-funding-escrow-hold`, `wallet-linkage` findings | **sub** | MED | Design decided in prior inquiries; the BUILDS (S2/S4/S9) are what's pending |
| 14 | Trust / legal opens | S7 launch-stance (USER decision), S10 legal floor, ToS (`tos-posture-decision`), KYC retention (GDPR-vs-AML), biometric (face-embedding) | **core** | HIGH | Multiple unresolved USER/legal decisions gating real-money + real-ID launch |
| 15 | Quality / tests | 28 test files, 223 passing, ruff clean, no migrations pending | **sub** | HIGH | Strong test discipline; near-zero TODO/FIXME debt surfaced |
| 16 | Memory / decisions ledger | `MEMORY.md`, `settlement-backend-step1-design.md`, `proof-uploading-design.md` | **sub** | HIGH | Records the why behind the two built spines + the deferred items |

---

## State Summary

**Territory:** Crowdjump repo (`src/` ≈ services/routers/models/bot + 28 test files) + 18 inquiries + 3 memory files + git log (13 commits).
**Purpose echo:** surface items bearing on progress + meaningful gaps + priorities, across launch-readiness / vision-completeness / correctness.

**Coverage map:**
- Money loop (the launchable-MVP critical path) — **confirmed**: S1 built-but-off; S2–S6 confirmed-absent; M2 (S7–S10) gated/unbuilt.
- Attribute-verification pipeline (Proof Uploading) — **confirmed**: R1/R2/R3 built + tested + committed.
- Proof-capture (task recording) — **confirmed**: built, gated off (`PROOF_UPLOAD_ENABLED=False`).
- Infra/gateway — **confirmed**: not first-booted (`TELEGRAM_API_BASE=None`).
- Clarifier — **confirmed**: built, off (`CLARIFIER_BACKEND="off"`).
- Backbone (auth/tasks/jump/matching/notifications/bot) — **confirmed**: built + tested.
- Trust/legal opens — **scanned**: multiple unresolved decisions enumerated.

**Confirmed-absent regions:** funding/escrow-hold service · proof-verdict (settlement-triggering) console · settlement-release engine · money state machine · end-to-end points pilot · any code writing PAYOUT/ESCROW_HOLD ledger rows.

**Concept-names list (provenance → gloss):**
- `SETTLEMENT_BACKEND=off` (#2) — the money spine exists but is not switched on.
- `PROOF_UPLOAD_ENABLED=False` (#7) — task-completion proof is built but gated off.
- `TELEGRAM_API_BASE=None` (#10) — gateway never first-booted; blocks live byte paths.
- `CLARIFIER_BACKEND=off` (#11) — task-consumer LLM built, dormant.
- `verdict≠selection` (#4) — approve_jump = picking a Jumper; the *proof* verdict that moves money is unbuilt.
- `money-loop critical path` (#1) — S1→S3→S4→S6→S7→S9→S10.
- `attribute-verification ≠ money-loop` (#8,#9) — the recent burst advanced a non-critical-path pipeline.
- `points-first` (#1) — validate the loop on zero-risk points, then flip to TON.

**Recency distribution (descriptive):** most-recently-touched code = the attribute-verification pipeline (#8, commits within this session window) and the money spine (#2). The money-loop steps S2–S6 (#3–#6) have *never* been written. (Signal only — not a relevance verdict.)

**Frontier flags (for downstream — surfaced, not interpreted):**
- F1 — The two built "verification" systems are DIFFERENT operations: the **proof verdict** (money-loop S3, unbuilt) vs the **attribute extraction** (Proof Uploading R3, built). Sensemaking should disambiguate; they share the word "verify" but sit on different paths.
- F2 — Recent build effort (Proof Uploading R1/R2/R3) concentrated on a pipeline the roadmap's own `_route.md` placed OFF the money-loop critical path. Whether that is a priority divergence or a deliberate foundation-first choice is an interpretive call for sensemaking/critique — not adjudicated here.
- F3 — Multiple subsystems are built-but-OFF (settlement spine, proof-capture, clarifier, gateway). "Built" ≠ "live"; the gap between them is a coverage theme.
- F4 — Several gating USER/legal decisions (launch-stance S7, legal floor S10, KYC retention, biometric) are unresolved and block the real-money + real-ID endgame.

**Workspace-populated:** `{populated: true, populated-at: 2026-06-20_01-35, extent: money-loop + attribute-verification + infra + clarifier + backbone + trust-opens + quality all read at file/flag granularity}`

---

## Telemetry

- Mode: artifact · entry: signal-first
- Cycles: 7 regions · items surfaced: ~40 (16 trace lines, several aggregating) · core: 8 · sub: 6 · side: 2
- Boundary-discovery sub-phase: not fired (explicit-bounded)
- Convergence: reached (territory traversed at file/flag resolution; uncertain items included)
- Workspace-overload trigger: not fired
- Failure modes checked: Missed-relevance, Surfaced-irrelevance, Over-coverage, Territory-mis-binding, Recency-Equates-Idleness (avoided — recency captured as signal, not verdict)
- items_with_mtime: ~all code items · items_without_mtime: the confirmed-absent regions (no file)
- **Self-assessment: PROCEED** — territory covered at file/flag granularity; the money-loop-vs-attribute-verification distinction (F1/F2) is surfaced for sensemaking; no relational interpretation made here.
