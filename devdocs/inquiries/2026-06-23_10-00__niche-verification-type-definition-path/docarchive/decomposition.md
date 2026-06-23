# Decomposition — niche verification-type definition path

## User Input

territory: `_branch.md` + CONSUME `sensemaking.md` (SV6 + 5 load-bearing claims + Inherited-Commitments re-test) + `surfacing.md` (49 facets / 8 flags). STRUCTURAL + PROCESS — decompose the CONCEPTUAL STRUCTURE of the stabilized niche-verification definition path into coherent PIECES (coupling map + question-tree with verification criteria + interface map + dependency order). INVESTIGATE-FRONTIER (determine-the-shape, NOT build): the pieces are the conceptual components + their dependency order + the open decisions, mapped so that IF the trigger fires the build-sequence is laid out. Distinguish SETTLED structure from OPEN flags; do NOT collapse the open choices. (Whole + candidate pieces + hidden coupling + interfaces + settled-vs-open supplied in full.)

**The whole, in one paragraph (the Step-1 prerequisite — from SV6):** The niche verification-type definition path is a diagnosed seam, not a missing screen. The operator extraction-write is already KIND-agnostic (`verify_user` + `basic_identity`'s keyless attestation), so the wall a niche hits is the *launcher's* matching side (`KNOWN_FIELDS`/`_FIELD_VERIFICATION`/`parse_filters` + the deferred `advanced_filters`). The clean niche is a credential (presence/boolean — the three examples), whose precedent already ships as `basic_identity` and whose task-side is a presence JOIN; the value-niche is the harder, rarer case. The data and code halves are already out of sync (orphans both directions), so any generalization must pick a source-of-truth. And there is no demand referent yet (pre-launch / no real proofs), so the whole thing is trigger-gated graduation over a hand-seed do-nothing baseline.

---

## Step 1 — Coupling Map (coupling topology)

Nine candidate elements; change-propagation analyzed pairwise. Coupling rendered as the dominant structure (4 clusters + 4 boundaries).

```
                         ┌─────────────────────────  FRAME (cross-cutting deciders)  ──────────────────────────┐
                         │   PC-WHETHER-WHEN (outer gate)      PC-KIND-MODEL (root classifier)      PC-SOT-DECISION │
                         │   trigger? else do-nothing          presence|value|fact|estimate          data | code   │
                         └─────────┬──────────────────────────────────┬───────────────────────────────────┬───────┘
                          (trigger bool)                        (KIND tag, thin)                   (SoT choice, wraps thread)
                                   │                                   │                                    │
              ┌────────────────────┴───────────────┐         routes thin/thick                            wraps
              ▼                                     ▼                  │                                    ▼
   ┌──  DEFINITION (the data)  ──┐        ┌── GRANT (reuse) ──┐        │                        ┌──────  WALL (the work)  ──────┐
   │ PC-GRAIN-DECISION           │        │ PC-EXTRACTION-     │       │                        │ PC-TASK-SIDE  ⇄  PC-MATCHING- │
   │ PC-WHO-MINT (gated)         │──vid──▶│  GRANT            │──UserVerification row──────────▶│  (express)        THREAD       │
   │ PC-CREDENTIAL-VERIFICATION  │        │ (keyless attest;  │   "does user hold it?"          │  require-by-vid   (evaluate:   │
   │  (define-as-data)           │        │  ~zero new code)  │                                 │                   JOIN|field)  │
   └─────────────────────────────┘        └───────────────────┘                                 └───────────────────────────────┘
                                                                                                  ▲ strong coupling (requirement-
                                                                                                    format contract) = one cluster
```

**Coupling gradients found:**
- **PC-KIND-MODEL → everything (STRONG fan-out, THIN interface):** the KIND tag routes a niche down the THIN sub-tree (credential) or the THICK sub-tree (value). High fan-out, but the output is a single tag — a clean boundary. The load-bearing ROOT.
- **PC-WHETHER-WHEN → all build pieces (STRONG fan-out, THIN interface):** the trigger boolean gates whether ANY build piece fires. Outermost wrapper; thin interface.
- **PC-SOT-DECISION ⊃ PC-MATCHING-THREAD (STRONG, wrapping):** the SoT choice determines whether the thread is a one-time data-driven refactor or a per-niche code edit forever. SoT WRAPS the thread.
- **PC-TASK-SIDE ⇄ PC-MATCHING-THREAD (STRONG, bidirectional):** the requirement EXPRESSION and its EVALUATION share a format contract — they form ONE cluster (the WALL). Cut between them only at the contract (the verification-id list in `Task.filters`).
- **PC-CREDENTIAL-VERIFICATION → PC-EXTRACTION-GRANT / PC-TASK-SIDE (MODERATE):** the verification-id is the contract both consume.
- **PC-GRAIN-DECISION / PC-WHO-MINT → PC-CREDENTIAL-VERIFICATION (MODERATE):** the grain shapes what's defined; the authority gates who defines it.
- **PC-EXTRACTION-GRANT (WEAK / reuse):** stands alone — the asymmetry's free piece; consumes the verification-id, produces a held `UserVerification`, reuses `verify_user`. Near-zero new coupling.

**Boundaries (low-coupling cuts):** FRAME│build (thin tags out) · DEFINITION│GRANT (verification-id) · GRANT│WALL (the `UserVerification` row) · DEFINITION│WALL (the verification-id). All four are thin, well-defined interfaces — clean cuts.

---

## Step 2 — Boundaries (top-down)

The four clusters are the natural pieces; the deciders (FRAME) are cross-cutting and separable from the build pieces because they emit thin tags. Candidate partition:

1. **FRAME** = {PC-WHETHER-WHEN, PC-KIND-MODEL, PC-SOT-DECISION} — three cross-cutting deciders (sequence / classify / architecture).
2. **DEFINITION** = {PC-GRAIN-DECISION, PC-WHO-MINT, PC-CREDENTIAL-VERIFICATION} — define-the-type-as-data, at what grain, by whom.
3. **GRANT** = {PC-EXTRACTION-GRANT} — reuse; confirm-it's-free.
4. **WALL** = {PC-TASK-SIDE, PC-MATCHING-THREAD} — express + evaluate the requirement (one cohesive cluster).

## Step 3 — Validate boundaries (bottom-up)

Irreducible atoms + which cluster they land in:
- a seed row (`ProofType`/`VerificationType`/`Requirement`) → DEFINITION ✓
- a `verify_user(..., identity_confirmed=True)`-style keyless grant → GRANT ✓
- a `Task.filters` requirement key (a verification-id) → WALL (express) ✓
- a matcher predicate (a `UserVerification` JOIN, or a `KNOWN_FIELDS`/`parse_filters` field) → WALL (evaluate) ✓
- a trigger observation (a real launcher request) → FRAME (WHETHER-WHEN) ✓
- a KIND classification rule (filterable? has-a-value?) → FRAME (KIND-MODEL) ✓
- a data-vs-code SoT choice → FRAME (SOT-DECISION) ✓

Agreement: top-down clusters and bottom-up atoms agree. **One flagged split-risk:** the WALL cluster's two atoms (express / evaluate) are tightly coupled — bottom-up confirms they should NOT be split into independent pieces (they share the format contract); they are one cluster with an internal contract, not two independent pieces. **Confidence:** HIGH for FRAME / DEFINITION / GRANT boundaries; HIGH that WALL is one cluster (not two).

---

## Step 4 — Question Tree (pieces as questions + verification criteria)

### FRAME (cross-cutting deciders)

**Q-WHEN — PC-WHETHER-WHEN (the outer gate).** "Has the trigger fired — a real non-demographic launcher requirement, or a deliberately-chosen launch vertical that needs one? If not, is the hand-seed do-nothing baseline the live answer?"
- [ ] the trigger is named + observable (first real launcher request / a chosen vertical)
- [ ] the pre-trigger path is documented = the founder hand-seeds a type per rare request (the do-nothing baseline)
- [ ] the minimal-now path is specified for when it fires (seed credential + keyless grant + require-by-vid)
- [ ] verification: NO build piece is started pre-trigger (the gate holds)
- *OPEN: none here — this piece is SETTLED as trigger-gated graduation.*

**Q-KIND — PC-KIND-MODEL (the root classifier + its determination mechanism).** "What KIND is this niche attribute, and HOW is that determined?"
- [ ] the KIND taxonomy is stated: credential-PRESENCE / demographic-VALUE / identity-FACT / biometric-ESTIMATE
- [ ] the determination RULE is explicit (independently-filterable? carries-a-value-or-pure-presence?) — not presupposed
- [ ] the rule routes: presence→THIN sub-tree, value→THICK sub-tree, fact→attribute-under-basic_identity, estimate→AI-frontier (out of scope)
- [ ] verification: credential-WITH-values (D4) is correctly routed to THICK (presence-grant + value-threading)
- *OPEN O-2: the value-niche / credential-with-values residual lives here (the routing must handle it).*

**Q-SOT — PC-SOT-DECISION (the architecture, cross-cutting; wraps MATCHING-THREAD).** "Is the source-of-truth the `*Type` data tables (data-drive) or the code (parameterize)?"
- [ ] the choice is stated
- [ ] data-driven → matching+threading READ the tables (no per-niche code edit; orphans cannot recur)
- [ ] parameterize → per-niche code edit (the orphan-drift persists — a stopgap)
- [ ] verification: NO third hand-synced list is introduced (the SoT is singular)
- *OPEN O-1 (mechanism pick: credential-KIND-minimal vs data-driven-now) + O-4 (the SoT pick data-vs-code) live here.*

### DEFINITION (the data)

**Q-GRAIN — PC-GRAIN-DECISION.** "Does this niche become its own VerificationType or an attribute under an existing verification?"
- [ ] independently-task-filterable → own VerificationType (e.g. `has_driver_licence`)
- [ ] record-fact (not independently filtered) → attribute under `basic_identity` (e.g. `nationality`)
- [ ] verification: the rule is applied per-case + stated for the niche at hand
- *OPEN O-5: the per-case grain judgment lives here.*

**Q-WHO — PC-WHO-MINT.** "Who mints a verification-type, and is the authority gated?"
- [ ] admin-mints (seed now / a types-UI at graduation)
- [ ] launcher REQUESTS, does not auto-create
- [ ] the mint-authority is gated (no launcher-junk / abuse / duplicate-type pollution)
- [ ] verification: the abuse/quality boundary is stated
- *OPEN O-3: the specific WHO / mint-UI lives here.*

**Q-CRED — PC-CREDENTIAL-VERIFICATION.** "How is the credential verification defined AS DATA?"
- [ ] a `'credential'`-category `ProofType` seeded (e.g. `marriage_certificate`)
- [ ] a `VerificationType` seeded (e.g. `is_married`, with tier/expiry)
- [ ] a `VerificationProofRequirement` linking proof→verification (is_mandatory / alternative_group)
- [ ] verification: it renders in the operator queue + the dashboard (the existing read-views pick it up)

### GRANT (reuse — the asymmetry's free piece)

**Q-GRANT — PC-EXTRACTION-GRANT.** "Does the operator grant reuse the keyless attestation (the `basic_identity` pattern), needing zero new extraction code?"
- [ ] the credential is granted via `verify_user`'s keyless/attestation path (`attribute_keys_for == []`)
- [ ] NO new editor key is required (the editor already renders the attestation case)
- [ ] the `UserVerification` flips + the proof is consumed + audited (existing behavior)
- [ ] verification: CONFIRMED as reuse — the asymmetry holds (extraction done; matching is the work)

### WALL (the work — one cluster, internal format contract)

**Q-TASK — PC-TASK-SIDE (express).** "How does a task EXPRESS a niche requirement?"
- [ ] credential → a verification-id requirement in `Task.filters` (require-by-verification-id)
- [ ] value → an `advanced_filter` (the deferred thick path)
- [ ] the expression FORMAT is consumable by the matcher (the shared contract)
- [ ] verification: the R6 `constrained_fields` bond learns the new verification (else the dashboard "required by tasks" stays blind)

**Q-THREAD — PC-MATCHING-THREAD (evaluate; wrapped by SOT-DECISION).** "What does the matcher learn to EVALUATE the requirement?"
- [ ] credential → a presence check over `UserVerification` (holds → match; not-holds → exclude)
- [ ] value → the new field threaded through `KNOWN_FIELDS` + `_FIELD_VERIFICATION` + `parse_filters` + `sql_predicate` + `constrained_fields`
- [ ] the SoT decision (Q-SOT) is applied (data-driven reads tables / parameterize edits code)
- [ ] verification: a user holding/not-holding is correctly matched/excluded by a real task filter

---

## Step 5 — Interface Map (what flows; + assumptions-not-data check)

| Source | Target | What flows | Direction | Type |
|---|---|---|---|---|
| PC-WHETHER-WHEN | all build pieces | the trigger boolean (fire / hold-at-baseline) | one-way | prerequisite/gate |
| PC-KIND-MODEL | all build pieces | the KIND tag (routes thin/thick) | one-way | decision |
| PC-SOT-DECISION | PC-MATCHING-THREAD | the SoT choice (read-tables / edit-code) | one-way | architecture constraint (wrapping) |
| PC-GRAIN-DECISION | PC-CREDENTIAL-VERIFICATION | own-verification vs attribute-under | one-way | decision |
| PC-WHO-MINT | PC-CREDENTIAL-VERIFICATION | the gated authority to define | one-way | prerequisite (authority) |
| PC-CREDENTIAL-VERIFICATION | PC-EXTRACTION-GRANT | the verification-id + its proof-requirement | one-way | data (the thing granted) |
| PC-CREDENTIAL-VERIFICATION | PC-TASK-SIDE | the verification-id (the thing required) | one-way | data |
| PC-EXTRACTION-GRANT | PC-MATCHING-THREAD | a held `UserVerification` row ("user holds it") | one-way | data (the match substrate) |
| PC-TASK-SIDE | PC-MATCHING-THREAD | the requirement FORMAT (verification-id list in `Task.filters`) | bidirectional | contract (the WALL's internal coupling) |
| PC-TASK-SIDE | R6 `constrained_fields` bond (existing) | the new verification (so the dashboard bond sees it) | one-way | data (existing-system coupling) |

**Assumptions-not-data check (hidden coupling):**
- **H-1 (format assumption):** PC-TASK-SIDE assumes PC-MATCHING-THREAD reads requirements in the SAME format it writes (require-by-verification-id). Captured as the bidirectional contract — must be fixed once, or the WALL breaks.
- **H-2 (determination assumption):** PC-MATCHING-THREAD assumes PC-SOT-DECISION is already made — it cannot be built without the SoT choice. Captured as the wrapping dependency (SOT before THREAD).
- **H-3 (keyless assumption):** PC-EXTRACTION-GRANT assumes the niche is keyless (presence). If the niche is credential-WITH-values (D4), this assumption breaks → PC-KIND-MODEL must route it to the THICK path. Captured in Q-KIND's determination rule (the determination-mechanism piece).
- **H-4 (existing-bond assumption):** the R6 `constrained_fields` dashboard bond assumes it knows all verifications; a new credential verification must be threaded into it or the "required by tasks" panel silently omits niche requirements. Captured as the PC-TASK-SIDE → R6-bond interface.

---

## Step 6 — Dependency Order (the build sequence, IF triggered)

```
TIER 0  PC-WHETHER-WHEN  ── trigger fired? ──NO──▶  STOP at the hand-seed do-nothing baseline (no further piece runs)
            │ YES
            ▼
TIER 0  PC-KIND-MODEL  ∥  PC-SOT-DECISION   (the two other deciders — independent of each other; both precede the build)
            │ (KIND tag)        │ (SoT choice — must precede THREAD)
            ▼                   │
TIER 1  PC-GRAIN-DECISION  ∥  PC-WHO-MINT    (independent; both feed DEFINITION)
            │                   │
            ▼                   ▼
TIER 2  PC-CREDENTIAL-VERIFICATION  (after GRAIN + WHO; emits the verification-id)
            │
            ▼
TIER 3  PC-EXTRACTION-GRANT  (reuse — ~free; emits a held UserVerification)
            │
            ▼
TIER 4  PC-TASK-SIDE  ⇄  PC-MATCHING-THREAD  (the WALL; THREAD also consumes SOT-DECISION; TASK-SIDE also wires the R6 bond)
            │
            ▼
TIER 5 (graduation / value-niches only)  the data-driven refactor  +  advanced_filters  +  PC-WHO-MINT's admin/launcher types-UI
```

- **Parallel:** KIND-MODEL ∥ SOT-DECISION (TIER 0); GRAIN ∥ WHO (TIER 1).
- **The THIN credential chain** (the minimal-now path): WHEN→KIND→GRAIN→CRED→GRANT→{TASK-SIDE require-by-vid + THREAD-as-JOIN}. Short, mostly reuse.
- **The THICK value chain** (graduation): adds SOT-DECISION's data-driven refactor + the `KNOWN_FIELDS`/`parse_filters` field-threading + `advanced_filters`.
- **No circular dependencies.** The one bidirectional edge (TASK-SIDE ⇄ THREAD) is resolved by fixing the format contract first (define the interface before building either side).

---

## Step 7 — Self-Evaluation (full, 7 dimensions — high-stakes frontier)

| Dimension | Check | Verdict |
|---|---|---|
| **Independence** | Each piece answerable via interfaces? | **PASS** — except TASK-SIDE/THREAD, which are deliberately ONE cluster (the WALL) sharing a format contract; not split (Step 3 confirmed). Honest, not a defect. |
| **Completeness** | Cover the whole? | **PASS** — the 5 SV6 claims map: asymmetry→GRANT(reuse)+WALL; credential-precedent→CRED+KIND; SoT→SOT-DECISION; trigger→WHETHER-WHEN; ladder→SOT/TASK/WHO/GRAIN. Biometric-ESTIMATE KIND explicitly out-of-scope (AI frontier), named not dropped. |
| **Reassembly** | Pieces + interfaces = whole? | **PASS** — frame decides → define → grant(free) → wall reconstructs the path. **Determination-mechanism check (refinement):** the KIND classification is a runtime/design determination, and PC-KIND-MODEL IS a piece addressing HOW it's made (Q-KIND's determination rule) — passes; no presupposed-determination gap. |
| **Tractability** | Each a single focused pass? | **PASS** with one note — PC-SOT-DECISION's *decision* is tractable, but its data-driven *refactor* (TIER 5) is a larger graduation project, correctly deferred behind the trigger, not part of the minimal-now pass. |
| **Interface clarity** | All cross-piece flows explicit? | **PASS** — the four hidden couplings (H-1 format, H-2 SoT-before-thread, H-3 credential-with-values routing, H-4 the R6 bond) are surfaced as explicit interfaces. |
| **Balance** | Complexity roughly proportional? | **HONEST IMBALANCE (flagged)** — the WALL cluster + SOT-DECISION carry most real work for *value*-niches; the *credential* thin-path is light (mostly reuse). This is the asymmetry itself (extraction free / matching is the work), not a decomposition defect — and it's WHY the credential-first lean is cheap. |
| **Confidence** | Top-down + bottom-up agree? | **HIGH** for the credential thin-path (atoms + clusters agree); **MED** for the value thick-path (SoT + advanced_filters are larger + carry the OPEN flags O-1/O-2/O-4). |

**Where the OPEN flags sit (not collapsed):** O-1 (mechanism pick) + O-4 (SoT pick) → PC-SOT-DECISION; O-2 (value-niche / credential-with-values) → PC-KIND-MODEL routing + PC-MATCHING-THREAD thick-path; O-3 (WHO / mint-UI) → PC-WHO-MINT; O-5 (grain per-case) → PC-GRAIN-DECISION.

**SETTLED structure (decomposition-confirmed):** the FRAME/build boundary (thin tags); the credential thin-path = mostly reuse (GRANT is ~free); the WALL is one cluster; SOT wraps THREAD; WHETHER-WHEN is the outer gate. **Verdict:** decomposition coherent — PASS on the minimum 3 + full 7. Proceed to Innovation.
