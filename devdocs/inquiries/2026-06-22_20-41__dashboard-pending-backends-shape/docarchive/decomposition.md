# Decomposition — dashboard pending-backends shape

## User Input

```text
devdocs/inquiries/2026-06-22_20-41__dashboard-pending-backends-shape/_branch.md
CONSUME (same folder): sensemaking.md (SV6) + surfacing.md. STRUCTURAL layer — decompose the
stabilized per-backend shape+activation MAP into coherent build-sequence PIECES: coupling map +
question-tree (pieces as build/decision questions w/ verification criteria) + interface map +
dependency order. NOT building. Surface the hidden coupling (role-display/role-grant split; the
Disputes lane as a read-view sub-part of the new-entity piece; the frontend-wiring tails; the
cap + DISPUTE_* + MIGRATE cross-piece deps; the FRAME as cross-cutting). Order by build sequence:
FRAME → READ-VIEWS (NOW) → STAFF&ROLES (FIRST-HIRE) → DISPUTES (FIRST-DISPUTE).
(Full SV6 shapes + the 3 open flags O-1/O-2/O-3 are in the skill invocation + sensemaking.md.)
```

**The whole, in one paragraph (sensemaking prerequisite met):** The activation of the 4 pending dashboard backends, organized by the SV6 map — a structure on two orthogonal-but-correlated axes (COST⇐KIND: read-view < new-flow < new-entity; TIMING⇐referent-trigger: NOW / FIRST-HIRE / FIRST-REAL-DISPUTE) where each backend mirrors a named built function. The build-pieces fall out along the TIMING axis; their internal cost+shape fall out along the KIND axis; and a few fragments cross between pieces (role-display rides the read-views while role-grant waits for the new-flow; the dispute lane is a read-view trapped inside the expensive new-entity piece).

---

## 1. Coupling Map

### Elements (from SV6)
Frame (KINDS spine · COST⊥TIMING · reuse ledger) · Tasks-list · Tasks-detail · user-detail · role-display-field · Dispute-entity+migration · dispute-lane · DEFLECT-resolve · REVERSE-resolve+DISPUTE_*-types+counter-event · resolve_dispute-capability · invite+TokenPurpose.INVITE · accept-invite · role-grant · the-MIGRATE · the per-piece frontend-wiring-tails.

### Coupling perception ("change A → must change B?")

| Pair | Strength | Verdict |
|---|---|---|
| Tasks-list ↔ Tasks-detail | moderate (share TaskRow/TaskDetail family + service module) | same piece |
| Tasks read-views ↔ user-detail | weak in data, strong in PATTERN+TIMING (both mirror `list_users`, both ship NOW) | same piece (trivial sub-split) |
| **role-display-field ↔ role-grant** | **share the `User.role` column; display READS, grant WRITES** | **CLEAN CUT at the column** (the key split) |
| Dispute-entity ↔ dispute-lane | strong (lane reads the entity; no entity → no lane) | same piece, entity-first |
| Dispute-entity ↔ DEFLECT-resolve | moderate (writes outcome to entity; money reuses `release_jump`) | same piece |
| Dispute-entity ↔ REVERSE-resolve | strong (counter-event keyed by `dispute_id` = entity PK) | same piece, tight |
| REVERSE-resolve ↔ DISPUTE_*-types ↔ `_SIGN` ledger | strong (counter-event needs the types + rides the ledger) | tight sub-cluster |
| resolve_dispute-cap ↔ resolve-actions | moderate (actions gate on the cap) | cap = dep of the actions |
| invite ↔ accept-invite | strong (accept consumes the invite token) | same piece |
| invite/accept ↔ role-grant | moderate (both touch `User.role`) | same piece, sub-separable |
| role-grant ↔ MIGRATE | moderate (grant sets role; MIGRATE makes gates read capability←role) | same piece |
| Frame ↔ everything | cross-cutting, no code | NOT a build-piece (lens) |
| frontend-wiring-tail ↔ each read endpoint | moderate (pane consumes endpoint) | per-piece tail |

