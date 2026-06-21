# Sensemaking — Admin Dashboard (meaning layer)

## User Input

> Consume `surfacing.md` (7 regions + 4 frontier flags). MEANING-LAYER only. Build the stable model of what the Crowdjump admin dashboard IS through SV1→SV6. Center on: F-1 the COHERENCE axis (unified operator-role vs capability-bag); the OPERATOR-ROLE meaning (human = not-yet-built automation); F-2 the three money meaning-gaps (G1 approve-payments⟂auto-settle, G2 refund⟂no-dispute/no-clawback, G3 system-wallet⟂no-platform-account); F-3 scaffold-vs-permanent + basis⟂authority. SHOULD-BE = coherent essence + operator-role + coherence position + SEE/ACT duality resolved + meaning-level taxonomy + a position per money-gap. SHOULDN'T-BE = god-mode bypass of exactly-once/conservation; clawback that breaks the ledger; CRUD-with-no-trust-center; SEE/ACT conflated with no spine. PRESERVE genuine user-decisions (G1 wiring, G2 clawback semantics, G3 wallet-as-entity, E1 lifespan).

---

## SV1 — Baseline Understanding

The admin dashboard is the screen where the operator does the manual work (approve proof videos, extract attributes, approve payments), sees the users/money/disputes/system-health, and gives money back on disputes — a control panel for running Crowdjump by hand until it's big enough to automate. First impression: a bundle of admin views + actions.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- C-1 · MEANING-LAYER ONLY — no schema/endpoints/UI/workflow; the output is what the dashboard IS and is FOR.
- C-2 · MUST PRESERVE the money-loop invariants just built — exactly-once (UNIQUE jump_id), conservation (Σ releases ≤ hold), append-only ledger (balances derived, never mutated). The dashboard cannot be allowed to break these.
- C-3 · BUILT ATOP existing operator concepts — `OPERATOR_USER_IDS`, the verdict trigger (`rule_jump`), the faucet (`grant_points`), R3 attribute-extraction (`verify_user`). The dashboard surfaces a role that already exists in scattered, headless form.
- C-4 · ABSENT in code — no dispute entity, no platform/system-wallet account, no payout clawback/reversal, no user-aggregate view, no admin/role identity distinct from the config list.

**Key Insights**
- K-1 · **The operator IS the not-yet-built automation.** Every manual action maps to a function the system will later own (proof-verdict→AI criterion; attribute-extraction→OCR/face; payment-release→auto-release; dispute→policy engine). The dashboard is *the manual implementation of the automation backlog*.
- K-2 · **SEE splits in two.** Some seeing is a *worklist* (see→act on a parked decision); some is *state-of-the-world* (oversight: is the system healthy/solvent?). These are different cognitive modes, not one "visibility."
- K-3 · **"Give back the money" is not an edit.** A COMPLETED payout cannot be un-paid by mutating history (that breaks append-only/conservation). Reversal can only be a NEW *compensating event*. This is a fundamentally new money-meaning, distinct from `close_out` (which refunds UNDRAWN hold — conservation-trivial).
- K-4 · **basis ⟂ authority** (inherited from proof-verdict-design). The dashboard is where AUTHORITY is exercised; the manual BASIS (the human eyeballing each proof) is separable from it. Automation replaces the basis; the authority-seat endures.
- K-5 · **"Multiple wallets" = separation of monies by role.** The system holds money in meaningfully-distinct pools — escrow (in-flight liability), revenue (earned commission), per-coin float (POINTS/TON/USDT). Collapsing them hides solvency (can the platform cover its liabilities?).

**Structural Points**
- S-1 · The candidate spine: the OPERATOR-ROLE (one actor) acting on ONE referent (the money loop).
- S-2 · Two faces: **Worklist** (parked decisions) + **State-of-the-World** (money/activity oversight).
- S-3 · Three operator authorities: **verify** (rule a proof), **release** (approve a payout), **reverse** (resolve a dispute).
- S-4 · Visibility is a *projection over the ledger* (derived), not a new datastore (follows from C-2/B1).

