# Surfacing — Launchable MVP: Next 10 Steps

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_13-19__launchable-mvp-next-10-steps/_branch.md`

(Goal: a sequenced ~10-step roadmap to a launchable MVP — the smallest end-to-end money loop on the lean form — grounded in the actual built-vs-unbuilt state + the build order; graduations out.)

---

## Mode + Entry

- **Mode:** artifact (concrete territory: the `minimal-launch-concepts` MVP definition + the actual `src/` code state) + the 10-concept design space. **Entry:** signal-first.
- **Territory:** explicit-bounded — (A) what's BUILT, (B) the unbuilt money half, (C) the unbuilt verify half, (D) the spine + trust/legal floor, (E) the launch decisions + ops. No boundary-discovery.
- **Focus-deep fired** — read the `minimal-launch-concepts` finding (the MVP definition) + surveyed `src/services|routers|models` + grepped for the money-loop components + checked the config flags, to ground the built-vs-unbuilt map on the *real* state.

---

## Traversal Trace

### Region A — What's BUILT (the substrate; CLEARED — not roadmap steps)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| A1 | the backbone — auth, tasks, jumps, matching, notifications, phone/identity verification, the web client (`fe/`) | core | HIGH | the substrate; not "to implement" |
| A2 | **proof capture + storage (R4) — BUILT** (`proofs.py`, `blobstore.py`, the `Proof`/`ProofBlob` models, the submit-proof endpoint, bytea, the migration) | core | HIGH | but `PROOF_UPLOAD_ENABLED=False` — built + gated OFF |
| A3 | the gateway architecture (R1/R2/R5) + the staged healthchecks | sub | HIGH | infra; needs the first real boot (a prerequisite, not money-loop) |
| A4 | the clarifier (in-progress; `CLARIFIER_BACKEND=off`) | sub | MED | a quality enhancer; NOT on the money-loop critical path (tasks can be posted directly) — built-substrate |
| A5 | the **Payment ledger MODEL** (DEPOSIT/WITHDRAWAL/ESCROW_HOLD/PAYOUT/COMMISSION; derived balance) | core | HIGH | the schema is there; **NO money SERVICE writes to it** (the engine is the gap) |

### Region B — The UNBUILT money half (the roadmap's core)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| B1 | **the `SETTLEMENT_BACKEND = off\|points\|ton\|usdt` flag + the points backend** (the headline architecture) | core | HIGH | **NOT built** (no such flag in `config.py`) — the spine the whole loop hangs off; launch on points first |
| B2 | **task funding + escrow-hold** (concept 2) — the Launcher's budget → escrow | core | HIGH | no funding service; designed (`task-funding-escrow-hold` finding) |
| B3 | **settlement (payout+fee / refund)** (concept 3) — the release engine | core | HIGH | no settlement service; designed (`settlement` finding: a pure ledger state-machine; points ships almost everything) |
| B4 | **the TON rail** (concept 4) — custodial hot-wallet, send/confirm, deposit-comment, pay-to-@username | core | HIGH | greenfield; designed (`ton-rail` finding: launch = a ledger + an operator runbook, zero platform TON code) — the real-money backend |
| B5 | **wallet linkage** (concept 1) — where a Jumper/Launcher receives crypto | sub | HIGH | not built; designed (`wallet-linkage`); paste-an-address is the lean form |

### Region C — The UNBUILT verify half (the verdict gap — the IMMEDIATE next)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| C1 | **the verification verdict + operator review console** (concept 6) — a human views the recording vs the expected outcome → approve/reject → triggers settlement | core | HIGH | **THE immediate gap after proof-capture** — proof is CAPTURED but there is NO verdict mechanism (SUBMITTED → VERIFIED/REJECTED); it's the build order's "verification" step |
| C2 | flip `PROOF_UPLOAD_ENABLED` on | sub | HIGH | proof upload is built but OFF; turn it on as part of C1 (the verdict needs the proof flowing) |

### Region D — The spine + trust/legal floor

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| D1 | **task lifecycle state machine + money notifications** (concept 7) — `funded → submitted → under_review → verified\|rejected → paid\|refunded` | core | HIGH | the jump-status machine exists; the MONEY states + their notifications don't |
| D2 | **identity floor + payout-approval** (concept 8) | sub | HIGH | phone verification exists; payout-approval (operator-approves-above-threshold) doesn't; weight depends on E1 |
| D3 | **platform ToS** (concept 9) — money/custody/refund terms + crypto-risk disclosure | sub | MED | not built; weight depends on E1 |
| D4 | **two-phase hold** (concept 10) — an N-day claw-back window before withdrawal | sub | HIGH | not built; the only remedy for irreversible crypto payouts |

### Region E — The launch decisions + ops (the frame)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| E1 | **the launch-stance decision** (the open MUST from minimal-launch) — real-money-public vs **controlled (capped/invite, one operator)** vs points-only | core | HIGH | the user wants REAL money; the recommendation is controlled; this GATES the weight of D2/D3 and gates building the rail (B4) |
| E2 | the **operator runbook + first real funds** (launch ops) — the manual operator process for fund-confirm/review/payout | sub | HIGH | the rail's launch form IS the runbook; real funds start-small/capped |
| E3 | the gateway **first-boot + healthcheck harden** (the just-committed work's next step) | side | MED | an infra prerequisite for the proof/bot path; NOT money-loop |
| E4 | the **build-order frame**: proof(done) → **verify** → **settle-on-points** → **rail** → end-to-end → launch; points-first as build/test, real-money-controlled as the launch | core | HIGH | the sequencing spine (minimal-launch headline) |

---

## State Summary

- **Territory echo:** the MVP definition + the actual built-vs-unbuilt state + the 10-concept space.
- **Purpose echo:** the next ~10 big steps to a launchable MVP, grounded + sequenced.
- **Coverage map:** A (built) — confirmed (code-surveyed); B (money half) — confirmed UNBUILT (grep found no services); C (verdict) — confirmed UNBUILT (the immediate gap); D (spine+floor) — confirmed unbuilt/partial; E (decisions+ops) — confirmed.
- **Confirmed-absent:** the AI verification pipeline (deferred per minimal-launch — manual review is the launch form); the graduations (USDT, contract-escrow, auto-release, HA) — all post-MVP, correctly out of scope.
- **Concept-names list:**
  - `proof-done-verdict-next` (structural-reference, A2/C1) — proof-capture is built; the verdict/operator-console is the immediate gap (the build order's "verify" step).
  - `ledger-model-but-no-engine` (coined-term, A5/B) — the Payment ledger schema exists; no money service writes to it.
  - `settlement-flag-not-built` (structural-reference, B1) — the headline `SETTLEMENT_BACKEND` selector + points backend isn't built yet.
  - `points-first-build-test` (vocabulary, E4) — build the loop once on points, flip to TON for real money.
  - `launch-stance-open` (structural-reference, E1) — the one genuine user decision still open.
  - `rail-is-a-runbook` (vocabulary, B4/E2) — the TON rail's launch form is a ledger + an operator runbook, not platform TON code.
- **Synthesis re-test (inherited-commitment confirmations from the survey):** (i) the **build order HOLDS** — proof is verified-built, so "verify next" is correct; (ii) **points-first HOLDS** — the flag/loop isn't built, so it's still the right next architecture; (iii) the **clarifier is substrate** (in-progress, off) — not a money-loop blocker.
- **Frontier flags:**
  - The launch-stance decision (E1) is a USER call that gates D2/D3 weight + B4 timing — surface it.
  - Is the verdict/console (C1) or the SETTLEMENT_BACKEND-flag-on-points (B1) the literal step-1? (sensemaking — they're tightly coupled: the verdict triggers settlement, which needs the flag/engine).
  - The points-only-forever product fork (minimal-launch's research frontier) — out of scope unless the user reopens it.
- **Workspace-populated:** `{populated: true, populated-at: 2026-06-19_13-2x, extent: 5 regions / 20 items}`.

---

## Telemetry

- Mode: artifact · Entry: signal-first
- Cycles: 5 (one per region) · Items: 20 · Tags: core 11 / sub 7 / side 2 / umbrella 0
- Sub-phase fired: no (explicit-bounded) · Focus-deep fired: yes (the MVP finding + the code survey + the config flags)
- Convergence: territory swept; no item filtered at uncertain level; nothing rejected
- Workspace-overload: not triggered
- Failure modes checked — LAYER 1: Missed-relevance (guarded — surveyed the real code vs assuming "it's all built"; found the money half + verdict UNBUILT) · Territory-mis-binding (no) · others (n/a) — none fired. LAYER 2: Interpretive-overstep (held to item-tagging + built/unbuilt facts; the *sequencing* of the 10 steps is left to sensemaking/decomposition) · Purpose-loss (no) · Self-coupling (no) — none fired.
- `items_with_mtime`: 0 · `items_without_mtime`: 20
- **Self-assessment: PROCEED** — the built-vs-unbuilt map is grounded in the real code; the build order + points-first commitments are re-confirmed against the current state; the 10-concept space + the launch-stance decision are on the table for sensemaking to sequence into the roadmap.