### Clusters (high-coupling peaks) → pieces

- **P0 — THE FRAME** (cross-cutting lens, not a build-piece): the KINDS spine + COST⊥TIMING + the reuse ledger. Already stabilized in sensemaking; applied across every piece.
- **P1 — READ-VIEWS** (NOW): Tasks-list + Tasks-detail + user-detail + the **role-display-field** (a guest fragment whose write-sibling lives in P2).
- **P2 — STAFF & ROLES** (FIRST-HIRE): invite + accept-invite + role-grant + the MIGRATE. Couples out to the token machinery + `User.role`/`capabilities_for` + P1's display fragment.
- **P3 — DISPUTES** (FIRST-REAL-DISPUTE): Dispute-entity+migration + lane + DEFLECT-resolve + REVERSE-resolve + DISPUTE_*-types + resolve_dispute-cap. Internally a dependency-ordered 2×2. Couples out to the capability layer + the `_SIGN` ledger + the built `release_jump`/`close_out`.

### Boundaries (low-coupling valleys)
- **P1 | P2 | P3** — cut along the TIMING axis (NOW / first-hire / first-dispute). Very low cross-traffic; the only crossing is the `User.role` column (P1 reads / P2 writes) and the shared uniform-admin-API contract.
- **Within P3** — a dependency gradient: entity (foundation) → lane ∥ DEFLECT-resolve → REVERSE-resolve (expensive tip).
- **Within P2** — invite-flow | role-grant | MIGRATE.
- **The role-DISPLAY (P1) | role-GRANT (P2) cut at `User.role`** — a textbook read/write split on shared state, cut at the column interface. This is why a fragment of "staff management" (seeing who-is-what) ships NOW while granting waits for first-hire.

---

## 2. Question Tree (pieces as questions + verification criteria)

### P0 — The Frame (cross-cutting; already answered by sensemaking)
**Q0:** What organizing structure expresses the activation map?
- [x] Two axes named: COST⇐KIND, TIMING⇐referent-trigger (orthogonal, correlated).
- [x] Each backend bound to a named built function it mirrors (reuse ledger).
- [x] The 3 build-pieces fall out along TIMING; cost+shape along KIND.
*(Verification already met in SV6; P0 is the lens the pieces below are read through, not new build work.)*

### P1 — Read-Views (NOW; no deps)
**Q1:** What read endpoints + schemas mirror `list_users` for Tasks and user-detail, including role-display and metadata-only verifications?
- **P1a — Tasks read-view:** [ ] `GET /admin/tasks`→`(rows,total)` with `TaskRow` (id/desc/status/budget/you_earn/slots-filled[`func.count(Jump.id)`]/category/created/owner); [ ] `GET /admin/tasks/{id}`→`TaskDetail` (task + jumps[status,jumper] + settlements); [ ] service mirrors `list_users` `(rows,total)`+subquery-aggregate idiom; [ ] `require_operator`-gated; [ ] does NOT treat vestigial `TaskStatus.DISPUTED` as a dispute source-of-truth.
- **P1b — user-detail read-view:** [ ] `GET /admin/users/{id}`→`UserDetail` (UserRow fields + **role** + jumps + payments/balances + verifications); [ ] verifications block is **metadata-only** (names + queryable attributes; NO encrypted KYC bytes — mirrors the `ProofRow` precedent); [ ] `role` field added to `UserRow`/`UserDetail`, **handles `role=null` gracefully** (non-staff → "—"); [ ] mirrors the per-user aggregate `list_users` already computes.
- **Verification of Q1 done:** both endpoints return the list/detail shape, gate on `require_operator`, leak no KYC bytes, render role for staff + "—" for members.