**Foundational Principles**
- P-1 · The dashboard is an AUTHORITY OVER the money loop, never an OVERRIDE OF it. Every operator money-act routes THROUGH a conservation-preserving ledger event.
- P-2 · The dashboard receives the operator-role; it does not invent it (it surfaces `OPERATOR_USER_IDS` + the gated endpoints).

**Meaning-Nodes**
- Operator Console · human-in-the-automation-gap · trust-engine · authority-seat · worklist-vs-state-of-world · conservation-preserving-reversal · separation-of-monies.

### SV2 — Anchor-Informed Understanding

The dashboard is not a bag of admin views — it is **the seat of one role**: the human who is the marketplace's trust-engine while the trust-automation doesn't exist. The "many things" the user listed are not independent; they're all either (a) decisions the system parks for that human, or (b) oversight of the same money loop the human guards. SV1's "control panel" sharpens into "the operator's console, unified by a single role."

*(Meta-inspection H4/H5: the coined nodes — "Operator Console", "worklist/state-of-world", "trust-engine" — are tested as load-bearing concepts in Phase 3. Motivating examples (the user's enumerated capabilities) are checked specific-vs-pattern in Phase 3.)*

---

## Phase 2 — Perspective Checking

- **Technical/Logical** → The dashboard can store nothing about money (balances are derived) and edit nothing in history (append-only). It is structurally a *read-projection + an authority layer* over the ledger. New anchor: the dashboard's power is bounded by the ledger's algebra — it can ADD events, never REWRITE.
- **Human/Operator** → The operator has two needs: an **inbox** ("what needs me right now?") and a **situation board** ("is the system OK?"). Confirms K-2 (worklist vs state-of-world) as a real cognitive split, not a taxonomy convenience.
- **Strategic/Long-term** → The worklist is a *spec-generator*: watching what the human decides by hand IS the requirements doc for the automation built at 250 (C5 learning-instrument folds in here, as a function of the worklist, not a separate essence). The oversight seat is permanent trust-&-safety.
- **Risk/Failure** → The catastrophic failure is **god-mode money movement** — a dashboard that "gives back money" or "approves a payment" by stepping outside the ledger invariants the money loop just earned. The hard case: a dispute reversal against a Jumper who already WITHDREW — there's no balance to claw; someone must eat the loss. New anchor: the loss-bearer is a forced decision the meaning must expose.
- **Resource/Feasibility** → Most SEE is derivable today (projections); most ACT exists (verdict, faucet, R3). The genuinely NEW concepts are: disputes, reversal, a payment-release gate, and named money-positions — i.e., exactly the flagged user-decisions. The meaning model's "new" surface is small and concentrated.
- **Definitional/Consistency** → "Operator" is already defined (`OPERATOR_USER_IDS`); the dashboard SURFACES it, doesn't redefine it — consistent. basis⟂authority is inherited from proof-verdict-design — consistent. No internal contradiction.
- **Phase/Calibration-State (required — the rule "manual till 250 tasks" is phase-dependent)** → The WORKLIST is phase-dependent (manual now → automated post-250); the OVERSIGHT + AUTHORITY-SEAT are phase-INDEPENDENT (always needed, more so with real money). So "250" calibrates the *basis* of worklist decisions, NOT the dashboard's existence. The dashboard is not uniformly a scaffold.

### SV3 — Multi-Perspective Understanding

Two reframings landed. (1) The dashboard is **bounded by the ledger's algebra** — an authority that ADDS conservation-preserving events, never an editor of history; "god-mode" is the defining anti-pattern. (2) The "scaffold vs permanent" question dissolves: the **worklist** is the scaffold (shrinks as automation lands), the **oversight + authority-seat** is permanent. The learning-instrument essence (C5) is absorbed as a *property of the worklist*, not a rival essence.

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 — COHERENCE (the spine): unified operator-role vs capability-bag

**Strongest counter-interpretation:** It's just a bag of independent admin views (users, disputes, wallets, proofs); forcing a single "operator-role" spine is over-design — admin panels are legitimately heterogeneous.

**Why the counter fails (structural):** The items are not independent — each is *either* a decision the system parks for the human *or* oversight of the same money loop the human guards. They share ONE referent (the money loop) and ONE actor (the operator). A bag-model has no explanation for WHY these specific items belong together (why disputes + proofs + wallets and not, say, marketing analytics); the operator-role model explains the membership exactly: an item belongs iff it is a trust/settlement/verification decision-or-oversight the human owns during cold-start. Membership-explanation is structural evidence for the unified model.

**Confidence:** HIGH.
**Resolution:** UNIFIED operator-role. Essence = **the Operator Console: the seat of the human trust-engine in the automation gap.** The four surfaced essence-emphases (control-room=do / T&S=protect / observability=see / money-authority=settle) are FACETS of this one role, not rival definitions.
**Now fixed:** the dashboard has a spine; items derive from the role.
**No longer allowed:** modeling the dashboard as generic CRUD-on-everything with no center.
**Now depends on this:** the whole taxonomy (worklist + state-of-world), the lifespan argument, the anti-god-mode principle.
**Model change:** SV1's "bundle" → "one role, two faces."

### Ambiguity 2 — the SEE/ACT duality

**Strongest counter-interpretation:** Observability is its own end (essence C3) — the operator just wants to SEE; actions are secondary.
**Why the counter fails (structural):** Even the pure-oversight views (wallet totals, busyness) exist to enable operator JUDGMENT — "is the system solvent/healthy → do I need to intervene?" Seeing feeds the role's decisions; it is not art-for-art's-sake. BUT the counter has partial merit: some seeing is genuine situational awareness with no immediate act.
**Confidence:** MEDIUM (the subordination is real but not total).
**Resolution:** SEE splits into **Worklist** (see→act: queues of parked decisions) and **State-of-the-World** (see-for-oversight: standing money/activity projections). Both are first-class faces of the role; oversight is NOT demoted to a mere input to immediate acts.
**Now fixed:** the meaning-level taxonomy is two-faced.
**No longer allowed:** a one-dimensional "it's a monitoring tool" OR "it's an action queue" reading.
**Now depends on this:** how each surfaced item is classified (queue vs projection).

### Ambiguity 3 — G1: "manually approve payments" (verdict-IS-payment vs a second release-gate)

**Strongest counter-interpretation:** The verdict IS the payment — `rule_jump(verified)` already settles; "approve payments" is just the user re-describing the same act in money-language. No second gate.
**Why the counter has structural merit AND where it fails:** It's true the engine currently auto-releases on verdict. BUT the user listed "approving task proof videos" and "approve payments" as TWO separate items — separate enumeration is structural evidence of two distinct acts. And the prior project decision (drop auto-release at launch → explicit-approve) independently points to a release-gate distinct from verification. So the MEANING is two authorities: **verification** (is the work done?) and **treasury/release** (pay now?). The counter fails as a *meaning* claim (the user clearly wants treasury control) even though the current *wiring* happens to fuse them.
**Confidence:** MEDIUM — the meaning (a distinct release authority) is clear; the WIRING (does the verdict auto-release, or wait for a separate release-approval?) is a genuine engine-behavior decision.
**Resolution:** The operator holds a **release authority** distinct from the verification authority — treasury control over WHEN money leaves (enabling hold-for-review, batching, fraud-pause). **FLAG (user decision):** whether the verdict auto-releases or release is a separate operator gate — this changes `settle_jump`'s trigger.
**Now fixed:** "approve payments" ≠ "approve proof" at the meaning layer; it's a treasury authority.
**No longer allowed:** silently equating verdict with release in the meaning model.
**Now depends on this:** the dispute meaning (a held-but-unreleased payout is trivially reversible; a released one is the hard G2 case).

### Ambiguity 4 — G2: "give back the money on dispute" (what reversal MEANS)

**Strongest counter-interpretation:** Just refund the Launcher — it's a simple operation.
**Why the counter fails (structural):** A COMPLETED payout to a Jumper cannot be "refunded" without either (a) a real platform account to absorb the loss, or (b) a clawback against the Jumper's balance — and if the Jumper already WITHDREW, (b) drives the balance negative (a debt — a money-meaning the ledger doesn't have). "Simple refund" hides the loss-bearer problem and the append-only constraint. The only conservation-preserving form is a NEW **compensating REVERSAL event** (debit one party, credit the Launcher), never a row-edit.
**Confidence:** HIGH on the meaning (reversal = compensating event, not edit; loss-bearer is forced); the loss-bearer CHOICE is the user's.
**Resolution:** A **dispute** is a first-class post-settlement reversal request; resolving it "in the Launcher's favor" = the operator issues a conservation-preserving **reversal** that makes the Launcher whole. **FLAG (user decisions):** (i) the loss-bearer — Jumper-clawback (risking negative balance / debt) vs platform-absorbs (needs G3's real account); (ii) the dispute lifecycle (who can open, on what window, against held vs released money).
**Now fixed:** "give back money" = ADD a compensating event; the dashboard NEVER edits/deletes ledger history.
**No longer allowed:** god-mode reversal that mutates rows or violates conservation (the headline anti-pattern).
**Now depends on this:** whether a real platform account is introduced (G3).

### Ambiguity 5 — G3: "system wallet(s)" (derived aggregate vs real entity; why plural)

**Strongest counter-interpretation:** A "system wallet" must be a real account holding money — a first-class entity.
**Why partial (structural):** For POINTS oversight, a "wallet" can be a NAMED DERIVED AGGREGATE — escrow pool = Σ(ESCROW_HOLD − draws); revenue = Σ(COMMISSION); liabilities = Σ(user balances) — no new entity, conservation-clean. A real account becomes necessary only (a) when real crypto arrives (an on-chain hot wallet holds actual coins that must reconcile against the ledger), or (b) if disputes are absorbed by the platform (G2-b needs an account to debit). So "real entity" is coin/feature-dependent, not universal.
**Confidence:** MEDIUM.
**Resolution:** A "system wallet" = **a named money-POSITION the operator must see**; plural = **separation of monies by ROLE** (escrow / revenue / per-coin float). In the POINTS/manual phase these are DERIVED projections; for crypto/platform-absorbed-disputes they become REAL accounts. **FLAG (user decision):** whether to introduce a first-class platform-account ENTITY now (enables G2-platform-absorption + future crypto reconciliation) or keep "wallets" as derived named aggregates until crypto lands.
**Now fixed:** "wallet" is a money-position-by-role; plurality is meaningful (solvency = liabilities vs revenue vs float).
**No longer allowed:** collapsing all system money into one number (hides solvency).

### Ambiguity 6 — E1/F-3: lifespan (scaffold vs permanent)

**Strongest counter-interpretation:** The whole dashboard is a throwaway cold-start scaffold — it's explicitly "till 250 tasks."
**Why the counter fails (structural):** "Till 250" modifies the manual BASIS ("things we DO manually"), not the dashboard's existence. Trust-&-safety oversight + the money-authority veto do not vanish when automation lands — automation reduces worklist VOLUME but the human veto + solvency-oversight remain (and matter MORE with real money). basis⟂authority: 250 retires the basis; the authority-seat endures.
**Confidence:** HIGH.
**Resolution:** The dashboard is **half-scaffold, half-permanent**: the WORKLIST shrinks toward zero as automation lands (~250 retires the manual basis of each decision); the STATE-OF-THE-WORLD oversight + the AUTHORITY-SEAT are PERMANENT. **FLAG (confirm):** the user may still intend a strictly-disposable ≤250 tool — resolved here toward enduring-authority; confirm.
**Now fixed:** the dashboard is not uniformly disposable.
**No longer allowed:** investing in (or discarding) the whole thing as one undifferentiated scaffold.

*(Load-bearing concept test: "Operator Console", "trust-engine", "worklist/state-of-world", "authority-seat" — tested against the project's own vocabulary: they restate the EXISTING `OPERATOR_USER_IDS` + gated-endpoint reality, not loop-coined neologisms; "operator" is the user's/codebase's word. Specific-vs-pattern: the enumerated capabilities (proofs/payments/users/disputes/wallets) are treated as EXEMPLARS of the operator-role pattern, per _branch.md Scope Check — the model accounts for the pattern, not just the listed cases.)*

### SV4 — Clarified Understanding

The dashboard is the **Operator Console** — one role, two faces (Worklist + State-of-the-World), three authorities (verify / release / reverse), all bounded by the ledger's algebra (add conservation-preserving events; never edit history). The money-gaps resolve at the meaning layer (G1 = a distinct treasury/release authority; G2 = a dispute as a compensating-reversal event; G3 = wallets as money-positions-by-role), each leaving a sharply-bounded user-decision (the wiring / the loss-bearer / the real-account question). Lifespan splits cleanly (worklist scaffold; oversight+authority permanent). No longer viable: the bag-of-views model, the god-mode-money model, the uniformly-disposable-scaffold model.

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed (locked meaning commitments):**
- **Essence:** the Operator Console — the seat of the human trust-engine in the automation gap.
- **Coherence:** unified operator-role (one spine); the four essence-emphases are facets.
- **Structure:** two faces — Worklist (parked decisions) + State-of-the-World (money/activity oversight).
- **Authorities:** three — verify · release · reverse — each a conservation-preserving ledger event.
- **Invariant principle:** authority-OVER-the-loop, never override; visibility = derived projection; reversal = compensating event, never an edit.
- **Lifespan:** worklist = phase-bound scaffold; oversight + authority-seat = permanent (basis⟂authority).

**Eliminated:** capability-bag/CRUD model · god-mode money model · observability-only model · action-queue-only model · uniformly-disposable-scaffold model · "give back money by editing the ledger."

**Remaining viable paths = the preserved user-decisions:**
- **D-G1 (release wiring):** verdict auto-releases vs payment-release is a separate operator gate.
- **D-G2 (dispute reversal):** loss-bearer (Jumper-clawback vs platform-absorbs) + dispute lifecycle.
- **D-G3 (wallet entity):** real platform-account entity now vs derived named aggregates until crypto.
- **D-E1 (lifespan intent):** confirm enduring-authority seat vs strictly-≤250 scaffold.

### SV5 — Constrained Understanding

The solution space is now: ONE essence (Operator Console) with a FIXED two-face / three-authority structure bounded by a FIXED invariant (conservation-preserving authority, never god-mode), and FOUR explicit open decisions (G1 wiring, G2 loss-bearer+lifecycle, G3 wallet-entity, E1 lifespan) that the meaning model deliberately leaves to the user rather than inventing.

---

## Phase 5 — Conceptual Stabilization

**Model-fit check (Accommodation trigger):** the model did NOT require patching across perspectives — each perspective either confirmed the spine or sharpened a face/boundary (Risk added the anti-god-mode principle + the loss-bearer; Phase/Calibration split the lifespan; Strategic absorbed the learning-instrument into the worklist). Convergent refinement, not misfit. Stable.

### SV6 — Stabilized Model

> **The Crowdjump admin dashboard IS the Operator Console — the single seat of the human who is the marketplace's trust-engine while its trust-automation isn't built yet.**

It has **one spine** (the operator-role) and **two faces**:
- **The Worklist** — the inbox of decisions the system *parks for the human* because the automation that will own them doesn't exist yet: proofs awaiting a verdict, attribute-proofs awaiting extraction, payments awaiting release, disputes awaiting resolution. Each worklist item is *a function on the automation backlog*; the worklist is simultaneously the operator's to-do list AND the spec-generator for what to automate at ~250.
- **The State-of-the-World** — oversight of the same money loop the operator guards: who the users are and what they've earned/done, how busy the system is, and the system's **money-positions** ("wallets") separated by role — escrow (in-flight liability) vs revenue (earned commission) vs per-coin float — so solvency is legible.

The operator wields **three authorities**, each a **conservation-preserving event routed THROUGH the money loop, never around it**:
- **Verify** — rule a submitted proof (the verdict that already exists).
- **Release** — approve a payout as a treasury act, meaning-distinct from verification (control over WHEN money leaves).
- **Reverse** — resolve a dispute by ADDING a compensating ledger event that makes the Launcher whole — never by editing history.

**The defining principle:** the dashboard is the **authority-seat OVER** the money loop, **not a god-mode override OF** it. It can never break exactly-once / conservation / append-only; "give back the money" means add a reversal event, not mutate a row. **Lifespan (basis⟂authority):** the Worklist is a scaffold that shrinks as automation lands (~250 retires the manual *basis* of each decision); the oversight + the authority-seat are **permanent**.

**Deliberately left open (genuine user-decisions, not invented here):**
- **G1 — release wiring:** does the verdict auto-release, or is payment-release a separate gate the operator pulls?
- **G2 — dispute reversal:** who bears the loss (Jumper-clawback, risking a negative/debt balance, vs platform-absorbs), and what is the dispute lifecycle?
- **G3 — wallet entity:** introduce a real platform-account entity now (enables platform-absorbed disputes + crypto reconciliation), or keep "wallets" as derived named aggregates until crypto?
- **E1 — lifespan intent:** confirm the enduring-authority-seat framing vs a strictly-≤250 disposable tool.

**How SV6 differs from SV1:** SV1 saw a *bundle of admin views + actions* ("a control panel"). SV6 sees **one role with two faces and three ledger-bounded authorities** — a structure that (a) explains WHY these specific items cohere (they're the trust/settlement/verification decisions+oversight the human owns), (b) names the catastrophic anti-pattern (god-mode money outside the invariants), (c) resolves the lifespan via basis⟂authority, and (d) converts the user's loose phrasing into three precise money-meaning-gaps with their genuine decisions surfaced rather than guessed.

---

## Saturation / Telemetry

- **Perspective saturation:** the last two perspectives (Definitional, Phase/Calibration) confirmed/sharpened rather than introducing new anchor TYPES → approaching saturation.
- **Ambiguity resolution ratio:** 6 ambiguities; all 6 resolved at the MEANING layer; 4 carry explicitly-flagged downstream OPEN decisions (the meaning is fixed; the implementation choice is the user's) — none silently dropped.
- **SV delta:** large (bundle-of-views → one-role/two-faces/three-authorities + anti-god-mode + basis⟂authority lifespan).
- **Anchor diversity:** anchors span all five types (constraints, insights, structural points, principles, meaning-nodes) and six perspectives.
- **Failure modes watched:** Status-quo bias (avoided — didn't force the dashboard to match the *current* auto-release wiring; flagged G1 as a real change); Premature stabilization (tested each load-bearing concept + the bag-model counter); Anchor dominance (the operator-role spine IS dominant — checked: removing it collapses the model, so it's load-bearing, but the two-faces/three-authorities/anti-god-mode provide independent structure, not mere supporting detail); Clean-resolution trap (each ambiguity stated + structurally defeated its counter); Perspective blindness (Risk perspective deliberately surfaced the uncomfortable clawback/loss-bearer case).

**Self-assessment: STABLE** — a coherent, low-ambiguity meaning-model with a clear spine, resolved SEE/ACT duality, a defended anti-pattern boundary, and four genuine user-decisions preserved (not invented). Ready for Decomposition.
