# Route-Map — The TON Rail (Custodial Hot-Wallet)

## User Input

territory: `/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_07-11__ton-rail-custodial-wallet/` (this inquiry's artifacts — `_branch.md` + the six discipline outputs). goal: "a deep design spec of the TON rail (the chain-I/O substrate beneath the money ledger — the custodial hot-wallet + key custody, the send/confirm/watch primitives, the deposit-comment reconciliation, pay-to-Telegram-username) within the settled custodial / `off|points|real_crypto` / single-rail-per-task / TON-first / two-phase-hold frame — serving security / ship-readiness / de-risk-the-external-dependency / future-proofing." Save the route-map to `…/routelister.md`; the index lives at `…/_route.md` (fresh — created this run).

---

## Map Header

- **Mode:** root / project-space (breadth) · **Entry:** fresh
- **Identities enumerated:** 11 · **High-priority:** 5 · **Excluded:** 5
- **At-a-glance:** the onward field is **7 build-routes** (DEVELOP/DEEPEN — the 6 decomposition pieces + the manual-floor launch slice) and **4 sharpen-routes** (REFINE/TEST/CONSOLIDATE — the key-custody decision, the external-API validations, the graduation roadmap, the float-accumulation curve). The critical path the inquiry settled: **R7 (manual floor — the launch slice that ships with zero TON code) first**, then **R1+R6 → R2/R3 → R4** (the automation); **R3 (the deposit-watcher) is the first near-immediate automation**; **R8 (the key-custody decision) is the load-bearing security sharpening**.

---

## Route Index

| # | Direction | grain | kind | engagement-type | Priority | Conf |
|---|---|---|---|---|---|---|
| R1 | the custodial wallet + key custody (the security core) | project-space | teleological | DEVELOP | HIGH | MED |
| R2 | the send primitive (sign-and-send + seqno) | project-space | teleological | DEVELOP | HIGH | MED |
| R3 | the watch/confirm primitive (the deposit-watcher — first automation) | project-space | teleological | DEVELOP | HIGH | MED |
| R4 | the deposit-comment reconciliation (parse) | project-space | teleological | DEVELOP | MED-HIGH | MED |
| R5 | the @username resolver (Telegram Wallet + paste floor) | project-space | teleological | DEVELOP | MED | LOW |
| R6 | the rail interface + multi-rail registry | project-space | teleological | DEVELOP | MED-HIGH | MED |
| R7 | the manual-floor launch slice (a ledger + an operator runbook) | project-space | teleological | DEVELOP | HIGH | HIGH |
| R8 | the key-custody model decision (bootstrap → cap+sweep → MPC) | project-space | epistemic | REFINE | HIGH | MED |
| R9 | validate the external APIs (@wallet · TON-Connect · TON-SDK) | project-space | epistemic | TEST | MED | LOW |
| R10 | the graduation roadmap (operator→auto→MPC→contract-escrow; USDT) | project-space | epistemic | CONSOLIDATE | MED | MED |
| R11 | the float-accumulation curve (sets the sweep cadence) | project-space | epistemic | TEST | MED | LOW |

---

## Per-Route Records

### R1 — the custodial wallet + key custody (the security core)
- **Goal:** the rail spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build what holds all the funds + the signing key — one custodial TON wallet contract, the key, the hot-cold split + float-limit, the custody of the signing action (operator-signs → auto-sign).
- **WHY:** decomposition's P1; the critique's D1 Custody-Safety is the top-weighted dimension — the custodial key is the system's single biggest loss vector.
- **Priority:** HIGH · **Confidence:** MED (the launch form is the operator's wallet — see R8 — so the platform-held wallet is a graduation)
- **Guidance Mode:** compact
  - · "bound the blast-radius (the problem is float-bounding, not key-hardening) — an ENFORCED hot-cap + sweep-to-cold, not 'amounts are small'" (the critique's E3 caveat — un-withdrawn balances + concurrent escrow accumulate)
  - · "operator-controls (per-send limits / approval) to bound operator-diversion" (bc operator-signs at launch)
  - **Meaning-gaps:**
    - the launch custody form (operator's-wallet vs platform-held key) — high — decided in R8 (the bootstrap)
    - the enforced cap + sweep cadence — mid — couples to R11 (the float curve)

### R2 — the send primitive (sign-and-send + seqno)
- **Goal:** the rail spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build the outbound primitive — build + sign + broadcast a TON transfer, seqno-protected, serving the unified refund-send + withdrawal-send, writing `tx_ref`.
- **WHY:** decomposition's P2; the **seqno gives on-chain exactly-once** — the complement to settlement's DB-level exactly-once (the DB prevents issuing a dup; the seqno prevents the chain accepting one — innovation E4).
- **Priority:** HIGH · **Confidence:** MED (the launch form is operator-signs; the automated signer is the graduation)
- **Guidance Mode:** compact
  - · "ONE send primitive serves the refund-send (settlement) + the withdrawal-send (wallet-linkage)" (the inherited unified outbound seam — one key-touching path)
  - · "sends from the one hot-wallet are serial (seqno-ordered) — a throughput ceiling the highload-wallet/batching graduation lifts" (the critique's E4 caveat)
  - · "failed-send-retry reuses the SAME seqno (the chain rejects the duplicate); classify pending-vs-failed before retrying" (innovation E9 + critique caveat)

### R3 — the watch/confirm primitive (the deposit-watcher — first automation)
- **Goal:** the rail spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build how the platform learns, finally and once, that a tx (in or out) landed — watch the hot-wallet's incoming txs, confirm finality, confirm outbound sends, idempotent on tx-hash.
- **WHY:** decomposition's P3; **the critique marked it the FIRST near-immediate automation** — the manual floor (operator reads a TON explorer) is zero-code but doesn't scale past a handful, so the watcher arrives almost immediately after the floor ships.
- **Priority:** HIGH · **Confidence:** MED (rests on the TON API/SDK choice — R9)
- **Guidance Mode:** compact
  - · "watch incoming → an event feed for the parser (R4); confirm finality (a masterchain block, not mempool); `Payment.status` pending→completed→failed" (bc money-integrity)
  - · "idempotent on tx-hash (each tx processed once)" (bc no double-credit)
  - **Meaning-gaps:**
    - the TON API/SDK choice (toncenter / TON API / lite-server) — mid — decided in R9

### R4 — the deposit-comment reconciliation (parse)
- **Goal:** the rail spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build how the rail turns an incoming tx into a deposit event funding can match — parse the native comment (+ jetton forward-payload for USDT), emit `{sender, amount, comment, tx-hash, rail}`.
- **WHY:** decomposition's P4; **parse-not-match** — the rail PARSES + emits; *funding* decides which task owns it (the boundary that keeps the rail a thin substrate).
- **Priority:** MED-HIGH · **Confidence:** MED
- **Guidance Mode:** compact
  - · "the rail provides chain-bytes; funding decides ownership — no money logic in the rail" (the parse-not-match boundary)
  - · "the comment-matching floor inherits funding's exchange-stripped-comment failure class → the operator-queue" (the critique's FP-c caveat)

### R5 — the @username resolver (Telegram Wallet + paste floor)
- **Goal:** the rail spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build how the rail turns a Telegram @username into a payable TON address — via the Telegram Wallet (@wallet), with a paste-a-TON-address fallback.
- **WHY:** decomposition's P5; the inherited wallet-linkage @username cash-out. The rail *resolves*; *withdrawal* owns the destination.
- **Priority:** MED · **Confidence:** LOW (rests on the @wallet API — R9; the quarantine)
- **Guidance Mode:** compact
  - · "paste-a-TON-address is the un-quarantined floor; @username-via-@wallet is the automation (validate the @wallet API)" (the inherited quarantine; paste carries a typo-loss class @username eliminates)

### R6 — the rail interface + multi-rail registry
- **Goal:** the rail spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build the thin interface the money concepts call — `receive-feed · confirm · send · resolve-address` — plus the registry (single-rail-per-task pins one), binding `Payment.coin_ticker`.
- **WHY:** innovation's E1/E6 (the Provider/Signer/Resolver adapter shape; a bidirectional adapter — called for send/resolve, an event-source for deposit/confirm).
- **Priority:** MED-HIGH · **Confidence:** MED
- **Guidance Mode:** compact
  - · "shape it as a Signer (R1+R2) / Provider (R3+R4, emits events) / Resolver (R5) adapter — the canonical web3 shape" (innovation E1)
  - · "keep it THIN + TON-shaped; formalize the interface only when USDT actually graduates (YAGNI)" (the sensemaking + critique caveat)
  - · "USDT-on-TON reuses the SAME wallet/key/address (one-address-covers-jettons) + jetton-aware send/watch — light custody, real jetton work" (critique E7)

### R7 — the manual-floor launch slice (a ledger + an operator runbook)
- **Goal:** the rail spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build/document the smallest shippable rail — the operator does all chain I/O by hand (signs sends from a wallet app, reads incoming via a TON explorer, pastes addresses) and the platform records `tx_ref`/`coin_ticker` on the ledger.
- **WHY:** **the launch slice** — innovation's headline (E2): the rail ships with **zero platform-side TON code**; the money loop closes end-to-end; the TON SDK/watcher/signer are the *first automation*, not prerequisites.
- **Priority:** HIGH · **Confidence:** HIGH (it is just a ledger-recording path + a runbook)
- **Guidance Mode:** compact
  - · "the operator runbook + the ledger-recording UI — the rail unblocked with no TON code" (the de-risking launch slice)
  - · "the deposit-watcher (R3) is the first automation it graduates into (manual deposit-reading doesn't scale past a handful)" (the critique's E2 refine)
  - · "inherits the manual failure classes — exchange-stripped comment → operator-queue; paste typo → loss-risk" (the critique's FP-c)

### R8 — the key-custody model decision (bootstrap → cap+sweep → MPC)
- **Goal:** the rail spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** REFINE
- **Movement:** decide the launch custody form and its hardening path — the operator's-wallet bootstrap vs a platform-held key; the enforced hot-cap + sweep; the operator-controls; the MPC/multisig graduation.
- **WHY:** the critique's load-bearing security sharpening — **E5's operator-as-launch-custodian is a trusted-founder bootstrap, time-boxed with explicit expiry triggers (operator-not-founder OR float>N)**; the custodial key is the system's biggest loss vector.
- **Priority:** HIGH · **Confidence:** MED (the launch bootstrap is clear; the hardening path is staged)
- **Guidance Mode:** compact
  - · "launch: the operator's own wallet IS the hot-wallet (zero platform key-management) — a TRUSTED-FOUNDER, start-small bootstrap ONLY" (critique E5 — no system sits between the operator and the funds)
  - · "expiry triggers: operator-is-not-the-trusted-founder OR float exceeds N → a platform-held key + controls, then MPC/multisig" (the time-box)
  - · "float-bounding is the security posture: an enforced hot-cap + sweep-to-cold" (critique E3)

### R9 — validate the external APIs (@wallet · TON-Connect · TON-SDK)
- **Goal:** the rail spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** TEST
- **Movement:** validate the three external dependencies the rail layers on — the Telegram Wallet (@username), TON Connect (the funding-request + proof), and the TON API/SDK (the watcher/sender).
- **WHY:** the three inherited quarantines + the TON-API choice — but **all OFF the critical path** (the manual floor ships without any of them); they are conversion/automation optimizations.
- **Priority:** MED · **Confidence:** LOW (the point is they are unvalidated)
- **Guidance Mode:** compact
  - · "each has a manual fallback (paste / comment / operator-reads) — validate post-floor; none blocks launch" (the de-risking; the floor is the floor)
  - · "pick the TON API/SDK (toncenter / TON API / lite-server / ton-sdk) — affects reliability + self-hosting" (the R3/R2 dependency)

### R10 — the graduation roadmap (operator→auto→MPC→contract-escrow; USDT)
- **Goal:** the rail spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** CONSOLIDATE
- **Movement:** consolidate the rail's evolution into one coherent roadmap — the custody-hardening chain (operator-signs → auto-sign → MPC/multisig → contract-escrow) + the USDT-on-TON jetton graduation, with their triggers.
- **WHY:** innovation's E8 — **the evolution is AWAY from custody**; the early chain is smooth, but **contract-escrow is a discontinuous re-architecture** (a non-custodial trust model that changes the money concepts), correctly far/heavy/possibly a separate inquiry.
- **Priority:** MED · **Confidence:** MED
- **Guidance Mode:** compact
  - · "USDT-on-TON (stable-value demand) is a light jetton-graduation on the same wallet; contract-escrow (liability/volume) is a heavy non-custodial re-architecture — a likely separate inquiry" (critique E8)

### R11 — the float-accumulation curve (sets the sweep cadence)
- **Goal:** the rail spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** TEST
- **Movement:** measure how fast the hot float accumulates (un-withdrawn balances delayed by the two-phase-hold + concurrent funded-task escrow) — which sets the enforced hot-cap + the sweep cadence (R1/R8).
- **WHY:** the critique's unexplored region — "small per-task amounts" ≠ "small float"; the accumulation curve determines the launch security posture's tightness.
- **Priority:** MED · **Confidence:** LOW (an empirical curve, no data yet)
- **Guidance Mode:** compact
  - · "observable once tasks + withdrawals flow; tightens or loosens the cap+sweep in R1/R8" (bc it bounds the custodial blast-radius)

---

## Excluded (candidate-concepts considered + rejected, with reasons)

| Candidate | Why excluded |
|---|---|
| **The money-accounting + the reconciliation/release LOGIC** (which-task-owns-a-deposit; the funded-gate; the release-gate) | `_branch` NOT-list — the money concepts (funding/settlement/withdrawal) own the decisions; the rail provides only chain-bytes (parse-not-match). |
| **The withdrawal destination** (the Jumper's external wallet — where their balance goes) | wallet-linkage's concept; the rail *resolves* an @username to it (R5) but does not own the destination. |
| **Contract-escrow as a LAUNCH build** | A far, heavy, non-custodial re-architecture (a trust-model change that alters the money concepts); R10 names it as a graduation, but building it is out — likely a separate future inquiry. |
| **Re-deciding single-rail-per-task / the launch stance / the settlement-backend** | Settled upstream; out of scope. |
| **A heavy multi-rail plugin framework at launch** | YAGNI (the sensemaking + critique caveat) — the interface stays thin + TON-shaped; it formalizes only when USDT graduates (R6/R10). |

---

## Telemetry

- **Mode:** root / project-space (breadth) · **Entry:** fresh (created `_route.md` this run)
- **Identities enumerated:** 11 · **Routes by kind:** teleological 7 (R1–R7) / epistemic 4 (R8–R11) · **High-priority:** 5 (R1, R2, R3, R7, R8)
- **Engagement-type distribution:** DEVELOP 7 · REFINE 1 · TEST 2 · CONSOLIDATE 1
- **Individuations made:** kept R7 (the manual-floor launch slice) split from R1–R6 (it is the launch *configuration* + the operator runbook + the ledger-recording path — a distinct, highest-near-term buildable, not the automation); folded the operator-as-custodian bootstrap + the enforced-cap/sweep + the expiry-triggers into R8 (one coherent custody-decision route); routed contract-escrow-as-a-build to Excluded (R10 names it as a graduation).
- **Uncertain individuations flagged:** R1 (custody) vs R8 (the custody decision) — R1 builds the wallet/key, R8 decides the model/bootstrap; review on a depth run if they prove inseparable.
- **Stale entries:** none (fresh).
- **Convergence:** swept at identity resolution; a second sweep yielded no new goal-relevant identities. Frontier flags: none.
- **Failure modes checked** — LAYER 1: Over-merge (guarded — R7 split as the launch slice; R8 split as the custody decision) · Under-coverage (all 6 pieces + the manual floor + the 4 critique corrections + the open flags covered) · Wrong-grain (identities, not manifestations) · Goal-loss (every route biased to the rail-spec goal) · Type-misassignment (each verb partitioned by kind + checked) · Index-drift (fresh) — none fired. LAYER 2: Selection-creep (no winner chosen — Priority attributive) · Process-coupling (no control-flow routes — the critical path R7-first → R1+R6 → R2/R3 → R4 is a header signal, not a route) · Description-collapse (prescriptive directions) · Manifestation-dump (one route per identity) — none fired.
- **Self-assessment verdict: PROCEED** — the onward route-field is enumerated, typed, and guided; ready for the consumer.
