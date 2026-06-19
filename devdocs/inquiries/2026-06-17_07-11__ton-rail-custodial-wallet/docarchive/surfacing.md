# Surfacing — The TON Rail (Custodial Hot-Wallet)

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_07-11__ton-rail-custodial-wallet/_branch.md`

Purpose (from `_branch.md` Goal): surface the design elements of **the TON rail** (the chain-I/O substrate beneath the money ledger) across custodial-wallet/key-custody / send-primitive / confirm-watch-primitive / deposit-comment-reconciliation / pay-to-username / rail-abstraction-multi-rail / security-edges / anchors / TON-substrate, within the settled **custodial · `off|points|real_crypto` · single-rail-per-task · TON-first · two-phase-hold** frame; serving **security / ship-readiness / de-risk-the-external-dependency / future-proofing**.

## Mode + Entry

- **Mode:** `possibility` (candidate design elements; grounded in the codebase + the three money findings + TON facts). **Entry:** `signal-first`. **Territory:** `abstract-bounded` (the rail/chain-I/O concept + the TON substrate + the inherited quarantines + project anchors). Boundary-discovery **skipped**.
- **Relevance key:** `core` = load-bearing for the design spec · `sub` = a sub-piece · `side` = adjacent/deferrable · `umbrella` = a cross-cutting pivot.

---

## Traversal Trace

| # | Region | Item id | Relevance | Conf | Step note |
|---|---|---|---|---|---|
| 1 | R1 wallet/key | `W-HOT-WALLET` (a single platform custodial hot-wallet holding all escrow + balances) | core | HIGH | the rail's center; the security concentration point |
| 2 | R1 wallet/key | `W-KEY-MODEL` (the signing key: single-key vs HD-derived vs MPC vs multisig) | umbrella | HIGH | **the load-bearing security decision** — the whole loop's funds sit behind it |
| 3 | R1 wallet/key | `W-HOT-COLD-SPLIT` (hot-wallet for operations + cold storage for the float above a threshold) | core | HIGH | limits blast-radius of a hot-key compromise |
| 4 | R1 wallet/key | `W-SIGN-CUSTODY` (operator-signs at launch → platform auto-signs at graduation) | core | HIGH | who holds the signing action; ties to settlement's operator→auto |
| 5 | R1 wallet/key | `W-FLOAT-LIMIT` (cap the hot-wallet balance; sweep excess to cold) | sub | MED | the operational form of hot-cold-split |
| 6 | R1 wallet/key | `W-KEY-ROTATION` (rotate / recover the signing key) | side | LOW | operational hygiene; defer |
| 7 | R2 send | `SP-SIGN-SEND` (build + sign + broadcast a TON transfer) | core | HIGH | the outbound primitive |
| 8 | R2 send | `SP-SEQNO` (seqno-based ordering / replay-protection — the wallet contract's nonce) | core | HIGH | exactly-once on-chain; prevents double-send |
| 9 | R2 send | `SP-UNIFIED-OUTBOUND` (ONE send primitive serves the refund-send [settlement] + the withdrawal-send [wallet-linkage]) | core | HIGH | **the inherited send-seam unification** — one key-touching path to secure |
| 10 | R2 send | `SP-GAS` (TON gas/fees; who pays; deduct from the send vs the platform absorbs) | sub | MED | small per-tx cost; the hot-wallet needs a gas balance |
| 11 | R2 send | `SP-BATCH` (batched sends — a TON highload wallet for many payouts) | side | LOW | a volume graduation; defer |
| 12 | R3 confirm/watch | `CW-WATCH-INBOUND` (poll/subscribe the hot-wallet's incoming txs → deposit events) | core | HIGH | the receive feed funding consumes |
| 13 | R3 confirm/watch | `CW-FINALITY` (confirm finality — a masterchain block — not mempool-seen) | core | HIGH | money-integrity; the funding gate's "finalized" |
| 14 | R3 confirm/watch | `CW-CONFIRM-OUTBOUND` (confirm a send landed; `Payment.status` pending→completed→failed) | core | HIGH | the settle-failed / withdrawal-failed handle |
| 15 | R3 confirm/watch | `CW-IDEMPOTENT-TX` (process each tx-hash once) | core | HIGH | no double-credit / double-process |
| 16 | R3 confirm/watch | `CW-API-CHOICE` (which TON access: toncenter / TON API / lite-server / a TON SDK) | core | MED | the concrete dependency; affects reliability + self-hosting |
| 17 | R4 reconciliation | `DC-NATIVE-COMMENT` (read the native-TON transfer text comment → the task id) | core | HIGH | the funding deposit-matching substrate |
| 18 | R4 reconciliation | `DC-JETTON-COMMENT` (USDT-on-TON jetton transfer forward-payload comment — detected differently) | sub | MED | the USDT graduation's watch path |
| 19 | R4 reconciliation | `DC-EMIT-EVENT` (emit a deposit event `{sender, amount, comment, tx-hash, rail}`) | core | HIGH | the rail→funding interface |
| 20 | R4 reconciliation | `DC-PARSE-NOT-MATCH` (the rail PARSES the comment + emits; the which-task MATCHING is funding's) | core | HIGH | **boundary clarity** — the rail provides bytes, funding decides ownership |
| 21 | R5 pay-username | `PU-USERNAME-RESOLVE` (resolve a Telegram @username → a TON address) | umbrella | HIGH | **the pay-to-username crux** = the wallet-linkage @wallet quarantine |
| 22 | R5 pay-username | `PU-TELEGRAM-WALLET` (the in-Telegram custodial "@wallet" — pay by @username natively) | core | HIGH | the likely @username mechanism; an external dependency to validate |
| 23 | R5 pay-username | `PU-TON-CONNECT` (TON Connect — the wallet-connection protocol; the funding-request + the linked address + the proof) | core | HIGH | resolves funding's TON-Connect quarantine too |
| 24 | R5 pay-username | `PU-PASTE-FALLBACK` (the paste-a-TON-address fallback when @username can't resolve) | sub | HIGH | the un-quarantined floor (inherited from wallet-linkage) |
| 25 | R6 abstraction | `RA-INTERFACE` (the rail INTERFACE: receive-feed · confirm · send · resolve-address — that funding/settlement/withdrawal call) | umbrella | HIGH | **the rail-abstraction axis** — one interface, TON the first implementation |
| 26 | R6 abstraction | `RA-REGISTRY` (a multi-rail registry; single-rail-per-task pins one rail per task) | core | HIGH | how USDT/contract-escrow plug in without re-architecting |
| 27 | R6 abstraction | `RA-USDT-JETTON` (USDT-on-TON = a jetton on the SAME wallet/address — the stable-value graduation) | core | MED | the first graduation; reuses the TON wallet |
| 28 | R6 abstraction | `RA-ONE-ADDRESS` (one TON address covers TON + USDT-on-TON jettons — inherited) | core | HIGH | the multi-rail reuses the one custodial wallet (wallet-linkage commitment) |
| 29 | R6 abstraction | `RA-CONTRACT-ESCROW` (on-chain smart-contract escrow — the liability/volume graduation; replaces the custodial hold) | sub | LOW | the far graduation; a different trust model (non-custodial) |
| 30 | R7 security | `SE-KEY-COMPROMISE` (a hot-key compromise = total loss — the rail's defining risk) | core | HIGH | why W-KEY-MODEL + hot-cold-split + float-limit matter |
| 31 | R7 security | `SE-OPERATOR-DIVERSION` (operator-signs → an operator could divert funds; limits / multisig / approval) | core | MED | the custody-of-signing risk at launch |
| 32 | R7 security | `SE-GAS-EXHAUSTION` (the hot-wallet runs out of gas → sends stall) | sub | MED | an operational liveness edge |
| 33 | R8 anchor | `A-PAYMENT-LEDGER` (`Payment.coin_ticker` + `tx_ref` — the rail writes tx_ref, reads coin_ticker) | core | HIGH | the ledger fields the rail binds to (verified earlier: coin_ticker default USDT, tx_ref nullable) |
| 34 | R8 anchor | `A-NO-WALLET-MODEL` (no wallet/key/rail code exists yet — greenfield) | core | MED | **verify** in sensemaking; the rail is built from scratch |
| 35 | R8 anchor | `A-THREE-QUARANTINES` (the three deferred external deps the rail resolves: TON-Connect-funding · outbound-send-seam · @username-resolution) | umbrella | HIGH | **this inquiry's reason to exist** — the rail is where they come home |
| 36 | R9 TON | `T-WALLET-CONTRACT` (the hot-wallet IS a TON smart-contract — wallet v4/v5; seqno lives there) | sub | MED | why SP-SEQNO + the contract choice matter |
| 37 | R9 TON | `T-COMMENT+JETTON` (TON's native text comment + the jetton token standard — the substrate for DC-* + RA-USDT) | core | HIGH | why TON-native comment-matching + USDT-on-TON-as-a-jetton are viable |

---

## State Summary

- **Territory echo:** the TON rail (chain-I/O) — the custodial hot-wallet + key custody, the send primitive, the confirm/watch primitive, the deposit-comment reconciliation, the pay-to-username resolution, the rail abstraction + multi-rail graduations, the security edges, the anchors, the TON substrate; within the settled frame.
- **Purpose echo:** a deep rail design spec serving security / ship-readiness / de-risk-the-external-dependency / future-proofing.

**Coverage map (per region · aggregate relevance):**
- R1 wallet/key — confirmed · core + umbrella (**the key-model is the load-bearing security decision**)
- R2 send — confirmed · core (the unified outbound seam + seqno)
- R3 confirm/watch — confirmed · core (the receive feed + finality + outbound confirm + idempotency)
- R4 reconciliation — confirmed · core (parse-not-match boundary clarity)
- R5 pay-username — confirmed · core + umbrella (**the @username = @wallet quarantine**)
- R6 abstraction — confirmed · core + umbrella (**the rail-interface axis + the multi-rail registry**)
- R7 security — confirmed · core (key-compromise + operator-diversion)
- R8 anchors — confirmed · core + umbrella (the ledger fields + **the three quarantines**)
- R9 TON — confirmed · core (comment + jetton) + sub (wallet-contract)

**Confirmed out-of-scope (relevant-but-bounded-out):** the money-accounting layer (the ledger/escrow/balance/two-phase-hold/gates); the reconciliation/release LOGIC (which-task-owns-a-deposit, the funded-gate, the release-gate — those CALL the rail); re-deciding the settlement-backend / launch-stance / single-rail-per-task.

**Concept-names list:** 37 items — 6 wallet/key, 5 send, 5 confirm/watch, 4 reconciliation, 4 pay-username, 6 abstraction, 3 security, 3 anchors, 2 TON (one merged).

**Recency distribution:** all 37 are possibility-mode design elements / platform facts → `{source: none, value: null}`. `{all-regions: {no-mtime-count: 37, total-items: 37}}`.

**Frontier flags (the design pivots for sensemaking):**
- **The key-custody model** (`W-KEY-MODEL` + hot-cold-split + operator-signs) — the load-bearing security decision; all escrow + balances sit behind it; what's safe enough for public real-money at start-small?
- **The rail-abstraction axis** (`RA-INTERFACE` + `RA-REGISTRY`) — is the deliverable the concrete TON rail or the rail INTERFACE that funding/settlement/withdrawal call and that USDT-on-TON + contract-escrow graduate into (TON the first implementation)?
- **The three quarantines come home** (`A-THREE-QUARANTINES`: `PU-TON-CONNECT` for funding, `SP-UNIFIED-OUTBOUND` for settlement/withdrawal, `PU-USERNAME-RESOLVE`/`PU-TELEGRAM-WALLET` for withdrawal) — does the rail RESOLVE each or re-defer it, and what fallback (`PU-PASTE-FALLBACK`, `DC-NATIVE-COMMENT`) does each carry?
- **The unified send seam** (`SP-SIGN-SEND` + `SP-SEQNO` + `SP-UNIFIED-OUTBOUND`) — one signing path for refund + withdrawal; the single place the custodial key is touched + must be secured.
- **The parse-not-match boundary** (`DC-PARSE-NOT-MATCH`) — the rail provides bytes (the comment, the deposit event); funding decides task-ownership; settlement/withdrawal decide release. The rail owns no money decisions.
- **The one-address multi-rail** (`RA-ONE-ADDRESS` + `RA-USDT-JETTON`) — USDT-on-TON is a jetton on the same custodial wallet, so the multi-rail graduation reuses the one address/key (inherited from wallet-linkage).

**Workspace-populated status:** `{populated: true, populated-at: 2026-06-17_07-1x, extent: 37 design elements across 9 regions, all tagged}`.

---

## Telemetry

- Mode: `possibility` · entry: `signal-first` · sub-phase fired: no
- Cycles: 9 (one per region) · items enumerated: 37 · tagged — core 23, sub 7, side 3, umbrella 4
- Convergence: territory swept at design-element granularity; no item filtered at uncertain-relevance; rejections: none at HIGH-confidence
- Workspace-overload trigger: not fired
- Failure modes checked: Missed-relevance · Surfaced-irrelevance · Over-coverage · Territory-mis-binding · Workspace-overload · Artifact-under-specification · Workspace-artifact-desync · Recency-Equates-Idleness · Recency-Bias-Filter — none fired
- `items_with_mtime`: 0 · `items_without_mtime`: 37
- **Self-assessment verdict: PROCEED**

## Frontier (open for downstream)

- The **key-custody model** (`W-KEY-MODEL` + hot-cold-split + float-limit + operator-signs) — the load-bearing security decision for a custodial public-real-money rail at start-small.
- The **rail-abstraction axis** (concrete-TON vs the rail-interface that accommodates the USDT-on-TON + contract-escrow graduations) + the **multi-rail registry** (single-rail-per-task; one-address-covers-jettons).
- **The three quarantines resolved-or-re-deferred** (TON-Connect-funding · the unified outbound-send seam · the @username/@wallet resolution) — each with its fallback (comment / paste).
- The **unified send seam** (one signing path for refund + withdrawal; the custodial-key touch-point).
- The **parse-not-match boundary** (the rail owns chain-bytes, not money decisions) — keeps the rail a clean substrate beneath the money concepts.
- The **TON substrate viability** (native comment, jettons for USDT-on-TON, seqno, finality, the wallet-contract) — why the TON-first / comment-matching / one-address choices hold.
