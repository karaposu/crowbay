# Decomposition — operator verification workflow + UX

## User Input

```text
devdocs/inquiries/2026-06-23_05-32__operator-verification-workflow-ux/_branch.md
CONSUME: sensemaking.md (SV6) + surfacing.md. Decompose the stabilized operator-verification
DESIGN into build-sequence PIECES: coupling map + question-tree (pieces as build/decision
questions w/ verification criteria) + interface map + dependency order. NOT building.
Surface the hidden coupling (primitive=spine; byte-serving gates the UI + carries the audit;
projection←task-bond; actions=mostly-wiring+one-new flag; the proof↔verification↔attribute
fold is a runtime determination the projection must mechanize). Order: FRAME → PRIMITIVE →
BYTE-SERVING → TASK-BOND → PROJECTION → ACTIONS → CARD-UI + DETAIL-UI → ACCESS-SCOPING →
(deferred) verdict-UI retrofit. (Full piece list + SV6 + open flags O-1…O-4 in the invocation.)
```

**The whole, in one paragraph (sensemaking prerequisite met):** the operator verification (extraction) operation — a three-grain flow (per-user queue → per-verification cards → per-proof 2-pane detail) built on a reusable evidence-ruling primitive (evidence-pane + action-pane + next-advance, two configs: extract-attribute / rule-jump), gated by a phase-aware access-scoping (browse=metadata unchanged; extract=bytes, gated + audited, decrypt-on-serve, encrypted-at-rest), with actions mostly reusing built code (save=`verify_user`, reject) plus one new (flag), and a derived task-bond over `Task.filters`. Most of the new work is the byte-serving + the projection + flag + the audit + the 2-pane component; the actions and the player and the write-target already exist.

---

## 1. Coupling Map

### Elements
Frame (grain model · reuse-vs-add ledger · access-scoping principle) · the evidence-ruling primitive · byte-serving endpoint · the proof-view audit · the derived task-bond query · the per-verification projection · the proof↔verification↔attribute determination · save (`verify_user`) · reject (built) · flag (new) · the card-list UI · the 2-pane detail UI · the (deferred) verdict-UI retrofit.

### Coupling perception ("change A → must change B?")

