# Decomposition — Admin Dashboard (meaning layer)

## User Input

> Consume sensemaking.md + surfacing.md. MEANING-LAYER only — decompose the CONCEPTUAL STRUCTURE of the stabilized model (the Operator Console: one spine + two faces + three authorities, bounded by the anti-god-mode invariant, with a basis⟂authority lifespan). Produce coupling map / question-tree / interface map / dependency order. Surface the hidden coupling (authorities↔invariant; G2⟂G3; worklist↔automation-backlog/phase; G1⟂G2). Distinguish SETTLED meaning vs the OPEN user-decisions (G1/G2/G3/E1) and show WHERE each open sits + what it gates.

**Note on what is being decomposed:** the WHOLE here is a *meaning-model*, not a build. Pieces are **meaning-questions** ("what must the model commit about X?") with verification = "the meaning is fixed when…". No schema/endpoints/steps (out of scope per `_branch.md`).

---

## Step 1 — Coupling Topology (the coupling map)

**Elements of the meaning-model:** the SPINE (operator-role) · the INVARIANT (authority-over-never-override) · the WORKLIST face · the STATE-OF-THE-WORLD face · the three AUTHORITIES (verify/release/reverse) · the LIFESPAN split · and the four OPEN decisions (G1 release-wiring, G2 dispute loss-bearer+lifecycle, G3 wallet-entity, E1 lifespan-intent).

**Coupling readings (change-A→change-B?):**

| Pair | Strength | Why |
|---|---|---|
| INVARIANT → all 3 AUTHORITIES | **STRONG** | The invariant (every money-act = a conservation-preserving event) IS the shared bound on all three. Change it → all three authorities change. The invariant is the foundation *under* the authority-cluster. |
| SPINE → both FACES | **STRONG** | The faces are *defined as facets of the role*; remove the spine and the faces are an arbitrary bag. |
| SPINE → AUTHORITIES | **STRONG** | The authorities are *how the role acts*. |
| WORKLIST ↔ AUTHORITIES | **STRONG (adjacency)** | Each worklist item is resolved by exactly one authority (verify-proof↔verify, release-payment↔release, resolve-dispute↔reverse). Same decisions, two angles — *perception* (the inbox) vs *power* (the act). |
| WORKLIST → automation-backlog + PHASE | **STRONG** | Each item = a function automation will own; the worklist is phase-bound + the spec-generator. |
| STATE-OF-WORLD → ledger (derived projections) | **STRONG** | Oversight = projection over the append-only ledger. |
| STATE-OF-WORLD ↔ AUTHORITIES | **WEAK** (except the money-positions seam) | Oversight informs judgment but does not directly act — *except* the money-positions (wallets), which couple to reverse via G2/G3. |
| **G2 (reverse/loss-bearer) ⟂ G3 (wallet-entity)** | **STRONG — the key hidden coupling** | Platform-absorbed disputes REQUIRE a real platform-account entity. The dispute loss-bearer decision and the wallet-entity decision are NOT independent. |
| **G1 (release-wiring) ⟂ G2 (reverse difficulty)** | **MODERATE** | If release is a separate gate (held money), a dispute is a trivial close_out-style refund; if the verdict auto-releases, every dispute is the hard clawback case. G1 *gates the difficulty* of G2. |
| LIFESPAN → WORKLIST + (WORLD/AUTHORITIES) | **MODERATE** | The split *is* "worklist = scaffold; world+seat = permanent" — it reads the other pieces but adds the basis⟂authority commitment. |

**Clusters (peaks) & valleys (boundaries):**
- **Foundation peak:** SPINE + INVARIANT (two distinct foundations — one defines the role, one bounds its power).
- **Authority peak:** the three authorities, bound together by the INVARIANT.
- **Perception peaks:** WORKLIST (phase-bound, backlog-coupled) and STATE-OF-WORLD (phase-free, ledger-coupled) — two faces.
- **Derived peak:** LIFESPAN (reads the others).
- **Low-coupling valleys (clean cuts):** between WORKLIST and STATE-OF-WORLD (different temporal character + different coupling target); between the foundations and the faces.
- **Hidden cross-face bridge (NOT a clean cut):** the G2⟂G3 seam links the reverse-authority (in the Authority peak) to the money-positions (in State-of-World). This is the one place the two halves of the dashboard are entangled — by a money decision, not by a screen.

---

## Step 2 — Boundaries (top-down)

Six meaning-pieces, cut at the low-coupling valleys:

- **P1 · The Spine** (operator-role essence + coherence) — foundation.
- **P2 · The Invariant** (authority-over-never-override) — foundation.
- **P3 · The Worklist face** (parked decisions = automation backlog; phase-bound).
- **P4 · The State-of-the-World face** (oversight projections; phase-free; money-positions).
- **P5 · The Authorities** (verify / release / reverse) — bound by P2.
- **P6 · The Lifespan** (basis⟂authority split).

The four OPEN decisions are **decision-points located *within* pieces**, not pieces themselves (they are holes in otherwise-settled pieces): **G1 @ P5(release)**, **G2 @ P5(reverse)**, **G3 @ P4(money-positions)**, **E1 @ P6**.