### P2 — Staff & Roles (FIRST-HIRE; dep: the role-authority MIGRATE)
**Q2:** What invite/accept/grant flow reuses the token machinery + built `User.role`, and what MIGRATE cuts the operator-id gates?
- **P2a — invite-flow:** [ ] `POST /admin/invite {email, role}` creates a shell `User` (role set, no password) + sends `create_invite_token(user.id)` (new `TokenPurpose.INVITE`) via the existing `emailer`; [ ] `POST /auth/accept-invite {token, password}` resolves via `get_user_from_token(...INVITE)` + sets password (mirrors `reset_password`); [ ] **handles the email-uniqueness assumption** (register rejects / reconciles an already-invited email — the shell-user collision from AC-1).
- **P2b — role-grant:** [ ] `POST /admin/users/{id}/role` writes built `User.role`; [ ] takes effect through `capabilities_for` re-sourcing with **zero UI rework** (the UI gates on caps); [ ] admin-gated.
- **P2c — the MIGRATE:** [ ] cut the `OPERATOR_USER_IDS` inline action-gates → `require_capability`; [ ] every action site's capability is in the `Capability` enum **(incl. `resolve_dispute` IF P3 shipped first)**; [ ] break-glass fallback preserved for the founder.
- **Verification of Q2 done:** an invited user activates via the reused token path with role assigned; a granted role changes capabilities with no UI change; the per-action gates read capability (not the operator-id list).

### P3 — Disputes (FIRST-REAL-DISPUTE; deps: resolve_dispute cap + DISPUTE_* types)
**Q3:** What Dispute entity + lane + resolve action realizes the DEFLECT/REVERSE design on the built ledger, in what dependency order?
- **P3a — entity + migration:** [ ] `Dispute` model (dispute_id PK / jump_id FK / opener / claim / regime∈{deflect,reverse} / outcome∈{reject,system-absorbs,claw-capped} / status / created_at); [ ] migration mirrors the role-authority migration pattern; [ ] `dispute_id` PK doubles as the REVERSE counter-event correlation key.
- **P3b — lane (read-view over the new entity):** [ ] `GET /admin/worklist/disputes`→`(rows,total)` mirroring the worklist pattern; [ ] reads `Dispute`; [ ] **gated on P3a existing** (a read-view trapped inside the expensive piece — inherits first-dispute timing, NOT shippable in the NOW stage).
- **P3c — DEFLECT-resolve:** [ ] routes when funds still held; [ ] **the regime determination — checks the jump's money-state (held vs paid) at resolve-time** to pick DEFLECT vs REVERSE; [ ] reuses built `release_jump`/`close_out`; [ ] writes outcome to the entity.
- **P3d — REVERSE-resolve (the expensive nucleus):** [ ] adds `DISPUTE_*` `PaymentType`s; [ ] fires the `dispute_id`-keyed compensating counter-event as a balanced pair on the existing `_SIGN`/system-User ledger; [ ] the three-outcome fault (reject/system-absorbs/claw-capped) selects which events fire; [ ] adds the `resolve_dispute` `Capability` value + `ROLE_CAPABILITIES` assignment + `ACTION_CAPABILITY` map entry.
- **Verification of Q3 done:** the entity realizes the dispute-meaning regime/outcome; resolve routes by live money-state; REVERSE rides the existing ledger (no parallel ledger); the action gates on `resolve_dispute`.

### Per-piece tail (all pieces)
**Q-tail:** Is each backend's `fe-admin/` placeholder wired to a live pane?
- [ ] each read endpoint → its `fe-admin/` pane (the UI surface already exists; flip placeholder→live). A thin tail per piece; brackets the backend-shape frame but flagged (not dropped).

---

## 3. Interface Map

