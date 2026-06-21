# Decomposition — Administrative member roles (the model's structure)

## User Input

> Consume sensemaking.md + surfacing.md. MEANING layer — decompose the CONCEPTUAL STRUCTURE of the role model (NOT the RBAC build). The whole (SV6): the money-sensitivity DIAMOND (admin platform / operator money + moderator work as disjoint siblings / member) whose operator/moderator split realizes maker-checker, on two orthogonal axes, admin-DB = infra-out, founder=admin bootstrap. Produce coupling map / question-tree / interface map / dependency order. Surface the hidden coupling (maker-checker⟂shape; partition⟂role-set+ordering; admin-scope⟂reality; two-axes mostly independent but conflict-of-interest couples back). Distinguish SETTLED vs the OPEN policy-decisions; show where each open sits + what it gates.

**Decomposing a MEANING model** — pieces are meaning-questions ("what must the model commit about X?"), verification = "the meaning is fixed when…". No RBAC schema (next layer).

---

## Step 1 — Coupling Topology (the coupling map)

**Pieces:** P1 role-set · P2 ordering-principle (money-power) · P3 authority-partition · P4 hierarchy-shape (diamond) · P5 maker-checker-realization · P6 two-axes · P7 admin-scope (app vs infra) · P8 bootstrap/migration.

**Coupling readings (change-A → change-B?):**

| Pair | Strength | Why |
|---|---|---|
| **P5 maker-checker ↔ P4 shape (disjoint-siblings)** | **STRONG — the headline** | The separation-of-duties EXISTS only because operator/moderator are disjoint (a strict ladder where operator ⊇ moderator would let one person verify AND release → the maker-checker evaporates). Change the shape to a ladder and the maker-checker breaks. |
| **P3 partition → P1 role-set** | **STRONG** | You cannot map authorities to roles before the roles exist. |
| **P3 partition → P2 ordering** | **STRONG** | The money-power ordering is *what decides* the partition (who gets money authorities vs work vs none). |
| **P5 maker-checker → P3 partition** | **STRONG** | The separation is realized by the specific assignment (verify→moderator, release→operator) — a partition fact. |
| **P2 ordering → P4 shape** | **MODERATE** | The money-power ordering shapes the diamond (admin top by money-creation; the money/work middle; member base). |
| **P7 admin-scope ↔ external reality** | **STRONG (constraint)** | "App-role, not infra-superuser" is forced by the fact the app can't grant psql/SSH — a coupling to reality, not a free design choice. |
| **P6 two-axes ↔ everything** | **WEAK (orthogonal by construction)** | Administrative-access ⟂ participation is independent — EXCEPT the conflict-of-interest decision, which couples axis B back to P3 (may an operator act on their OWN task?). |
| **P8 bootstrap → P1** | **MODERATE** | "Founder = admin; member = absence" presupposes the role-set exists. |