| Pair | Strength | Verdict |
|---|---|---|
| primitive ↔ detail-UI | strong (detail-UI IS the primitive, config A) | same cluster; contract vs instance |
| primitive ↔ verdict-UI (deferred) | strong (config B) | same cluster, later instance |
| **byte-serving ↔ detail-UI player + card thumbnails** | **strong (UI can't show evidence without bytes)** | byte-serving = prerequisite of both UI pieces |
| byte-serving ↔ access-scoping (gate + audit) | strong (the gate + the audit fire at the serve point) | access-scoping wraps byte-serving |
| projection ↔ card-UI | strong (card renders the projection) | projection = card's data |
| task-bond query ↔ projection | moderate (the projection embeds the bond) | bond feeds projection |
| **proof↔verification↔attribute determination ↔ projection** | **strong (the projection IS this fold computed)** | the determination lives inside projection |
| actions (save/reject/flag) ↔ detail-UI action-pane | strong (the pane wires the actions) | actions = the detail's writes |
| save/reject ↔ built code | reuse (wiring only) | low add |
| flag ↔ (nothing built) | new | the one new write |
| frame ↔ everything | cross-cutting, no code | NOT a build-piece (lens) |

### Clusters (peaks) → pieces

- **P0 — FRAME** (cross-cutting lens, not a build-piece): the grain model + the reuse-vs-add ledger + the access-scoping principle. Applied across every piece.
- **P1 — PRIMITIVE** (the component contract): evidence-pane + action-pane + next-advance; the shared shell with two configs. Foundational — the detail-UI (and the future verdict-UI) instantiate it.
- **P2 — BYTE-SERVING** (gated + audited backend): the operator proof-byte endpoint (decrypt-on-serve) + the thumbnail/poster variant. Prerequisite of the UI; host of the gate + audit.
- **P3 — TASK-BOND** (derived query): the verification's-attribute → open-tasks'-filters query; the link reuses `/admin/tasks/{id}`.
- **P4 — PROJECTION** (per-verification card-data + the determination mechanism): for a user, fold their proofs → satisfiable verifications → attributes-to-fill (+ the bond from P3). *Contains the proof↔verification↔attribute determination.*
- **P5 — ACTIONS** (the write surface): wire save (`verify_user`) + reject (built) + add flag (new: a `flagged` proof status + reason + sub-queue).
- **P6 — CARD-UI** (renders P4): the per-verification card list (name/status + clickable bond + proof thumbnails), in the user-detail extraction section.
- **P7 — DETAIL-UI** (= P1 config A): the 2-pane page — proof player left, key/value editor right, save/flag/reject.
- **P8 — ACCESS-SCOPING** (cross-cutting gate + audit): the two-view policy (browse=metadata / extract=bytes-gated+audited) + the proof-view audit + the capability grain. Wraps P2; governs the extraction surface.
- **P9 — VERDICT-UI retrofit** (deferred): P1 config B — task-verdict over the same primitive.

### Boundaries (valleys)
- **P1 | P2 | P4 | P5** cut cleanly along backend-vs-component-vs-data-vs-write — low cross-traffic except the named interfaces.
- **P6 | P7** cut along card-list vs detail (the projection renders the card; the primitive renders the detail).
- **P8 wraps P2** (the gate + audit at the serve point) — a containment boundary, not a sibling cut.
- **P9 is timing-cut** from the rest (the deferred second instantiation of P1).

---

## 2. Question Tree (pieces as questions + verification criteria)

### P0 — Frame (cross-cutting; answered by sensemaking)
**Q0:** What organizing structure expresses the operation? — [x] three grains (user/verification/proof); [x] reuse-vs-add ledger; [x] access-scoping (2 readers). *(The lens the pieces are read through; no new build.)*

### P1 — The evidence-ruling primitive (foundational)
**Q1:** What is the shared component contract, and what are its two configs?
- [ ] evidence-pane: auth'd bytes → Blob → a player (video) / `<img>` (photo), via a byte source (param).
- [ ] action-pane: parameterized fields + buttons (param).
- [ ] next-advance: after a terminal action, advance to the next queue item.
- [ ] config A (extract-attribute): byte-source = the proof endpoint; fields = a key/value attribute form; buttons = [save / flag / reject]; submit = `verify_user`.
- [ ] config B (rule-jump): byte-source = the recording endpoint; fields = none; buttons = [verified / rejected]; submit = `rule_jump`.
- **Verify:** the same shell renders both configs by parameter; no config-specific code in the shell; config A is buildable now, config B specified for later.

### P2 — Byte-serving endpoint (gated + audited backend)
**Q2:** How are decrypted proof bytes served to an operator?
- [ ] endpoint: `GET /admin/users/{id}/proofs/{proof_id}/bytes` (or similar) → `blobstore.read(locator) → crypto.decrypt → stream` with the proof's mime.
- [ ] gated on `require_capability(extract_attribute)` (see P8).
- [ ] **audited** at serve-time (who-viewed-whose-proof-when) — see P8.
- [ ] a thumbnail/poster variant (downscale/poster) — same path, smaller payload.
- **Verify:** bytes are never stored decrypted (encrypted at rest intact); a non-extract operator gets 403; each serve writes an audit row; the player + `<img>` load from it via fetch-to-blob.

### P3 — Derived task-bond query
**Q3:** How is "which open tasks require this verification" computed?
- [ ] map the verification's granted-attribute(s) (`services.attributes`) → open tasks whose `Task.filters` require that attribute (via `matching`).
- [ ] the card shows the task id(s), clickable → `/admin/tasks/{id}` (built).
- **Verify:** no stored task↔verification edge is added (derived only); the bond reflects current filters (no drift); the link resolves to the built task detail. *(O-1 sits here: the filter→attribute→verification mapping is approximate — flag the fuzzy cases.)*

### P4 — Per-verification projection (+ the determination mechanism)
**Q4:** For a user, how are their proofs folded into per-verification cards with attributes-to-fill?
- [ ] **the determination:** for each uploaded `UserProof`, its `proof_type` → the `VerificationType`s it can satisfy (`VerificationProofRequirement`, honoring `is_mandatory` + `alternative_group` AND/OR) → the attribute(s) each verification needs (`services.attributes` / `extraction_capabilities`).
- [ ] group by verification → a card = {verification name/status, the satisfying uploaded proofs, the attribute keys to fill, the bond from P3}.
- [ ] handle the many-to-many fold: a proof appears under each verification it can satisfy.
- **Verify:** the projection is computed from `VerificationProofRequirement` + the attribute map (HOW is specified, not presupposed); a proof satisfying N verifications shows under N cards; the attribute keys shown match what `verify_user` expects.

### P5 — Actions (wire built + add flag)
**Q5:** What do save / reject / flag do, and which are new?
- [ ] SAVE = `verify_user({attrs}, identity_confirmed?)` (built) — the editor's key/value(s) → the dict; per-attribute, batched per-proof.
- [ ] REJECT = the built reject path → `UserProof.status='rejected'` + a reason; per-proof.
- [ ] FLAG = **NEW** — add a `flagged` `UserProof.status` + a reason + a flagged sub-queue (escalate, don't decide); per-proof.
- **Verify:** save writes `VerificationData` + flips the satisfied verifications + consumes proofs + audits (existing); reject sets status+reason (existing); flag is additive (a status value + a reason + a queue), terminal-decision-free. *(O-3 sits here: flag's elaboration beyond held+sub-queue is deferred.)*

### P6 — Card-list UI (renders P4)
**Q6:** What does the per-verification card list look like, and where does it live?
- [ ] in the user-detail **extraction section** (gated; see P8), a list of cards: verification name + status · the clickable task-bond · the proof thumbnails (each on a new line, from P2's thumbnail variant).
- [ ] clicking a thumbnail → the P7 detail for that proof.
- **Verify:** renders the P4 projection; thumbnails load via the gated byte/poster endpoint; the bond links resolve; it does NOT appear in the un-gated browse view.

### P7 — Detail UI (= P1 config A)
**Q7:** What is the 2-pane detail page?
- [ ] left = the proof player/img (P1 evidence-pane, byte-source = P2); right = the key/value editor (the attribute keys from P4, empty values) + [save / flag / reject] (P5).
- [ ] on a terminal action → next-advance (P1).
- **Verify:** it IS P1 config A (no bespoke shell); the editor keys match `verify_user`'s expected attributes; save/flag/reject call P5; the player loads from P2.

### P8 — Access-scoping (cross-cutting gate + audit)
**Q8:** How is the two-reader access enforced and audited?
- [ ] browse (user-detail metadata) — unchanged, un-gated-beyond-operator.
- [ ] extract (the byte surface) — gated on `extract_attribute`; every byte serve writes a proof-view audit row (extend `VerificationHistory` or a new proof-view log).
- [ ] the capability grain: `extract_attribute` now; `view_kyc_proof` a future graduation.
- **Verify:** KYC bytes never appear in the browse pane; a non-extract operator can't reach P2; every proof view is audited. *(O-4 sits here: the finer `view_kyc_proof` capability is deferred.)*

### P9 — Verdict-UI retrofit (deferred)
**Q9:** Does the task-verdict UX adopt P1 config B? — [ ] deferred; specified as P1's second config (evidence=recording, action=verdict, submit=`rule_jump`). **Gate:** after the extraction primitive ships + proves out.

### Per-piece note (outside core)
**O-2 — niche verification-type definition path:** who creates a new `VerificationType`/`ProofType`/attribute (e.g. "driver licence") — admin? launcher-at-task-creation? Outside this design's core; flagged for a separate decision.

---

## 3. Interface Map

| Source | Target | What flows | Direction |
|---|---|---|---|
| P2 byte-serving | P7 detail player + P6 card thumbnails | decrypted bytes / poster (via fetch-to-blob) | one-way |
| P8 access-scoping | P2 byte-serving | the `extract_attribute` gate + the audit hook (fires at serve) | wraps (containment) |
| P3 task-bond query | P4 projection | the open-task ids requiring the verification's attribute | one-way |
| P4 projection | P6 card-UI | the per-verification cards (verification + proofs + attribute-keys + bond) | one-way |
| P4 determination | P7 editor | the attribute KEYS to show (empty values) | one-way |
| P5 actions | P7 action-pane | `verify_user` / reject / flag — invoked by the buttons | consume |
| P1 primitive contract | P7 (config A) + P9 (config B) | the shell + the two parameterizations | one-way |
| P7 save | the verification schema | `VerificationData` + `UserVerification` flip + `UserProof` consume + audit (existing) | one-way (into existing) |
| P3 link | `/admin/tasks/{id}` (built) | the clickable task target | consume (existing) |

### Assumptions-not-data check (hidden coupling hunt)
- **A1 (P4 ↔ the attribute map):** the projection ASSUMES a verification→attribute-keys map exists (which keys does age_verification need?). `services.attributes` + `extraction_capabilities` carry it, but the projection must read it explicitly — **surfaced as the determination criterion in Q4**. Without it, the editor wouldn't know which keys to show.
- **A2 (P7 ↔ P5):** the editor ASSUMES its keys match what `verify_user` accepts (canonical, lowercased). **Surfaced** (Q5/Q7 verify the keys map to canonical names) — else save writes mis-named attributes that satisfy nothing.
- **A3 (P6/P7 ↔ P2):** the UI ASSUMES the byte endpoint is gated+audited the same way for thumbnails and full bytes. **Surfaced** (P8 wraps P2 for both) — else a thumbnail path could leak un-audited bytes.
- **A4 (P3 ↔ matching):** the bond ASSUMES the filter→attribute mapping is computable. It's **approximate** (O-1) — filters are attribute-based but the verification↔attribute link is indirect. **Surfaced** as a fuzzy-case flag, not a silent assumption.
- **A5 (P5 flag ↔ the proof lifecycle):** flag ASSUMES `UserProof.status` can carry a new `flagged` value alongside uploaded/verified/rejected. **Surfaced** (a clean additive status) — a migration/enum add, not a schema rework.

---

## 4. Dependency Order

```
P0 FRAME ──(cross-cutting lens; no build)──┐
                                            ▼ applied across
P1 PRIMITIVE (the component contract: shell + 2 configs)         [foundational]
        │
P2 BYTE-SERVING (decrypt-on-serve, gated, audited) ◄── P8 ACCESS-SCOPING (wraps: gate + audit)
        │
P3 TASK-BOND (derived query) ──► P4 PROJECTION (the fold + the determination) 
                                          │
P5 ACTIONS (wire save/reject + add flag)  │
        │                                 │
        ▼                                 ▼
P6 CARD-UI (renders P4; thumbnails ← P2)  +  P7 DETAIL-UI (= P1 config A; player ← P2; editor keys ← P4; buttons ← P5)
        │
(deferred) P9 VERDICT-UI retrofit (= P1 config B)
```

- **P1 (primitive)** first — it's the contract P7 (and P9) instantiate; defining it up front prevents a bespoke detail screen that the verdict-UI can't reuse.
- **P2 (byte-serving)** before the UI — both P6 (thumbnails) and P7 (player) consume it; **P8 wraps it** (the gate + audit fire at the serve point), so P8's policy must be settled with P2.
- **P3 → P4**: the bond query feeds the projection; the projection (with the determination) feeds **P6**.
- **P5 (actions)** before P7's action-pane — save/reject reuse built code (cheap wiring), flag is the one new write.
- **P6 + P7** are the screens; **P7 IS P1 config A** (build the primitive, then instantiate).
- **No circular dependencies.** The one back-reference (P7's player ← P2 ← P8's gate) is a clean prerequisite chain.

### Where the OPEN flags sit
- **O-1** (fuzzy filter→attribute→verification mapping) → **P3** (the bond's approximate cases; flag, don't silently map).
- **O-2** (niche verification-type definition path) → **outside core** (a separate admin/launcher decision; flagged, not in the build sequence).
- **O-3** (flag elaboration beyond held+sub-queue) → **P5** (minimal flag now; notify/expire/resolve later).
- **O-4** (`view_kyc_proof` capability grain) → **P8** (`extract_attribute` now; finer cap a graduation).

---

## 5. Self-Evaluation

### Minimum (3 dimensions)

| Dimension | Check | Verdict |
|---|---|---|
| **Independence** | Can each piece be worked without the others? | **PASS** — P1/P2/P3/P5 are backend/contract pieces buildable against their interfaces; P4 depends on P3 (bond) but is otherwise standalone; P6/P7 depend on P2+P4+P5 through defined interfaces (bytes / cards / actions), not on each other's internals. |
| **Completeness** | Do the pieces cover the whole SV6 design? | **PASS** — the primitive(P1), byte-serving(P2), bond(P3), projection+determination(P4), actions(P5), card-UI(P6), detail-UI(P7), access-scoping(P8), the deferred verdict-retrofit(P9), the frame(P0), and the 4 open flags(located). Nothing falls through. |
| **Reassembly** | Pieces + interfaces = the operation? | **PASS** — P1 instantiated as P7 over P2's bytes + P4's keys + P5's actions, listed by P6 over P4's cards + P3's bond, all gated+audited by P8 — reconstructs the queue→cards→detail extraction flow; P9 extends the same primitive to task-verdict. |

### Determination-mechanism piece check (refinement)
The **proof↔verification↔attribute fold is a load-bearing runtime determination** (which verifications a proof satisfies + which attribute keys to show). **PASS** — P4's Q4 explicitly includes the determination (query `VerificationProofRequirement` AND/OR + the `services.attributes` map); the Q-tree does not presuppose the fold, it includes the piece that computes it. (Without this, P6/P7 couldn't know which cards/keys to render.)

### Full (4 additional dimensions)

| Dimension | Verdict |
|---|---|
| **Tractability** | PASS — P2 (mirror `recording_for` + decrypt + audit), P3 (a query), P5 (wire 2 built + add a status), P6/P7 (the screens over the primitive) are each a focused pass; **P1 + P7 (the primitive + its first instance) is the largest** but coherent. |
| **Interface clarity** | PASS — the byte/projection/bond/action interfaces + the P8-wraps-P2 containment are explicit; 5 hidden assumptions surfaced (attribute-map, canonical keys, thumbnail-gating, fuzzy-bond, flag-status). |
| **Balance** | ACCEPTABLE — the largest piece (P1+P7, the reusable primitive + its instantiation) is the strategic investment the user named; the rest are small (wire/query/endpoint). Intentional, not a hidden lump. |
| **Confidence** | HIGH — top-down (the backend/contract/data/write/UI/policy clusters) and bottom-up (atoms group the same way; the primitive↔detail and byte↔UI couplings confirm the boundaries) agree. |

**Decomposition verdict: PASS (DV1 sufficient).** The design partitions cleanly into a foundational primitive + a gated/audited byte backend + a derived bond + a projection-with-determination + a mostly-wired action set + two UI pieces + a cross-cutting access policy, with the deferred verdict-retrofit as the primitive's second instance. The genuinely-new work (byte-serving, projection, flag, audit, the 2-pane primitive) is isolated; the reused work (save/reject/player/write-target/task-link/queue) is wiring; 5 hidden assumptions are surfaced as criteria; the 4 open flags are located. No circular dependencies; no missing pieces. Ready for Innovation.