| Source piece | Target | What flows | Direction |
|---|---|---|---|
| P1a/P1b/P3b | `fe-admin/` panes | the `(rows,total)`/detail JSON → the live pane (placeholder→wired) | one-way |
| **P2b/backfill** | **P1b (role-display)** | the `User.role` **column value** (P2b/the OPERATOR_USER_IDS→admin backfill WRITES; P1b READS) | one-way (column-mediated) |
| P2b/P2c | `capabilities_for` | `User.role` → the existing re-source interface → capabilities (the built EXPAND seam) | one-way |
| P2c (MIGRATE) | the action sites | swaps `require_operator(OPERATOR_USER_IDS)` → `require_capability(...)` reading caps←role | one-way |
| P2a | auth token machinery | reuses `TokenPurpose`/`get_user_from_token`/`reset_password`/`emailer` | consume (existing) |
| P3a | P3b, P3c, P3d | the `Dispute` row (lane reads it; resolve writes outcome; PK keys the counter-event) | bidirectional within P3 |
| P3d | the `_SIGN` ledger | `DISPUTE_*` `PaymentType` events → the existing double-entry ledger + system-User | one-way (into existing) |
| P3c/P3d | resolve_dispute cap | the action gates on the capability | consume |
| ALL action pieces | the **uniform admin API contract** | every backend = a `(rows,total)` read +/− a capability-gated action POST, `require_operator`/`require_capability`-gated | shared contract |

### Assumptions-not-data check (hidden coupling hunt)
- **A1 (P1b ↔ User.role):** role-display ASSUMES `User.role` is populated. True now (the `OPERATOR_USER_IDS`→admin backfill); for non-staff it's `null`. **Surfaced as a verification criterion** (P1b handles `role=null`→"—"). Without it, the read-view would render blanks/errors for every member.
- **A2 (P2a ↔ existing register):** invite ASSUMES email-uniqueness against the open-register flow (the shell-user collision). **Surfaced** (P2a reconciles an already-invited email).
- **A3 (P2c ↔ P3):** the MIGRATE ASSUMES every action site's capability is in the enum — including `resolve_dispute` IF P3 shipped first. **Surfaced** (order-dependent note; not circular).
- **A4 (P3c regime-determination):** the resolve action ASSUMES it can read the jump's live money-state to route DEFLECT vs REVERSE. **Surfaced** as the determination-mechanism criterion in P3c (see Self-Eval).

---

## 4. Dependency Order

```
P0 FRAME  ──(cross-cutting lens; already stabilized; no build)──┐
                                                                 ▼ applied across all
STAGE 1 · NOW          P1 READ-VIEWS        P1a Tasks  ∥  P1b user-detail+role-display
                       (no deps; mirrors built list_users; reads the already-backfilled role column)
                                                                 │
STAGE 2 · FIRST-HIRE   P2 STAFF&ROLES       P2a invite-flow  ∥  P2b role-grant  →  P2c MIGRATE
                       (trigger: a hire exists; dep: role-authority Phase-2 = the MIGRATE itself)
                                                                 │
STAGE 3 · FIRST-DISPUTE P3 DISPUTES         P3a entity → ( P3b lane ∥ P3c DEFLECT-resolve ) → P3d REVERSE-resolve
                       (trigger: a real dispute; deps: resolve_dispute cap + DISPUTE_* types; rides _SIGN ledger)

Per piece: + a thin fe-admin/ wiring tail (placeholder→live pane).
```

- **STAGE 1 (P1)** has NO dependencies — it mirrors the built `list_users` pattern and reads `User.role` which the backfill already populates. **Build first.** P1a ∥ P1b (independent — different entities). The **role-display fragment ships HERE** (stage 1), ahead of role-grant — the display/grant split lets staff-visibility land NOW.
- **STAGE 2 (P2)** triggers at the first hire. P2a ∥ P2b are largely independent; **P2c (MIGRATE) is the integration step** (it depends on the capability gates being complete) and is itself the role-authority Phase-2 dependency.
- **STAGE 3 (P3)** triggers at the first real dispute. **Strict internal order:** P3a (entity) before everything; P3b (lane) ∥ P3c (DEFLECT-resolve); P3d (REVERSE-resolve) last (the expensive nucleus + its DISPUTE_*/cap deps).
- **Cross-stage note (not circular):** if P3 ships before P2c, the resolve_dispute gate uses the break-glass `OPERATOR_USER_IDS` path (works for the solo founder); P2c then folds `resolve_dispute` into the capability MIGRATE (A3).
- **No circular dependencies.** The only back-reference (P1 reads a column P2 writes) is mediated by the `User.role` column interface — P1 reads whatever's there (backfill now, grants later), never P2's in-progress work.