**Clusters & valleys:**
- **Foundation peak:** P1 (role-set) + P2 (ordering-principle) — everything rests on them.
- **The core cluster (peak):** P3 (partition) + P4 (shape) + P5 (maker-checker) — tightly interwoven (the partition + the disjoint shape + the separation are three views of the model's heart).
- **Low-coupling (clean cuts):** P6 (two-axes), P7 (admin-scope), P8 (bootstrap) — each separable.
- **The one cross-cluster bridge:** the conflict-of-interest decision links P6 (axis B) to P3 (the partition) — the place the otherwise-orthogonal axes touch.

**The OPEN policy-decisions** are LOCATED on pieces: conflict-of-interest @ P6 (the axis-B↔partition bridge) · enforced-vs-allowed separation @ P5 (maker-checker) · KYC-extract tier @ P3 (partition) · read-tiering @ P3 (partition).

---

## Step 2 — Boundaries (top-down)

- **P1 · Role-set** — the 4 role essences (admin/operator/moderator/member). Foundation.
- **P2 · Ordering principle** — money-power / least-privilege. Foundation.
- **P3 · Authority-partition** — the roles × authorities matrix.
- **P4 · Hierarchy-shape** — the diamond (admin ⊇ both; operator/moderator disjoint).
- **P5 · Maker-checker realization** — moderator-verifies → operator-releases.
- **P6 · Two-axes** — administrative-access ⟂ participation.
- **P7 · Admin-scope** — app-role vs infra-superuser-out.
- **P8 · Bootstrap/migration** — founder=admin; flat→roles; member=absence.

---

## Step 3 — Validate Boundaries (bottom-up)

Irreducible atoms and where they land:
- "moderator approves work; operator releases money" → P3 (the assignment) + P5 (the separation it realizes) ✓.
- "admin is on top" → P2 (money-power ordering) + P4 (shape) ✓.
- "a user launches a task" (participation) → P6 (axis B; per-action) ✓.
- "the app can't grant DB access" → P7 ✓.
- "the founder is the first admin" → P8 ✓.

**Disagreement check:** the P3/P4/P5 cut is the one to watch — partition, shape, and maker-checker are nearly one concept. Validation: they answer different meaning-questions (P3: "who can do what?"; P4: "how do the roles contain each other?"; P5: "what fraud-control does the shape buy?"). Shared core, distinct concerns → real boundaries, carried as interfaces I-1/I-2. Confidence HIGH on all other boundaries.

---

## Step 4 — Question Tree (pieces as meaning-questions + verification)

**P1 — Role-set.** *What are the four roles and each one's essence?*
- ✓ SETTLED: admin=PLATFORM, operator=MONEY, moderator=WORK, member=participation(no admin role).
- Verify: [ ] each role's one-line essence stated; [ ] member defined as the *absence* of an admin role (launcher/jumper per-action).

**P2 — Ordering principle.** *Why are the roles ordered as they are?*
- ✓ SETTLED: money-power (trust = money-sensitivity); least-privilege.
- Verify: [ ] the ordering named as money-power (admin creates > operator moves > moderator none > member); [ ] least-privilege stated as the driver.

**P3 — Authority-partition.** *Who (which role) may do what (which authority)?*
- ✓ SETTLED (core): admin{see-total-money, faucet, +below}; operator{release, dispute, edit-task}; moderator{verify-proof, approve/flag-task, extract}; member{participate}.
- ◐ OPEN: **KYC-extract tier** (moderator-as-work vs higher-for-PII); **read-tiering** (total-money admin-only vs role-scoped worklists).
- Verify: [ ] the matrix per authority; [ ] moderator has NO money authority; [ ] the two OPEN cells (extract, reads) marked as located decisions.

**P4 — Hierarchy-shape.** *How do the roles contain one another?*
- ✓ SETTLED: a DIAMOND — admin ⊇ (operator ∪ moderator); operator/moderator DISJOINT (money vs work); member base.
- Verify: [ ] admin-dominates-both stated; [ ] operator/moderator declared disjoint (NOT a ladder); [ ] the "why disjoint" (= P5) cross-linked.

**P5 — Maker-checker realization.** *What fraud-control does the shape buy?*
- ✓ SETTLED: moderator approves WORK → operator releases MONEY = separation of duties (two roles, two people).
- ◐ OPEN: **enforced-vs-allowed** — MUST verify and release be different people (hard separation), or just CAN they (admin/one person may do both at solo scale)?
- Verify: [ ] the separation stated; [ ] its dependence on P4's disjointness stated; [ ] enforced-vs-allowed marked as a located decision.

**P6 — Two-axes.** *How does administrative-access relate to marketplace-participation?*
- ✓ SETTLED: orthogonal — admin-role is a stored standing grant; launcher/jumper are per-action; a user may hold both.
- ◐ OPEN: **conflict-of-interest** — may admin-staff participate at all, and may they act on their OWN tasks?
- Verify: [ ] the two axes named + declared independent; [ ] conflict-of-interest marked as the located decision that bridges axis B back to P3.

**P7 — Admin-scope.** *What does admin's "full DB access" mean in the model?*
- ✓ SETTLED: the app-role admin = full *dashboard* power + see/fund all money + dominates below; the infra-superuser (psql/SSH) is the founder's out-of-band reality, OUTSIDE the app RBAC.
- Verify: [ ] admin-as-app-role stated; [ ] infra-superuser explicitly excluded from the role model (a real-world fact, not a permission).

**P8 — Bootstrap/migration.** *How does the model start, from today's flat tier?*
- ✓ SETTLED: the founder (today's `OPERATOR_USER_IDS`) becomes admin; sub-admins later get operator/moderator; at least one admin must exist.
- Verify: [ ] founder=admin at migration; [ ] the bootstrap requirement (≥1 admin) stated.

---

## Step 5 — Interface Map (what flows between meaning-pieces)

| Interface | Source → Target | What flows | Dir |
|---|---|---|---|
| **I-1 (HEADLINE)** | P4 shape → P5 maker-checker | the disjointness — the separation EXISTS only because operator/moderator are disjoint. *Assumption coupling:* break the shape (ladder) and P5 silently dies. | one-way |
| **I-2** | P1 role-set + P2 ordering → P3 partition | the roles + the money-power principle that the matrix is built from | one-way |
| **I-3** | P3 partition → P5 maker-checker | the specific verify→moderator / release→operator assignment that realizes the separation | one-way |
| **I-4** | P2 ordering → P4 shape | the money-power ordering that gives the diamond its top (admin) and middle (money/work) | one-way |
| **I-5 (CONSTRAINT)** | external reality → P7 admin-scope | "the app can't grant infra" forces app-role-not-superuser — a constraint, not a choice | one-way |
| **I-6 (the bridge)** | P6 two-axes (conflict-of-interest) → P3 partition | the conflict-of-interest decision is where the orthogonal participation axis touches the partition (may an operator act on their own task) | bidirectional |
| **I-7** | P1 role-set → P8 bootstrap | "founder=admin / member=absence" presupposes the role-set | one-way |

**Assumptions-not-data check (hidden coupling hunt):**
- I-1 is the load-bearing hidden coupling: a reader could treat the hierarchy-shape (P4) and the maker-checker (P5) as independent design choices and "simplify" to a strict ladder — silently destroying the fraud-control. The model must state that the disjointness IS the maker-checker.
- I-6: the two-axes look fully independent, but the conflict-of-interest policy is the one place they couple — easy to miss.

---

## Step 6 — Dependency Order

1. **P1 (role-set) + P2 (ordering principle)** — the two foundations (parallel).
2. **P4 (shape)** — depends on P1 + P2 (I-4).
3. **P3 (partition)** — depends on P1 + P2 (I-2).
4. **P5 (maker-checker)** — depends on P4 (I-1) + P3 (I-3).
5. **P6 (two-axes) · P7 (admin-scope) · P8 (bootstrap)** — independent; resolve in parallel.

**Open-decision resolution order:** the partition decisions (KYC-extract, read-tiering @ P3) and the separation decision (@ P5) and the conflict-of-interest (@ P6) are all *leaf* policy choices — none gates another (they're independent refinements on settled pieces). No circular dependencies.

**For the finding's onward use:** the SETTLED core (P1–P5 + P7 + P8) is ready to hand to the structural (RBAC) layer; the 4 OPEN policy-decisions are the user's calls, located on their pieces.

---

## Step 7 — Self-Evaluation

| Dimension | Verdict | Note |
|---|---|---|
| **Independence** | PASS | Each piece answers a distinct meaning-question; the tight P3/P4/P5 core is made explicit via I-1/I-2/I-3. |
| **Completeness** | PASS | P1–P8 cover the whole SV6 model (roles · ordering · partition · shape · maker-checker · two-axes · admin-scope · bootstrap); the 4 OPEN decisions located on pieces. |
| **Reassembly** | PASS | Pieces + interfaces reconstruct the diamond: a role-set (P1) ordered by money-power (P2), partitioned (P3) into a disjoint-sibling diamond (P4) that realizes maker-checker (P5), orthogonal to participation (P6), with admin scoped to the app (P7) and a founder bootstrap (P8). |
| **Determination-mechanism check** | PASS | The one "runtime determination" — which role a user holds — is a P1/P8 fact (a stored grant), not presupposed; participation-per-action (P6) is the other determination, owned by axis B. |
| **Balance** | PASS | The core cluster (P3/P4/P5) is the bulk — correctly, it's the model's heart; P1/P2/P6/P7/P8 are lighter. Not imbalance-by-artifact. |
| **Interface clarity** | PASS | 7 interfaces explicit; the headline hidden coupling (I-1 maker-checker⟂shape) + the bridge (I-6 conflict-of-interest) named. |
| **Confidence** | HIGH (all boundaries agree) | The P3/P4/P5 cut is the one watched, carried as I-1/I-2/I-3. |

**Self-assessment: PASS (3 minimum + 7 full).** The model decomposes into a foundation (role-set + money-power ordering), a tightly-coupled core (partition + diamond-shape + maker-checker — where the headline hidden coupling I-1 lives: the maker-checker EXISTS only because the shape is disjoint-siblings), and three independent pieces (two-axes, admin-scope, bootstrap). The four OPEN policy-decisions are leaf choices located on their pieces (conflict-of-interest@two-axes, separation@maker-checker, KYC-extract + read-tiering@partition), none gating another — the SETTLED core is ready to hand to the structural RBAC layer.