---

## Step 3 — Validate Boundaries (bottom-up)

Irreducible atoms and where they land:
- "the operator is one role" → P1 ✓.
- "the operator may not edit the ledger" → P2 ✓ (distinct from P1: a *bound*, not the *identity*).
- "a pending proof," "a pending payout," "an open dispute" → P3 ✓ (and each maps to a P5 authority).
- "what the platform's money position is" → P4 ✓.
- "verify / release / reverse" → P5 ✓.
- "the worklist shrinks; the seat endures" → P6 ✓.

**Disagreement check:** Does any boundary split a tight atom? The WORKLIST↔AUTHORITIES cut is the one to watch — a worklist item and its resolving authority are nearly one concept. Validation: they answer DIFFERENT meaning-questions (P3: "what does it mean that decisions pile up for a human?" → backlog/phase/spec-gen; P5: "what does it mean that the human holds verify/release/reverse power?" → the invariant + the three distinct powers). Shared *referent*, distinct *concern* → the boundary is real (confidence: MEDIUM-HIGH; carried as an explicit interface I-3). All other boundaries: top-down & bottom-up agree → HIGH confidence.

---

## Step 4 — Question Tree (each piece as a meaning-question)

**P1 — The Spine.** *What single role makes the dashboard's parts cohere, and is it one role or a bag?*
- ✓ SETTLED: unified operator-role = "the human trust-engine in the automation gap."
- Verify: [ ] one essence stated; [ ] the 4 essence-emphases shown as facets, not rivals; [ ] a membership rule ("an item belongs iff it's a trust/settlement/verification decision-or-oversight the human owns") that explains inclusion AND exclusion.

**P2 — The Invariant.** *What bounds the operator's power over the money loop?*
- ✓ SETTLED: authority-OVER, never god-mode-override; every money-act = a conservation-preserving ledger event; never an edit/delete.
- Verify: [ ] the three money-loop invariants (exactly-once / conservation / append-only) named as inviolable; [ ] "give back money = ADD a compensating event" stated; [ ] god-mode named as THE anti-pattern.

**P3 — The Worklist face.** *What does it mean that the system parks decisions for the human?*
- ✓ SETTLED: the inbox of parked decisions = the automation backlog (each item a function automation will own); phase-bound; doubles as the spec-generator.
- Verify: [ ] worklist defined as queues-of-pending-human-decisions; [ ] each item tagged with the automation that will later own it; [ ] the "worklist = spec for what to build at ~250" meaning captured.

**P4 — The State-of-the-World face.** *What does the operator need to SEE for oversight (not immediate action)?*
- ✓ SETTLED (structure): oversight = derived projections over the ledger (user-aggregates, busyness, money-positions); phase-free.
- ◐ OPEN **G3** (money-positions): are "wallets" derived named aggregates or real entities? why plural?
- Verify: [ ] oversight defined as projection (no stored balances); [ ] "wallet = money-position-by-role" (escrow/revenue/float) with solvency as the point; [ ] G3 marked as a located user-decision.

**P5 — The Authorities.** *What may the operator DO, and how do the three powers differ?*
- ✓ SETTLED: three authorities — **verify** (rule a proof), **release** (treasury control over when money leaves), **reverse** (resolve a dispute via compensating event). All presuppose P2.
- ◐ OPEN **G1** (release): does the verdict auto-release, or is release a separate operator gate?
- ◐ OPEN **G2** (reverse): who bears the loss (Jumper-clawback vs platform-absorbs) + dispute lifecycle?
- Verify: [ ] three powers named + distinguished (verify≠release at the meaning level); [ ] each shown routing through P2; [ ] G1 and G2 marked as located user-decisions with what each gates.

**P6 — The Lifespan.** *What part of the dashboard is disposable and what is permanent?*
- ✓ SETTLED (principle): basis⟂authority — the WORKLIST basis is a scaffold (shrinks as automation lands); the OVERSIGHT + AUTHORITY-SEAT are permanent.
- ◐ OPEN **E1** (intent): confirm enduring-authority framing vs strictly-≤250 disposable tool; + the *determination*: what signal actually retires a worklist item's manual basis (is "250" real or a placeholder)?
- Verify: [ ] the scaffold-half vs permanent-half split stated; [ ] the basis-retirement signal named as a calibration the project does not yet have (250 = placeholder); [ ] E1 marked as a located user-decision.

---

## Step 5 — Interface Map (what flows between meaning-pieces)