### Where the OPEN flags sit (settled-vs-open)
- **O-1 (dispute claim-intake: operator-only vs party-initiated)** sits in **P3** (gates the intake side of P3a/P3b). Held operator-only at launch; a party-initiated member-flow is a separate future piece, triggered at real-money scale. Does NOT block stage-1/2.
- **O-2 (exact schema field grain)** sits in **P1a/P1b/P3a** verification criteria — intentionally left to build-time (the questions fix the shape; the exact field list is filled when built).
- **O-3 (read-views one-stage vs Tasks-then-user-detail)** sits in the **P1a∥P1b ordering** — trivial; both are stage-1, parallel, order-immaterial.

---

## 5. Self-Evaluation

### Minimum (3 dimensions — always run)

| Dimension | Check | Verdict |
|---|---|---|
| **Independence** | Can each piece be worked on without the others? | **PASS** — P1/P2/P3 are timing-separated, different entities. The one back-reference (P1 reads `User.role`, P2 writes it) crosses the column interface, not P2's work — P1 ships standalone (reads the backfilled column). |
| **Completeness** | Do the pieces cover the whole SV6 map? | **PASS** — Tasks(P1a), user-detail(P1b), Staff&Roles(P2 + the display fragment in P1b), Disputes(P3), the frame(P0), the frontend-wiring tails(Q-tail), and the 3 open flags(located in P1/P3). Nothing falls through. |
| **Reassembly** | Pieces + interfaces = the activated dashboard? | **PASS** — P0 lens + P1 + P2 + P3, joined by the uniform admin contract + `User.role` + the `_SIGN` ledger + the token machinery + the `fe-admin/` panes → every pending section de-placeholdered on its trigger. |

### Determination-mechanism piece check (refinement)
The **DEFLECT-vs-REVERSE regime is a load-bearing runtime determination** (decided at resolve-time by the jump's money-state). **PASS** — P3c's verification criteria explicitly include the determination mechanism ("checks the jump's money-state held-vs-paid at resolve-time to pick the regime"); the Q-tree does not presuppose the regime, it includes the piece that decides it. (Without this, P3 would fail Reassembly — the resolve action couldn't route.)

### Full (4 additional dimensions)

| Dimension | Verdict |
|---|---|
| **Tractability** | PASS — P1a/P1b ≈ an afternoon each (mirror a built function); P2a/P2b/P2c each a few endpoints on a ready seam; P3a–P3c moderate; **P3d the one heavy piece** — answerable in a focused pass each. |
| **Interface clarity** | PASS — the uniform `(rows,total)`+capability-gated contract + the named existing interfaces (`User.role`→`capabilities_for`, `_SIGN` ledger, token machinery) + 4 hidden assumptions surfaced (A1 role=null, A2 email-uniqueness, A3 cap-in-enum, A4 regime-determination). |
| **Balance** | ACCEPTABLE — P3d (REVERSE-resolve) is the largest single piece, but it is correctly **isolated as the expensive nucleus and deferred to first-dispute**; the imbalance is intentional + trigger-gated, not a hidden lump. The cheap mass (P1) is shippable now. |
| **Confidence** | HIGH — top-down (timing-keyed P1/P2/P3) and bottom-up (atoms group into the same clusters; the display/grant split confirmed at the `User.role` column) AGREE on every boundary. |

**Decomposition verdict: PASS (DV1 sufficient).** The map partitions cleanly along the TIMING axis into 3 build-pieces + a cross-cutting frame, with the genuinely-hard work (REVERSE-resolve) isolated and deferred, the staff-management concept correctly split (display-now / grant-later at the `User.role` column), the dispute lane correctly located as a read-view sub-part gated on its entity, and 4 hidden assumptions surfaced as verification criteria. No circular dependencies; no missing pieces; the open flags are located, not dropped. Ready for Innovation.
