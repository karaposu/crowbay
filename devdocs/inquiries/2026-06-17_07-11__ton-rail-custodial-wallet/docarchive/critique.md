# Critique — The TON Rail (Custodial Hot-Wallet)

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_07-11__ton-rail-custodial-wallet/_branch.md` (problem context = `sensemaking.md` SV6 + `decomposition.md` 6 pieces; candidates = `innovation.md` E1–E9 + the assembly "Provider/Signer/Resolver adapter; launch = a ledger + an operator runbook"). Greenfield + `Payment.coin_ticker`/`tx_ref` verified in code during sensemaking.

---

## Phase 0 — Dimension Construction

**Extracted from sensemaking** (C1–C7, FP1–4, KI1–6, MN1–4) + the four `_branch` motivations: security / ship-readiness / de-risk-the-external-dependency / future-proofing. The custodial hot-wallet is **the system's single biggest loss vector** (all funds behind one key) — the dominant axis.

**Project-specific risk dimension check:** the candidate set touches the most security-sensitive operation in the system (holding all funds) + project artifacts (the `Payment` ledger, the operator role) → a mechanism-oriented risk axis is required. Adopted: **D1 Custody-Safety** (the key/custody axis) + **D3's reuse-not-duplicate** sub-criterion.

**Frame-premise test — the candidate-space rests on inherited commitments (the three money findings + the launch finding). Four load-bearing premises named + independently prosecuted:**

| Premise (inherited / claimed) | What-if-wrong | Independent evidence | Status |
|---|---|---|---|
| **FP-a** — the manual floor is a complete rail (zero platform-side TON code) | if the floor secretly needs platform code (to know a deposit arrived, was final, for which task), "ships with no TON code" collapses | even the floor needs the platform to LEARN of a deposit — an operator can read a TON explorer + enter it, but only at tiny volume | **HOLDS narrowly — the deposit-watcher is the first near-immediate automation** |
| **FP-b** — start-small bounds the custodial blast-radius | un-withdrawn balances + concurrent escrow can ACCUMULATE → the hot float grows even at small per-task amounts | the two-phase-hold delays withdrawals (balances pile up); many funded tasks pile escrow | **HOLDS only with an ENFORCED hot-cap + sweep** |
| **FP-c** — the three quarantines are one shape, each fallback complete | a manual fallback may carry a known failure class (exchange-stripped comment; paste typo) | funding's exchange-segment → operator-queue; wallet-linkage's paste-error class @username eliminates | **HOLDS — but the floor inherits those known failure classes** |
| **FP-d** — the operator-as-launch-custodian (E5) is safe under controls | if the operator IS the custodian, "controls" are meaningless — they can abscond with everything | no system sits between the operator and the funds in E5 | **QUARANTINED — safe only as a trusted-founder, start-small bootstrap** |

FP-a/b/c hold with sharpenings; **FP-d (operator-as-custodian) is the one genuinely contingent premise** — it is the zero-key-management bootstrap, safe only while the operator is the trusted founder and the float is small.

### Dimensions (weighted by purpose-fitness)

| # | Dimension | Weight | Critical? | Success criterion (substance/external-anchor where load-bearing) | Anchor |
|---|---|---|---|---|---|
| **D1** | **Custody-Safety / Key-Risk** | 0.26 | ✅ CRITICAL | the custodial key / operator-held float is the biggest loss vector; bound the blast-radius (enforced cap + sweep); control operator-diversion. *Substance probe:* a concrete key-compromise / operator-diversion scenario. | C3/FP2 + the custodial frame |
| **D2** | **Ship-Readiness / Floor-Completeness** | 0.22 | ✅ CRITICAL | the rail ships on the manual floor with the claimed zero-platform-TON-code; each manual fallback is genuinely complete. | FP-a/FP-c + KI2 |
| **D3** | **Inherited-Frame Coherence** | 0.15 | ✅ CRITICAL | fits the three money findings' seams (receive→funding, send→settlement+withdrawal, resolve→withdrawal), resolves their quarantines; single-rail / one-address / custodial; the `Payment` binding. *External anchor:* the schema + greenfield. | C4/C5 + Synthesis Trigger |
| **D4** | **Boundary-Cleanliness** | 0.12 | HIGH | the parse-not-match boundary holds; the rail stays chain-bytes-only, owns no money decisions. | KI1/FP3 |
| **D5** | **Send-Integrity / Exactly-Once** | 0.10 | HIGH | the seqno + DB two-layer; no double-send / replay; failed-vs-pending classified. | KI4/E4 |
| **D6** | **Extensibility / Future-Proofing** | 0.08 | MED | the Provider/Signer/Resolver shape + the graduation chain; USDT light, contract-escrow off-custodial; without over-abstracting (YAGNI). | E1/E7/E8 |
| **D7** | **Feasibility / Tractability** | 0.04 | MED | greenfield; TON SDKs known; the floor is trivial. | Resource perspective |
| **D8** | **Elegance / Parsimony** | 0.03 | LOW | the adapter shape; the floor's lightness. | FP minimum-complexity |

**Dimension validation (failure-mode #1/#4/#8 guard):** D1 covers the custody/key mechanism-risk (the dominant axis the default six omit); D2 the ship/floor-completeness (FP-a/c); D3 the inherited frame (external-anchor); D4 the parse-not-match boundary; D5 send-integrity; D6 extensibility; D7 feasibility; D8 parsimony. The failure space (a key compromise / operator-diversion; a floor that secretly needs code; a quarantine that doesn't resolve; the rail leaking money logic; a double-send) is spanned. No axis absent at the failure's actual plane.

---

## Phase 1 — Fitness Landscape

- **Viable region:** **a Provider/Signer/Resolver adapter beneath the ledger, owning chain-bytes not money decisions (parse-not-match), with a seqno+DB two-layer exactly-once send, on one custodial wallet** — schema/SDK-grounded, the money loop closes on it.
- **Boundary region (viability depends on a contingency):** **the manual floor's zero-TON-code claim** (depends on tiny volume — the deposit-watcher is the first automation) and **the operator-as-launch-custodian** (depends on a trusted founder + a small float). Strong cores, launch-window-bounded → REFINE territory.
- **Dead region:** non-custodial-from-day-one (contract-escrow is heavy — sensemaking eliminated for launch); a heavy multi-rail plugin framework at launch (YAGNI); the rail owning money decisions (which-task / release); MPC/multisig at launch (disproportionate to start-small).
- **Unexplored region:** the **float-accumulation curve** (how fast un-withdrawn balances + concurrent escrow pile up) that sets the hot-cap + the sweep cadence — no candidate measures it, yet it determines the launch security posture's tightness. Adjacent to D1 → flagged, not fatal.

---

## Phase 2 + 3 — Adversarial Evaluation + Verdicts

### E1 — The rail is a Provider/Signer/Resolver adapter · **SURVIVE** (keep-thin caveat)
- **Prosecution:** importing the ethers.js shape onto TON — does TON's model (wallet contracts, jettons, the comment standard) fit, or does the EVM-shaped abstraction leak? And it risks YAGNI (a heavy interface for one launch rail).
- **Defense:** the Provider (read+emit) / Signer (key+sign) / Resolver (address) split is rail-agnostic — the read/sign/resolve decomposition any custodial crypto rail has; TON SDKs (ton / tonweb / tonutils) expose exactly this; sensemaking already capped it at "thin, TON-shaped."
- **Collision:** **SURVIVE.** *Caveat:* keep it thin — don't build a multi-rail plugin framework before USDT actually graduates; the interface formalizes only at the USDT graduation. **D6✓ D3✓** — mechanism-independence **validated** (the canonical web3 shape + real TON SDKs + the greenfield ledger).

### E2 — The manual floor is a complete rail, zero platform-side TON code · **REFINE** (the deposit-watcher is the first automation)
- **Prosecution (FP-a, failure-case):** even the floor needs the platform to know a deposit arrived, was final, and for which task. If the operator reads a TON explorer (Tonviewer) and types it in, that's zero-code — but it doesn't scale past a handful of deposits and is error-prone (mistyped amount/task). So "zero TON code at launch" is true only at tiny volume; the deposit-watcher (P3) is needed near-immediately.
- **Defense:** for a start-small launch with a handful of tasks, the operator genuinely can read incoming + enter deposits; the money loop closes end-to-end with no TON code. The claim's force is *de-risking*: the rail is **not blocked** on TON code.
- **Collision:** **REFINE** — the floor is zero-platform-TON-code in principle and ships the loop, BUT the **deposit-watcher (P3) is the first automation, arriving near-immediately** because manual deposit-reading doesn't scale and is error-prone. Frame E2 as *"the floor unblocks the rail with no TON code; the deposit-watcher is the first, near-immediate automation"* — not "we never build the watcher." **D2 ✓ as de-risking; sharpened.**

### E3 — The custodial-key problem is float-bounding, not key-hardening · **SURVIVE** (enforced-sweep caveat)
- **Prosecution (FP-b, substance):** the blast-radius is the hot float — but is the float bounded? Un-withdrawn balances accumulate (Jumpers don't cash out immediately, and the two-phase-hold delays them), and concurrent funded tasks pile escrow. So the float can grow even at small per-task amounts — "the amounts are small" is not the same as "the float is small."
- **Defense:** at start-small AND low launch volume the float is genuinely small; a hot-cold split + an enforced float-limit (sweep excess to cold) caps it regardless of accumulation; MPC/contract-escrow graduates when it grows.
- **Collision:** **SURVIVE with a hard caveat** — float-bounding is the right frame, BUT it requires the float-limit to be **actively enforced** (a sweep-to-cold when the hot balance exceeds N), not a passive assumption that start-small keeps it small. The launch security posture is "an enforced hot-cap + sweep," not "amounts are small." **D1 ✓ with the enforced-sweep caveat.**

### E5 — The operator's own wallet app IS the launch hot-wallet · **REFINE** (trusted-founder bootstrap, time-boxed)
- **Prosecution (FP-d):** this means the operator personally holds ALL platform funds in their own wallet — they can abscond with everything, and "controls" (limits/approval) are meaningless when the operator IS the custodian (no system sits between them and the funds). This isn't "the leanest custody"; it's "no custody control at all."
- **Defense:** at start-small + low launch volume the at-risk amount is small, and the operator is presumably the founder at launch; it eliminates ALL platform key-management (the biggest security build) for the launch window.
- **Collision:** **REFINE** — E5 is valid ONLY as a **founder-operated, trusted-operator, start-small bootstrap**; it is NOT safe once the operator is hired/untrusted or the float grows. Frame it as the zero-key-management bootstrap with **explicit expiry triggers**: it holds while (operator = trusted founder) AND (float < N); the moment either fails, the platform-held key + controls (or MPC) must arrive. Not a durable custody model. **D1 caveat — the one genuinely contingent candidate.**

### E4 — Two-layer exactly-once send · **SURVIVE** (serial-wallet caveat)
- **Prosecution:** the seqno is per-WALLET (the wallet contract's nonce), so concurrent sends from the one hot-wallet must be serialized to assign seqnos in order — a single-wallet bottleneck. And the DB→seqno mapping must survive a crash between "DB says sent" and "chain confirms."
- **Defense:** serializing sends from one hot-wallet is fine at launch volume (and the operator-signs floor is serial by nature); a retry with the same seqno handles the crash case (the chain rejects the duplicate).
- **Collision:** **SURVIVE** — the two-layer model is correct (DB prevents issuing a dup; seqno prevents the chain accepting one). *Caveat:* sends from the one hot-wallet are **serial (seqno-ordered)** — a throughput ceiling the highload-wallet/batching graduation lifts; and the platform must classify failed-vs-pending before a retry. **D5 ✓.**

### E6 — The rail is a bidirectional adapter · **SURVIVE** (folds into E1)
- **Prosecution:** is "bidirectional" a real design change or just "an adapter with callbacks"?
- **Defense:** it captures that the rail has two interaction modes — the money concepts *call* send/resolve; the rail *pushes* deposit/confirm events — which shapes the interface (a Provider that emits + a Signer that's called) and prevents modeling the rail as a pure request/response library (which would miss the deposit-event push).
- **Collision:** **SURVIVE** — a real refinement of E1's interface, fold in. **D6 ✓.**

### E7 — USDT-on-TON reuses the same Signer/Provider on the same wallet · **SURVIVE** (jetton-work caveat)
- **Prosecution:** a jetton transfer differs from a native TON transfer (jetton wallets, forward-payloads, the jetton-master) — "reuses the same Signer/Provider" undersells the jetton-specific work.
- **Defense:** it reuses the same **key/address/custody** (one wallet holds TON + its jettons — the inherited one-address-covers-jettons); the send/watch gain jetton-awareness but not a new wallet/key. The custody (the hard, risky part) is unchanged.
- **Collision:** **SURVIVE with a caveat** — "light graduation" = same custody (one wallet/key/address) + jetton-aware I/O (jetton-wallet derivation, forward-payload comments), **not zero work**. **D6 ✓.**

### E8 — The graduation chain away from custody · **SURVIVE** (discontinuity caveat)
- **Prosecution:** is "away from custody" the trajectory, or wishful? Contract-escrow (non-custodial) is a major re-architecture — the money concepts assume custodial `escrow_hold` ledger rows; on-chain escrow changes funding/settlement fundamentally. The "chain" has a discontinuity, not a smooth slide.
- **Defense:** the early steps (operator-signs → auto-sign → MPC/multisig) are smooth custody-hardening; only the terminal step (contract-escrow) is a re-architecture — correctly flagged as a far, heavy, trust-model-change graduation (possibly a separate inquiry).
- **Collision:** **SURVIVE with the caveat** — the early chain (operator→auto→MPC) is smooth; **contract-escrow is a discontinuous re-architecture** (a different trust model that changes the money concepts), correctly far/heavy/separate. "Away from custody" is the direction; the last step is a leap, not a slide. **D6 ✓.**

### E9 — Gas-reserve + failed-send-retry · **SURVIVE** (folds into P2/P3)
- **Prosecution:** gas-exhaustion is a liveness risk (sends stall) the operator must monitor; and a retry assumes the original didn't land — the platform must distinguish failed from pending before retrying.
- **Defense:** the gas-reserve is a simple rule (keep N TON); the seqno makes retry safe (the chain rejects a duplicate); P3's confirm distinguishes failed/pending/completed.
- **Collision:** **SURVIVE (fold into P2/P3)** — the gas-reserve is an operational must; failed-send-retry is safe via seqno + P3's status, *provided the platform classifies pending-vs-failed before retrying*. **D1/D5 ✓.**

---

## Phase 3.5 — Assembly Check

The ACTIONABLE survivors compose into the **emergent architecture** (innovation's headline). Evaluated as its own candidate:

- **Prosecution:** the headline ("zero platform TON code at launch") rests on three launch-window assumptions — (a) the operator genuinely does all chain I/O (FP-a), (b) the operator is trusted (FP-d/E5), and (c) the float stays bounded (FP-b/E3). All three expire fast: volume breaks manual deposit-reading, a hired operator breaks trust, accumulation breaks the float. So the "lightest piece" is light only in a narrow founding window.
- **Defense:** **strip those and the CORE still stands** — a **Provider/Signer/Resolver adapter** beneath the ledger, owning chain-bytes not money decisions (parse-not-match), seqno+DB two-layer exactly-once send, one custodial wallet, USDT reusing the custody, the evolution hardening custody. That core is **grounded** (the canonical web3 shape + TON SDKs + the greenfield `coin_ticker`/`tx_ref` ledger) and the manual floor genuinely unblocks the loop end-to-end for the founding window. The launch-window assumptions are correctly the LAUNCH posture, with named graduation triggers.
- **Collision:** **SURVIVE — the convergent finding.** The critique's net is four sharpenings, not a kill: **(1)** the **deposit-watcher (P3) is the first near-immediate automation** (E2 is a de-risking claim, not "never build TON code"); **(2)** float-bounding requires an **enforced hot-cap + sweep**, not just small amounts (E3); **(3)** the **operator-as-launch-custodian (E5) is a trusted-founder bootstrap with explicit expiry triggers**, not a durable model; **(4)** the manual fallbacks carry **known failure classes** (exchange-stripped comment → operator-queue; paste typo → loss) inherited from the prior inquiries. The **"rail is lightest at launch, heaviest in automation"** insight survives as the convergent finding.

**Ranked survivors:**
1. **The grounded core** (a Provider/Signer/Resolver adapter; parse-not-match; seqno+DB two-layer send; one custodial wallet) — SURVIVE, **VALIDATED**, schema/SDK-grounded.
2. **E1 / E6** — SURVIVE (the adapter shape + its bidirectional interface).
3. **E3 / E4 / E9** — SURVIVE (float-bounding [enforced-sweep], two-layer send [serial], gas/retry).
4. **E7 / E8** — SURVIVE (USDT light-but-jetton-work; the graduation chain with a contract-escrow discontinuity).
5. **E2** — REFINE (the deposit-watcher is the first near-immediate automation).
6. **E5** — REFINE (trusted-founder bootstrap, time-boxed with expiry triggers — the one genuinely contingent candidate).

---

## Phase 4 — Coverage + Convergence

**Coverage map:** D1 (custody) — tested on E5 (operator-IS-the-custodian), E3 (float accumulation), E9 (gas) · D2 (ship/floor) — E2 (the watcher is near-immediate) · D3 (frame) — E1/E7, **external-anchor validated** (greenfield + the inherited seams) · D4 (boundary) — parse-not-match held across E1/E2 · D5 (send-integrity) — E4 · D6 (extensibility) — E1/E7/E8 · D7/D8 — the floor's feasibility/parsimony. All eight dimensions discriminated (2 REFINE + 7 SURVIVE-with-caveats; no rubber-stamp, no nitpick — the dead region was pre-eliminated by sensemaking).

**Convergence:** a **clean SURVIVE with no critical-dimension caveat exists** — the grounded adapter core (D3/D4 external-anchor validated, D5 the two-layer send). The landscape is stable (re-ranked, no new region; the float-accumulation curve is flagged unexplored, not fatal). The material movements are the **two REFINEs (E2 deposit-watcher-first, E5 operator-bootstrap-time-boxed)** + the two SURVIVE caveats (enforced-sweep, contract-escrow-discontinuity). → **TERMINATE with ranked survivors.**

**Signal: TERMINATE.** The architecture survives; the critique's value-add is the four corrections CONCLUDE must carry: **(1)** the deposit-watcher (P3) is the first near-immediate automation (the floor de-risks but doesn't defer the watcher long); **(2)** an enforced hot-cap + sweep is the launch security posture (not "amounts are small"); **(3)** the operator-as-launch-custodian is a trusted-founder bootstrap with explicit expiry triggers (operator-not-founder OR float>N); **(4)** the manual fallbacks inherit known failure classes (exchange-stripped comment → operator-queue; paste typo → loss). Open flags: the **TON API/SDK choice**; the **@wallet + TON-Connect validations** (off the critical path); the **MPC/multisig + contract-escrow graduation triggers**; the **float-accumulation curve** (sets the sweep cadence).

---

## Convergence Telemetry

- **Dimension coverage:** 8 dimensions, all discriminating. Project-specific risk axis present (D1 custody-safety, the dominant axis). Frame-premise dimension present (D1/D2 carry FP-a/b/c/d). Substance + external-anchor criteria stated (D1/D3) and probed (E5 against operator-diversion; E3 against float-accumulation; E1/E7 against the greenfield schema + the inherited seams).
- **Adversarial strength: STRONG.** Prosecution landed real hits — the **E5 operator-IS-the-custodian-no-control** catch (a candidate the innovation marked ACTIONABLE-adjacent, REFINED here to a time-boxed bootstrap), the **E3 float-can-accumulate** catch (small amounts ≠ small float), and the **E2 deposit-watcher-is-near-immediate** catch are advocate-would-pause objections, not nitpicks. Defense saved the grounded core honestly.
- **Landscape stability: STABLE** (re-ranked, no new region; the dead region was pre-eliminated upstream).
- **Clean SURVIVE exists: YES** — the grounded adapter core (schema/SDK-validated, parse-not-match, two-layer send).
- **Mechanism-independence:** the **core is VALIDATED** (cites the greenfield codebase + `coin_ticker`/`tx_ref` + the three inherited money-finding seams + the canonical web3 Provider/Signer shape); the **external APIs (@wallet, TON-Connect, the TON SDK) are quarantined but OFF the critical path** — the manual floor is the floor, so the convergence does not rest on them.
- **Failure modes observed:** none uncaught. Actively guarded: #1 Wrong-Dimensions (validated D-set against the 9 sensemaking perspectives) · #2 Rubber-Stamping (2 REFINE + the E3/E5 hits) · #3 Nitpicking (no purpose-fulfilling candidate killed; severity-weighted) · #4/#8 Dimension/Axis-Absence (D1 custody + the FP-d frame-premise added the custody + operator-trust axes the default six omit) · #5 False-Convergence (a clean validated SURVIVE backs the terminate) · #9 External-Grounding-Absence (the greenfield + schema external-anchor fired; the external APIs are explicitly scoped off the critical path).

**Output: PROCEED** — TERMINATE with the grounded-core architecture (a Provider/Signer/Resolver adapter whose launch form is a ledger + an operator runbook) as the ranked survivor; CONCLUDE carries the four corrections (deposit-watcher-first; enforced-cap+sweep; operator-bootstrap-time-boxed; the manual fallbacks' inherited failure classes) + the open flags. Next: Routelister (the exhaust step).