| Interface | Source → Target | What flows | Dir |
|---|---|---|---|
| **I-1** | P1 Spine → P3, P4 | the membership rule (an item is a face-element iff it's a decision/oversight the role owns) | one-way |
| **I-2** | P2 Invariant → P5 Authorities | the bound (every act must be a conservation-preserving event) — the shared constraint that makes the three a cluster | one-way (foundation) |
| **I-3** | P3 Worklist ↔ P5 Authorities | the 1:1 map: each worklist item ↔ the authority that resolves it (perception ↔ power). *Assumption check:* P3 assumes every parked decision HAS a resolving authority; P5 assumes every authority answers a worklist item. Both hold for verify/release/reverse. | bidirectional |
| **I-4 (HIDDEN — flagged)** | P5 reverse (G2) ↔ P4 money-positions (G3) | the loss-bearer decision: "platform-absorbs" REQUIRES a real platform-account (G3). G2 and G3 cannot be decided independently. | bidirectional |
| **I-5** | P5 release (G1) → P5 reverse (G2) | release-wiring sets reversal difficulty (held money → trivial refund; released money → hard clawback). G1 gates G2. | one-way |
| **I-6** | P3 Worklist + P5 Authorities + P4 World → P6 Lifespan | which pieces are phase-bound (worklist basis) vs phase-free (oversight + seat) — the inputs to the basis⟂authority split | one-way |
| **I-7** | P2 Invariant → P5 reverse (G2) | the invariant CONSTRAINS the loss-bearer options: whatever G2 chooses, it must be a compensating event (a Jumper-clawback that drives a balance negative is a *new* money-meaning the invariant must sanction). | one-way |

**Assumptions-not-data check (hidden coupling hunt):**
- I-3's hidden assumption (every parked decision has an authority) is SATISFIED — but note "extract-attribute" is a worklist item whose "authority" (R3 write) is not a *money* authority; it's a verification-data authority. So P5's three *money/verdict* authorities don't cover attribute-extraction. **Located gap:** the worklist (P3) is wider than the three authorities (P5) — attribute-extraction is a fourth, non-money operator act. Carried as a completeness note, not a model break (it's an authority of a different kind: data-capture, not money-movement).
- I-4 is the decomposition's load-bearing hidden coupling: a "screen-level" reading would place wallets (P4) and disputes (P5) in separate, independent boxes; the meaning model shows they are bridged by the loss-bearer decision.

---

## Step 6 — Dependency Order

**Foundational → derived (meaning-commitment order):**

1. **P1 Spine + P2 Invariant** — the two foundations (parallel; everything presupposes them).
2. **P5 Authorities** — depends on P2 (bound) + P1 (acts of the role).
3. **P3 Worklist + P4 State-of-World** — depend on P1 (faces); P3 additionally depends on P5 (I-3 map); P4 mostly parallel to P5 except the G2/G3 seam.
4. **P6 Lifespan** — depends on P3 + P4 + P5 (reads what's scaffold vs permanent).

**Open-decision resolution order (within the above):**
- **G1 (release-wiring)** and **G3 (wallet-entity)** are the *upstream* opens — each gates G2 (G1 sets reversal difficulty via I-5; G3 enables the platform-absorbs option via I-4).
- **G2 (dispute loss-bearer + lifecycle)** is *downstream* — it cannot be settled until G1 and G3 are, because its feasible options depend on both.
- **E1 (lifespan intent)** is near-independent (resolves at P6; lightly coupled to whether the worklist's automation is funded).

So the natural decision-order is **G1, G3 → G2; E1 alongside.** No circular dependencies (I-4 is bidirectional in *coupling* but the *decision* flows G3→G2: decide whether a platform account exists, then decide who absorbs).

---

## Step 7 — Self-Evaluation

| Dimension | Verdict | Note |
|---|---|---|
| **Independence** | PASS | Each piece answers a distinct meaning-question; cross-piece needs are captured as I-1…I-7 (esp. the WORKLIST↔AUTHORITIES boundary made explicit as I-3). |
| **Completeness** | PASS (with one located note) | Spine + invariant + two faces + authorities + lifespan + the 4 located opens = the full SV6 model. Located note: attribute-extraction is a 4th, non-money operator act (data-capture authority) wider than the 3 money authorities — flagged, not dropped. |
| **Reassembly** | PASS | Pieces + interfaces reconstruct the Operator Console: a role (P1) bounded by an invariant (P2), perceiving via two faces (P3/P4), acting via three authorities (P5), with a split lifespan (P6). |
| **Determination-mechanism check** | PASS | The one runtime/phase determination — "when does a worklist item's manual basis retire?" — is NOT presupposed silently; it is carried explicitly as a sub-question in P6 (the "250" is named a placeholder calibration the project lacks). |
| **Balance** | PASS | Complexity concentrates as expected in P5 (the authorities + 2 of the 4 opens) and at the I-4 seam — but that is the *real* locus of difficulty (the money decisions), correctly surfaced rather than hidden, so it is not imbalance-by-artifact. |
| **Interface clarity** | PASS | 7 interfaces explicit; the two load-bearing hidden couplings (I-4 G2⟂G3, I-5 G1→G2) named. |
| **Confidence** | HIGH (5/6 boundaries) · MEDIUM-HIGH (the P3↔P5 boundary, carried as I-3) | |

**Self-assessment: PASS (minimum 3 + full 7 run).** The decomposition cleanly separates the SETTLED meaning (P1/P2 foundations, the two faces, the three authorities, the lifespan principle) from the OPEN user-decisions, and — critically — shows the opens are **not independent**: G1 and G3 gate G2 (I-4, I-5), so the user's four decisions resolve in the order G1+G3 → G2, with E1 alongside. The hidden cross-face coupling (disputes↔wallets) is the decomposition's headline finding.
