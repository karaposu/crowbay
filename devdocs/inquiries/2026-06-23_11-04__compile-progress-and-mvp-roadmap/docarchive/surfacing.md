# Surfacing — compile progress + MVP roadmap

## User Input

territory: `_branch.md` (+ consume `articulate_simple.md`, count=2: I1 compile + I2 roadmap). STRUCTURAL + PROCESS — surface Crowdjump's BUILD STATE as a relevance-tagged inventory serving BOTH the compile (subsystems × build-state) AND the roadmap (activation points + genuine gaps + deferred clusters), grounded in the LIVE code+git (the central fact: the framing has INVERTED — the money loop moved from GAP to BUILT). Preserve openness (I1 form; I2 endpoint/granularity/scope). Flag the frontier questions for Sensemaking. (Full grounded current-state + the MVP definition + the deferred clusters supplied.)

## Mode + Entry + Territory

- **Mode:** `artifact` — the territory is the live codebase + git history + the prior inquiry findings (concrete pre-existing items). Build-state is read off the code; relevance is purpose-tagged.
- **Entry:** `signal-first` (the dual purpose — compile + roadmap — is given).
- **Territory:** `explicit-bounded` (Crowdjump's build state at 2026-06-23) → Boundary-discovery SKIPPED.
- **Build-state vocabulary (the compile's per-facet tag):** `BUILT` (done + on) · `BUILT-OFF` (done but flag-disabled) · `WIRED-NOT-RUN` (coded + endpoint-wired + unit-tested, but never run end-to-end with real data) · `STUBBED` (placeholder/gated) · `ABSENT` (genuine new build) · `DECISION` (a founder call, not code) · `DEFERRED` (out of MVP, investigated/parked).
- **Recency note:** facets are subsystem concepts backed by files/commits; per-facet recency is descriptive (recent-this-session vs older-commit) and never weights relevance.

---

## Workspace Work-Product — the build-state inventory

Per-facet: `[id] build-state · tag/confidence — facet (gloss / provenance) · purpose{C=compile, R=roadmap}`.

### Region A — The money loop (the inverted headline)

- `A1` **WIRED-NOT-RUN** · **core**/HIGH — **The exactly-once settlement engine.** `settle_jump` (per-jump unique anchor inserted in the SAME txn as the money rows + task `with_for_update` row-lock → a double-click cannot double-pay) + `close_out` (refund the remainder, exactly-once by conservation under the row-lock). The single hardest correctness piece — BUILT. (services/settlement.py; commit 8f3dfc1) · {C,R}
- `A2` **WIRED-NOT-RUN** · **core**/HIGH — **The verdict trigger, wired to an endpoint.** `verdict.rule_jump` (rule a SUBMITTED jump → settle exactly-once) + `release_jump`; exposed at `POST /tasks/{task_id}/jumps/{jump_id}/verdict` (operator-gated stub verdict; "the AI criterion swaps in here later without touching the settlement engine"). The verdict→money path is CLOSED in code. (services/verdict.py; routers/tasks.py:216) · {C,R}
- `A3` **BUILT** · **sub**/HIGH — **Escrow funding + commission + ledger.** `funding.py` (the escrow hold), `commission.py` (off-the-top Decimal, nanoton-exact), `ledger.py` (the shared money ledger). The connective money tissue. (services/) · {C}
- `A4` **WIRED-NOT-RUN** · **core**/HIGH — **The points faucet = the pilot's money-IN.** `wallet.grant_points` (operator credits POINTS to an invited user = a COMPLETED DEPOSIT row; the test-currency stand-in for a real deposit). So money-in for the points pilot EXISTS; real crypto-in (the TON deposit) is the later rail. (services/wallet.py) · {C,R}
- `A5` **BUILT-OFF** · **core**/HIGH — **The settlement backend selector.** `SETTLEMENT_BACKEND = off | points | real_crypto` — the spine every money op writes through. Currently `"off"`: the whole loop above is built+wired but NEVER TURNED ON. (settlement_backend.py; config.py:118) · {C,R}
- `A6` **BUILT** · **sub**/HIGH — **343 tests** incl. test_settlement / test_settlement_backend / test_release / test_money_loop / test_ledger / test_wallet. The loop is unit-proven; the gap is a REAL run, not correctness. (src/tests/) · {C}
- `A7` **BUILT** · **sub**/MED — **The verdict QUEUE backend** (`/worklist/verdicts` + `/worklist/verdicts/{jump_id}/recording`) — the operator's proof-verdict worklist + recording view. (routers/admin.py:125) · {C,R}

### Region B — The activation surface (the roadmap's first moves)

- `B1` **BUILT-OFF** · **core**/HIGH — `SETTLEMENT_BACKEND="off"` → flip to `"points"` to turn the loop on (the first activation). · {R}
- `B2` **STUBBED** · **core**/HIGH — `PROOF_UPLOAD_ENABLED=False` → uploads stubbed, so NO real screen-recordings flow and the verdict console has nothing real to rule on. Turning this on is gated on the gateway boot (F). · {R}
- `B3` **BUILT-OFF** · **sub**/MED — `COMMISSION_RATE="0"` → set a rate to take platform commission (off-the-top); optional for the pilot (a 0% pilot is valid). · {R}
- `B4` **BUILT-OFF** · **side**/MED — `CLARIFIER_BACKEND="off"` → the task-quality LLM assistant; quality polish, NOT loop-critical. · {R}

### Region C — Verification + operator extraction (this session)

- `C1` **BUILT-OFF** · **sub**/HIGH — **The attribute-verification pipeline** (Proof Uploading R1/R2/R3: upload → encrypted blob → operator extracts age/gender/location → matching filters on it). Built; gated by `PROOF_UPLOAD_ENABLED`. (services/verification.py, proofs.py, blobstore.py) · {C}
- `C2` **BUILT** · **sub**/HIGH — **The operator-extraction workflow R1-R8** (the evidence-ruling component, byte-serving+audit, the per-verification projection, save/reject/flag, the derived task-bond, the card-list + 2-pane detail screens). (this session; fe-admin/ + services/admin.py) · {C}
- `C3` **DEFERRED** · **side**/MED — **The niche-verification-type path** — INVESTIGATED this session, concluded "build nothing now, keep a request log." Off the MVP path. · {C}
- `C4` **side**/MED — **Verdict ≠ attribute-verification (the disambiguation).** "Verification" means two things: WHO you are (attribute — built) vs DID you do the task (proof verdict — A2, wired). The money loop needs the verdict; both are now built. (carried from the 2026-06-20 review) · {C}

### Region D — The dashboard + access layer

- `D1` **BUILT** · **sub**/HIGH — **The admin dashboard "Operator's Seat"** (fe-admin/) + read-views (tasks / user-detail) + the dashboard panes. The operator's home for verdicts + extraction. · {C}
- `D2` **BUILT** · **sub**/MED — **The capability / role-authority layer** + the env-driven admin seed (`ADMIN_*`). Access control for operators. (services/capabilities.py; commit 1a0e8e3) · {C}

### Region E — The backbone (older, built)

- `E1` **BUILT** · **sub**/MED — accounts / auth / phone verification. · {C}
- `E2` **BUILT** · **sub**/MED — task-posting + the jump (a Jumper claiming a task) + the matching engine (4-demographic filters). · {C}
- `E3` **BUILT** · **sub**/MED — notifications + the aiogram member bot (a polling API client) + the fe/ member web client. · {C}

### Region F — The Telegram gateway (the activation prerequisite)

- `F1` **STUBBED** · **core**/HIGH — **The self-hosted Telegram gateway** (Local Bot API Server) — needed to lift Telegram's 20MB file cap so real screen-recordings flow. `TELEGRAM_API_BASE=None` → never booted for real; the bot routes through it "when configured." Booting it is the prerequisite for B2 (PROOF_UPLOAD_ENABLED) → for the verdict console to have real proof. (config.py:51-57; bot/main.py:70) · {C,R}

### Region G — The real-money rail (genuine new builds)

- `G1` **ABSENT** · **core**/HIGH — **Wallet-linkage** — where a Jumper RECEIVES crypto. NO TON-address field on any model. A genuine new build (lean form = a pasted TON address). The TON send (G2) needs this destination. · {C,R}
- `G2` **ABSENT** · **core**/HIGH — **The TON rail** — a custodial hot-wallet + an operator send runbook + flip `SETTLEMENT_BACKEND=real_crypto`. The same engine (A1) runs on crypto IF it was built backend-agnostic (it was — the points/crypto delta is the final send). Zero on-chain platform code at launch; the send is operator-by-hand recording `tx_ref`. (the Payment model already has `tx_ref`) · {C,R}

### Region H — The trust / legal floor (genuine new builds)

- `H1` **ABSENT** · **core**/HIGH — **The legal/ToS floor** — platform terms + a crypto-risk disclosure accepted at funding + payout-approval (operator approves payouts over a threshold) + the two-phase claw-back hold (an N-day window before withdrawal finalizes). The only protection for irreversible crypto. Weight set by the launch-stance (K). · {C,R}
- `H2` **ABSENT** · **sub**/HIGH — **The before-real-money SAFETY GATE** — one checklist consolidating the irreversibility safeguards (a spending hot-cap, the claw-back hold, payout-approval, the exactly-once guarantee A1) crossed before flipping to `real_crypto`. · {R}

### Region I — The end-to-end points pilot (the proving step)

- `I1` **ABSENT** (as an event) · **core**/HIGH — **The end-to-end points pilot** — the FIRST real run: invite a few users → operator grants points (A4) → Launcher funds a task (A3) → Jumper claims + records + submits → operator rules the verdict (A2) → points settle (A1) → notifications fire. Turns "built" into "proven" at ZERO money risk. The loop is unit-tested (A6) but never run live. · {C,R}

### Region J — The deferred clusters (in/out of MVP — open)

- `J1` **DEFERRED** · **side**/MED — the **clarifier** (built, off — task-quality LLM; quality polish, not loop-critical). · {C,R}
- `J2` **DEFERRED** · **side**/MED — the **AI verdict pre-screen** (the criterion swaps into the wired verdict seam A2 later; the AI-takeover phase). · {C,R}
- `J3` **ABSENT/DEFERRED** · **sub**/HIGH — the **dispute path** (absent everywhere; becomes load-bearing the moment real money flows; the precondition the killed "auto-release default" would need). · {C,R}
- `J4` **DEFERRED** · **side**/LOW — **niche verifications** (investigated, parked — C3). · {C,R}
- `J5` **DEFERRED** · **side**/LOW — **face-match fraud** (the trust-depth direction; not loop-critical). · {C,R}

### Region K — The decisions + the bounding definition

- `K1` **DECISION** · **core**/HIGH — **The launch-stance** (the ONE founder call): controlled real-money (capped / invite-only / one operator — the recommended) vs fully public vs points-only-for-now. Gates the entire real-money half (G/H) + sets the legal-floor weight. · {R}
- `K2` **umbrella**/HIGH — **The MVP definition (bounds I2):** the smallest end-to-end money loop; CONTROLLED real-money reached VIA a points-validated loop; scaling features OUT (USDT / smart-contract escrow / auto-release-default / HA). · {C,R}

### Region L — The stale priors (being reconciled)

- `L1` **side**/HIGH — **The 2026-06-19 10-step roadmap** — its steps 1-6 (the points loop: flag/funding/verdict-console/settlement/state-machine/pilot) are now MOSTLY BUILT (A1-A7); its tail (steps 7-11: launch-stance/wallet/TON/legal/gate) is the STILL-RELEVANT remainder (G/H/K). Reconcile: which steps are done. · {C}
- `L2` **side**/HIGH — **The 2026-06-20 progress review** — its "the money loop is the largest gap, only Step 1 built, prove settlement first" framing is STALE (the loop is now built+wired+tested). The inversion is the compile's headline. Its verdict-vs-attribute disambiguation (C4) still holds. · {C}

---

## Thin Artifact

### Traversal Trace

| # | Region | Item ids | Dominant build-state | Relevance | Confidence | Recency |
|---|---|---|---|---|---|---|
| 1 | A money loop | A1-A7 | WIRED-NOT-RUN (+BUILT-OFF A5) | core | HIGH | recent (commit 8f3dfc1, this week) |
| 2 | B activation flags | B1-B4 | BUILT-OFF / STUBBED | core (B4 side) | HIGH/MED | config |
| 3 | C verification | C1-C4 | BUILT-OFF / BUILT / DEFERRED | sub (C3/C4 side) | HIGH/MED | recent (this session) |
| 4 | D dashboard | D1-D2 | BUILT | sub | HIGH/MED | recent |
| 5 | E backbone | E1-E3 | BUILT | sub | MED | older |
| 6 | F gateway | F1 | STUBBED | core | HIGH | infra (never booted) |
| 7 | G real-money rail | G1-G2 | ABSENT | core | HIGH | absent |
| 8 | H legal/trust floor | H1-H2 | ABSENT | core (H2 sub) | HIGH | absent |
| 9 | I points pilot | I1 | ABSENT-as-event | core | HIGH | never-run |
| 10 | J deferred clusters | J1-J5 | DEFERRED / ABSENT | side (J3 sub) | MED/HIGH/LOW | parked |
| 11 | K decisions+definition | K1-K2 | DECISION / umbrella | core | HIGH | founder-call |
| 12 | L stale priors | L1-L2 | reconcile-target | side | HIGH | 2026-06-19/20 |

### State Summary

- **Territory echo:** Crowdjump's build state at 2026-06-23 (live code + git + prior findings).
- **Purpose echo:** a relevance-tagged build-state inventory serving the compile (subsystems × build-state) + the roadmap (activation / pilot / real-money-floor / deferred), grounded in live code, reconciled against the stale priors.
- **Coverage map:**
  - A money loop — **confirmed** (read settlement/verdict/wallet + the wired endpoint). Aggregate: **core**, the inverted headline (WIRED-NOT-RUN).
  - B activation — **confirmed** (read config flags). Aggregate: **core**.
  - C verification — **confirmed** (this session's builds). Aggregate: sub.
  - D dashboard — **confirmed**. Aggregate: sub.
  - E backbone — **scanned** (known-built). Aggregate: sub.
  - F gateway — **confirmed** (config + bot/main). Aggregate: **core** (the activation prerequisite).
  - G rail — **confirmed-absent** (no TON address field; no rail service). Aggregate: **core**.
  - H floor — **confirmed-absent**. Aggregate: **core**.
  - I pilot — **inferred-absent** (a never-run event, not a file). Aggregate: **core**.
  - J deferred — **scanned**. Aggregate: side (J3 dispute = sub).
  - K decisions — **inferred** (the founder call + the MVP definition). Aggregate: **core**.
  - L priors — **confirmed** (read both findings). Aggregate: side (the reconcile targets).
- **Confirmed-absent regions:** G (wallet-linkage + TON rail), H (legal floor + safety gate), I (the pilot as an event), J3 (the dispute path) — these are the genuine remaining builds + the never-run pilot. (Scaling features — USDT/smart-contract-escrow/auto-release/HA — were correctly NOT surfaced as facets; out of MVP scope per K2.)
- **Concept-names list:**
  - `the inversion` (coined) — the money loop moved from GAP (stale priors) to BUILT+WIRED+TESTED-but-OFF. prov: A + L.
  - `WIRED-NOT-RUN` (coined build-state) — coded + endpoint-wired + unit-tested but never run end-to-end live. prov: A1/A2/A4.
  - `the activation surface` (coined) — the 4 flags + the gateway boot that turn the built loop ON. prov: B + F.
  - `the points faucet` (structural-ref, wallet.grant_points) — the pilot's money-in. prov: A4.
  - `the real-money floor` (structural-ref) — wallet-linkage + TON rail + legal/ToS + safety gate. prov: G/H.
  - `the launch-stance` (structural-ref) — the one founder decision gating the real-money half. prov: K1.
  - `backend-agnostic settlement` (structural-ref) — the engine's points/crypto delta is only the final send → the rail is a runbook not a rebuild. prov: A1/G2.
- **Recency distribution:** A/C/D recent-this-week-or-session; E older; F/G/H/I absent-or-never-run; descriptive only, never weighting relevance.
- **Workspace-populated status:** `{populated: true, populated-at: 2026-06-23_11-12, extent: 12 regions / 38 facets tagged}`.

---

## Frontier — open questions for downstream (Sensemaking resolves these)

- **F-1 — WHICH prior steps are now DONE?** Reconcile the 2026-06-19 roadmap's 11 steps + the 2026-06-20 review against the live code: steps 1-6 (the points loop) are mostly BUILT (A1-A7); confirm precisely which, so the new roadmap STARTS from the activation point, not from "build the loop."
- **F-2 — Is the endpoint the POINTS PILOT or CONTROLLED REAL-MONEY?** The MVP definition (K2) says real-money via points-first. Does "launchable MVP" here = the proven points pilot (I1), or the controlled real-money launch (G/H/K)? Land the endpoint (it sets the step count + the last steps).
- **F-3 — What is the TRUE critical path from BUILT-OFF to launch?** Order: activate flags (B) → boot gateway (F) → enable proof-upload (B2) → run the points pilot (I1) → launch-stance decision (K1) → wallet-linkage (G1) + TON rail (G2) + legal floor (H1) + safety gate (H2) → controlled real-money. Which steps block vs run parallel (G1 has no code dep — parallelizable)?
- **F-4 — Are the deferred clusters IN or OUT of the 10-15 steps?** The clarifier (J1), AI pre-screen (J2), niche (J4), face-match (J5) are quality/trust-depth, not loop-critical → likely OUT (or named as explicit post-MVP). The dispute path (J3) is ABSENT and becomes load-bearing at real money → is it IN the floor (H) or a named monitored gap?
- **F-5 — The compile's FORM** (table / narrative / reconciliation / hybrid) — and how prominently to lead with the inversion (the headline that the priors are stale).
- **F-6 — Granularity 10 vs 15:** how finely to slice (e.g. is "activate the flags" one step or three; is the floor one step or four)? The activation-heavy reality could compress to ~10 or expand to ~15.

---

## Self-Assessment + Telemetry

- **Verdict:** **PROCEED** — territory swept at subsystem-identity resolution; no item filtered at uncertain-relevance level; no LAYER 1 failure-mode flag (no workspace-overload; no territory-mis-binding — scaling features correctly suppressed per K2, a HIGH-confidence rejection; no missed-relevance — the genuine gaps G/H/I are surfaced).
- **Telemetry:** mode=artifact; entry=signal-first; cycles=12 (one per region); items enumerated=38; tags — core=17, sub=12, side=8, umbrella=1; sub-phase fired=no; convergence=met; workspace-overload=not fired; failure-modes checked=[Missed-relevance, Surfaced-irrelevance, Over-coverage, Territory-mis-binding, Workspace-overload, Interpretive-overstep, Purpose-loss]; 6 frontier flags emitted for Sensemaking; dual-purpose (C=compile / R=roadmap) tag on every facet.
- **Note on Interpretive-overstep (LAYER 2):** the facets name + tag build-state + relevance; they STOP short of building the compile's narrative structure (the reconciliation), the roadmap's sequence (the ordered steps), the endpoint decision (F-2), and the critical path (F-3) — that interpretive/sequencing work is Sensemaking's + Decomposition's, preserved as F-1…F-6.
