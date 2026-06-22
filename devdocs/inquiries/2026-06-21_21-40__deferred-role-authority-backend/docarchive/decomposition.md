# Decomposition — the deferred role-authority backend

## User Input

Consume sensemaking.md + surfacing.md. STRUCTURAL+PROCESS layer — decompose the conceptual structure of the stabilized role-authority MODEL (SV6: the single-swap-point transition) into pieces (NOT the line-by-line build; this loop is the design). Candidate pieces P1 SCHEMA · P2 REGISTRY · P3 SWAP (keystone) · P4 ENFORCEMENT CUTOVER · P5 BACKWARD-COMPAT · P6 MIGRATION · P7 M1 RECONCILIATION. Surface the hidden coupling (P3 = the spine, depends on P1+P2; the 2-phase structure IS the dependency order; P5 makes the decoupling SAFE; P6 couples to P1+P5; P2's totality = a test reusing the built ACTION_CAPABILITY; P4 = N near-identical edits reusing ACTION_CAPABILITY; P7 cross-cutting). Distinguish SETTLED vs OPEN flags; order foundational→derived. [Full guidance in the invocation.]

---

## 1. Coupling Map

**Elements:** the `User.role` column · the `ROLE_CAPABILITIES` registry · `capabilities_for` (the swap-point) · `/auth/me` + the UI (downstream of the swap) · `require_capability` (the new gate) · the inline `OPERATOR_USER_IDS` gates (5 services + `admin.require_operator`) · `is_operator` (redefined) · the data migration · the founder-bootstrap · (external) the built `ACTION_CAPABILITY` + the `Capability` vocabulary + the structural-surface finding.

```
   PHASE 1 (the swap — ships independently; cannot break a gate) ──────────────┐
                                                                                │
   ┌──────────────┐        ┌──────────────────────┐                            │
   │ P1 SCHEMA    │        │ P2 REGISTRY          │── totality test ──▶ (built │
   │ User.role    │        │ ROLE_CAPABILITIES    │   (reuses ACTION_   ACTION_ │
   │ nullable enum│        │ role→caps; admin=all │   CAPABILITY +      CAP +   │
   │ is_system ⟂  │        │ sister of ACTION_CAP │   the Capability     vocab) │
   └──────┬───────┘        └───────┬──────────────┘   vocabulary)               │
          │ (column exists)        │ (the lookup table)                         │
          └───────────┬────────────┘                                            │
                      ▼                                                          │
          ┌─────────────────────────────┐      reads-role+registry              │
          │ P3 SWAP  (THE KEYSTONE)      │◀─────────────────────────────────────┘
          │ capabilities_for(user) =     │── makes correct ──▶ ┌───────────────┐
          │  ROLE_CAPABILITIES[user.role]│                     │ /auth/me + UI │ (unchanged
          │ /me + vocabulary UNCHANGED   │                     │ (role-correct)│  contract)
          └──────┬──────────────────────┘                     └───────────────┘
                 │ (without P5, swapping this STRIPS the inline gates)
                 ▼
          ┌─────────────────────────────┐        ┌──────────────────────────────┐
          │ P5 BACKWARD-COMPAT          │        │ P6 MIGRATION + BOOTSTRAP     │
          │ is_operator = has-staff-role│◀─fallback│ OPERATOR_USER_IDS→role=admin│
          │ + role-None → OPERATOR_      │ in place │ founder=first admin          │
          │ USER_IDS fallback (no lockout)│  before  │ (needs the column P1 +       │
          └─────────────────────────────┘ backfill │  the fallback P5)            │
                 │  keeps the inline gates working   └──────────────────────────────┘
                 │  through Phase 1
   ─────────────┼──────────────────────────────────────────────────────────────
   PHASE 2 (cut the gates over — the ONLY piece that touches the gates)
                 ▼
          ┌─────────────────────────────────────────────────┐
          │ P4 ENFORCEMENT CUTOVER                           │
          │ require_capability(user, cap) helper +           │── reads ──▶ (built
          │ migrate each inline OPERATOR_USER_IDS gate to it │   ACTION_CAPABILITY
          │ one action at a time (verdict/wallet/verification│   to name THE_CAP)
          │ /clarifier_drafts/tasks + admin.require_operator)│
          └─────────────────────────────────────────────────┘

   P7 M1 RECONCILIATION (cross-cutting doc) ── depends only on P2 existing ──▶
       feed back: ACTION_CAPABILITY (action→cap) + ROLE_CAPABILITIES (role→cap)
       = the structural-surface finding's action→role registry (cap = middle term)
```

**Coupling gradient read:**
- **P3 (the SWAP) is the SPINE (load-bearing keystone).** It is the single pivot the whole model turns on. It **depends on P1** (it reads `user.role` — the column must exist) **and P2** (it looks up `ROLE_CAPABILITIES` — the table must exist). Once P3 ships, `/auth/me` + the UI are role-correct. No downstream piece is needed to make the read-side correct. Drop P3 → nothing re-sources.
- **The 2-PHASE STRUCTURE *IS* the dependency order.** PHASE 1 = {P1 → P2 → P3 + P5 + P6}; after it, `/me` + UI are role-correct, the inline gates STILL WORK (via P5's fallback), nobody is locked out (P6). PHASE 2 = {P4}: cut the inline gates to `require_capability` incrementally. **The decoupling is the key structural property** — Phase 1 *cannot* break a gate because it does not touch them (P4 is the ONLY piece that touches the gates).
- **P5 (BACKWARD-COMPAT) is the coupling that makes the decoupling SAFE.** Without P5, swapping `capabilities_for` (P3) would strip the inline gates (they call `is_operator`/`OPERATOR_USER_IDS`). P5 redefines `is_operator` = has-any-staff-role + falls back to the flat list when `role is None` — so P3 ships without touching P4. **A plain build that does P3 without P5 locks out the gates** (the hidden coupling).
- **P6 (MIGRATION) couples to P1 + P5.** It needs the column (P1) to backfill and the fallback (P5) in place so the backfill can't lock anyone out mid-transition. Order: P1 → P5 → P6.
- **P2 (REGISTRY) couples OUT** to the built `ACTION_CAPABILITY` (its sister map) + the `Capability` vocabulary (totality is over the 6). Its totality invariant is a TEST (mirrors R3's exhaustiveness test).
- **P4 (CUTOVER) is N near-identical edits** (one per gated action), each plugging `require_capability(user, THE_CAP)` and reusing the built `ACTION_CAPABILITY` to know which capability each gate requires.
- **P7 (M1 RECONCILIATION) is CROSS-CUTTING** — a doc feed-back, depends only on P2 existing (the role→cap half); gates nothing structural.

**Boundaries (cut at low coupling):** P1 | P2 are clean independent cuts (schema vs map). P3 is the keystone joining them to the read-side. P5 | P6 are the Phase-1 completers. P4 is the cleanly-separable Phase-2 (the one "don't merge into Phase 1" boundary). P7 is cross-cutting. The "don't cut apart" is P3↔(P1,P2) — the swap needs both its preconditions; and the "must keep together for safety" is P3+P5 within Phase 1 (swap without compat = lockout).

---

## 2. Question Tree (pieces as design questions + verification criteria)

### P1 — SCHEMA (foundational): *What is `User.role`, and how does the column behave?*
- [ ] `User.role` = a single nullable enum (`admin`/`operator`/`moderator`; `None` = non-staff/member); one role per user.
- [ ] `is_system` stays a separate, orthogonal flag (not a role value).
- [ ] the column is added by an Alembic migration (nullable, server_default NULL).
- [ ] verification: the model has a `role` enum column; a member/non-staff user reads `role is None`; `is_system` and `role` are independent.

### P2 — REGISTRY: *Which role grants which capabilities, and is the map total?*
- [ ] `ROLE_CAPABILITIES: dict[Role, frozenset[Capability]]` in `src/services/capabilities.py`, beside `ACTION_CAPABILITY`.
- [ ] assignments: admin → all 6; operator → {release_payment, view_dashboard}; moderator → {verify_proof, extract_attribute, view_dashboard}.
- [ ] TOTALITY invariant: the union of the roles' sets == the full `Capability` vocabulary (a test, mirroring R3's exhaustiveness test); admin == the union.
- [ ] verification: every capability is granted by ≥1 role; admin holds all; the test fails if a capability is orphaned or admin ≠ all.

### P3 — SWAP (THE KEYSTONE): *How does `capabilities_for` re-source from role, keeping `/me` intact?*
- [ ] `capabilities_for(user)` returns `ROLE_CAPABILITIES.get(user.role, frozenset())` (with P5's fallback for `role is None`).
- [ ] the `Capability` vocabulary and the `/auth/me` response shape are UNCHANGED (source-swap, not a contract rewrite).
- [ ] it generalizes R1's "operator ⇒ all": a migrated admin (`ROLE_CAPABILITIES[admin] = all`) reproduces founder-all exactly.
- [ ] verification: an admin's `/me` lists all 6; a moderator's lists only {verify_proof, extract_attribute, view_dashboard}; the `/me` schema is byte-identical to before; `capabilities_for` reads ONLY role + registry (+ fallback), not the flat gate.

### P4 — ENFORCEMENT CUTOVER (Phase 2): *How do the inline gates move to `require_capability`?*
- [ ] a `require_capability(user, cap)` helper: raises 403 if `cap not in capabilities_for(user)`.
- [ ] each inline `OPERATOR_USER_IDS` gate (verdict / wallet / verification / clarifier_drafts / tasks-router + `admin.require_operator`) migrates to `require_capability(user, THE_CAP)`, where THE_CAP is read from the built `ACTION_CAPABILITY`.
- [ ] migrated ONE action at a time, each with its own test (the existing gate tests assert the same 403/200 behavior on the capability path).
- [ ] verification: each gated endpoint 403s a user lacking the capability and 200s one holding it; the cutover is incremental (each gate independently switchable); no gate reads `OPERATOR_USER_IDS` directly after its cutover.

### P5 — BACKWARD-COMPAT: *How do the Phase-1 gates keep working while `capabilities_for` is swapped?*
- [ ] `is_operator(user)` redefined = has-any-staff-role (derived from role) OR (`role is None` AND `user.id in OPERATOR_USER_IDS`) — the fallback safety net.
- [ ] `require_operator` (and the inline gates that read `OPERATOR_USER_IDS`) keep passing for migrated admins through Phase 1.
- [ ] verification: with P3 shipped but P4 not yet done, every existing gate test still passes; a migrated admin is still `is_operator`; a `role is None` user in `OPERATOR_USER_IDS` is still `is_operator` (fallback).

### P6 — MIGRATION + BOOTSTRAP: *How do current operators become roled without lockout?*
- [ ] a data migration backfills `role=admin` for every `user.id in OPERATOR_USER_IDS` (founder-all preserved; the founder = the first admin).
- [ ] no-lockout ordering: P5's fallback is active before/with the backfill so no intermediate state strips access.
- [ ] verification: post-migration every former operator has `role=admin` and still holds all capabilities; no point in the migration sequence removes a staffer's access; the founder is an admin.

### P7 — M1 RECONCILIATION (cross-cutting doc): *How do the two maps realize the structural-surface finding's registry?*
- [ ] feed back to `devdocs/inquiries/2026-06-21_11-49__admin-dashboard-structural-surface/finding.md`: `ACTION_CAPABILITY` (action→cap) + `ROLE_CAPABILITIES` (role→cap) TOGETHER realize its action→role registry (M1), with the capability as the middle term; the chain is role→caps→actions.
- [ ] verification: the structural-surface finding reflects that the registry is realized as two composing maps (the capability is M1's middle term), not a single action→role table.

---

## 3. Interface Map

| Source → Target | What flows | Direction | Strength |
|---|---|---|---|
| P1 → P3 | the `user.role` value (the column the swap reads) | one-way | strong (precondition) |
| P2 → P3 | the `ROLE_CAPABILITIES` lookup table | one-way | strong (precondition) |
| P3 → /me + UI | the role-correct capability set (makes the read-side correct) | one-way | strong |
| P5 → P3 | the fallback + the redefined `is_operator` (lets P3 ship without P4) | one-way | **strong (safety — don't ship P3 without P5)** |
| P1 → P6 | the column to backfill | one-way | strong (precondition) |
| P5 → P6 | the fallback must be active before the backfill (no-lockout) | one-way (ordering) | strong |
| built `ACTION_CAPABILITY` → P2 | the capability vocabulary the totality test is over (sister map) | one-way (from built) | moderate |
| built `ACTION_CAPABILITY` → P4 | which capability each gate requires (THE_CAP per action) | one-way (from built) | strong (reuse) |
| P2 → P4 | (via P3) the capability set `require_capability` checks | one-way | moderate |
| P2 → P7 | the role→cap half of the registry (the reconciliation needs it) | one-way | moderate |

**Assumptions-not-data check (hidden coupling):**
- P3 ASSUMES P5's fallback exists — TRUE only if P5 ships with/before P3. **Swapping `capabilities_for` (P3) without P5 silently strips the inline gates** (they call `is_operator`, which without P5's redefinition no longer recognizes a roled admin). This is the #1 hidden coupling — P3 and P5 must ship together in Phase 1.
- P6 ASSUMES the fallback is active during the backfill — else a mid-migration row with `role=None` not-yet-in-the-flat-list could lose access. P5 before/with P6.
- P4 ASSUMES `capabilities_for` is already role-sourced (P3) AND that `ACTION_CAPABILITY` names the right capability per gate — building P4 before P3 would gate on a still-flat capability set (no behavior change, wasted).

---

## 4. Dependency Order

```
PHASE 1 (the swap — ships as one safe unit; cannot break a gate):

  P1 (schema: User.role column)         ← foundational; an Alembic migration
        │
        ├──────────────┐
        ▼              ▼
  P2 (registry)   P5 (backward-compat: is_operator redefine + fallback)
  ROLE_CAPABILITIES     │
        │               │
        └───────┬───────┘
                ▼
          P3 (SWAP — the keystone)   ← needs P1 + P2; ships WITH P5 (safety)
          capabilities_for ← role          → /me + UI role-correct
                │
                ▼
          P6 (migration: OPERATOR_USER_IDS → role=admin)  ← needs P1 + P5 (no lockout)

  ── after Phase 1: /me + UI role-correct · inline gates still work (P5) · no lockout (P6) ──

PHASE 2 (the gate cutover — the ONLY piece touching the gates; incremental):

          P4 (require_capability + migrate each inline gate)  ← needs P3 + ACTION_CAPABILITY
              one gated action at a time, each with its test

PARALLEL (any time after P2):

          P7 (M1 reconciliation — a cross-finding doc update)

OPEN flags sit INSIDE their piece, gate nothing structural:
  multi-role held set (P1) · DB-backed registry (P2) · resolve_clarifier_draft home (P2) ·
  view_dashboard baseline-for-all-staff (P2) · retire-vs-keep OPERATOR_USER_IDS (P5/P6) ·
  design-vs-build (the whole — this loop = design).
```

- **P1 strictly first** (the column the swap + migration read).
- **P2 + P5 before P3** (the registry the swap looks up + the compat that makes the swap safe).
- **P3 the keystone** (ships with P5; once it + P6 land, Phase 1 is done and the read-side is correct).
- **P4 is Phase 2** (the only gate-touching piece; cleanly deferred + incremental).
- **P7 is a parallel doc** (no structural gating).
- **The heaviest piece is P4** (N near-identical gate edits) — but each is a tractable single-action pass reusing `ACTION_CAPABILITY`; the design care concentrates in P3+P5 (the safe swap), not P4.

---

## 5. Self-Evaluation

| Dimension | Check | Verdict |
|---|---|---|
| **Independence** | Each piece answerable without reading siblings, except via interfaces? | **PASS** — P1/P2/P7 independent; P3 deliberately depends on P1+P2+P5 (captured, not hidden); P4 on P3 (captured). |
| **Completeness** | Do pieces cover the whole model (SV6)? | **PASS** — schema (P1) + registry (P2) + swap (P3) + enforcement (P4) + backward-compat (P5) + migration (P6) + reconciliation (P7) cover SV6's 7 facets + the 6 flags. |
| **Reassembly** | Pieces + interfaces = the role-authority backend? | **PASS** — add the column (P1) + the registry (P2), redefine compat (P5), swap `capabilities_for` (P3) → /me+UI role-correct; migrate operators→admin (P6) no lockout = Phase 1 done; cut the gates over (P4) = Phase 2; reconcile the finding (P7). |
| **Tractability** | Each piece a single focused pass? | **PASS** with a flag — P4 is N edits (a cluster), but each gated-action cutover is its own focused pass once P3 + `require_capability` exist. |
| **Interface clarity** | All cross-piece flows explicit, no hidden deps? | **PASS** — the assumptions-not-data check pinned the load-bearing hidden coupling (P3-needs-P5-or-it-locks-out-the-gates; P6-needs-the-fallback-active). |
| **Balance** | Complexity roughly proportional? | **FLAG (intended)** — the design care concentrates in P3+P5 (the SAFE swap — the subtle part), while P4 is bulk-but-mechanical (N near-identical edits) and P1/P2/P6/P7 are small. The imbalance is inherent: the hard part is the *safe decoupled swap*, not the volume of gate edits. Flagged so a build budgets care on P3+P5, not P4's count. |
| **Confidence** | Top-down + bottom-up agree on boundaries? | **PASS** — the atoms (the column, the dict, the one re-sourced function, the helper, the redefined predicate, the backfill, the doc) group into P1–P7 the same both directions; the two "don't cut" couplings (P3↔P1/P2 preconditions; P3+P5 ship-together) are explicit. |

**Determination-mechanism check:** the load-bearing runtime determination is "what capabilities does this user have?" — P3's `capabilities_for` re-source IS that determination mechanism (it reads role → registry → set), and P5 supplies its fallback branch. Not presupposed; addressed by P3+P5. PASS.

**Headline for downstream (innovation/critique):** P3 (the SWAP of `capabilities_for`) is the keystone — P1 (schema) + P2 (registry) are its preconditions, and **P5 (backward-compat) is what makes shipping it SAFE without touching the gates** (the hidden coupling: P3-without-P5 = lockout). The 2-phase structure IS the dependency order: Phase 1 {P1→P2→P3+P5+P6} makes the read-side role-correct with no lockout and the gates still working; Phase 2 {P4} cuts the gates over incrementally. The settled structure is the single-swap-point + single-enum + in-code-registry + require_capability + the decoupled cutover + the no-lockout migration; the 6 flags sit inside their pieces and gate nothing structural.
