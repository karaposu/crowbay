# Surfacing — Administrative member roles

## User Input

> Territory: `_branch.md` for this inquiry. DUAL case, MEANING layer (the role model; RBAC implementation excluded). (1) ARTIFACT — the existing auth concepts: the flat `OPERATOR_USER_IDS` + `require_operator` across the gated endpoints; the User model (no role column; launcher/jumper-as-action); the dashboard authorities the roles partition; the maker-checker seam; adjacent task-admission gates. (2) POSSIBILITY — the role-model space: the 3 admin role essences + member; axis A (authority-partition over a hierarchy); axis B (admin-access vs participation orthogonal); the 7 meaning-gaps; the money-sensitivity gradient. Center: role essences + axis A + axis B + the gaps. Save surfacing.md.

- **Mode:** dual — `artifact` (existing auth code) + `possibility` (role-model space). **Entry:** signal-first.
- **Purpose (bias):** clarify what the admin roles ARE — essences, boundaries, the hierarchy, the two-axes — resolving the given definitions' overlaps/gaps, grounded in the existing flat operator gate.

---

## WORKSPACE (surfaced items, relevance-tagged)

Levels: **core** (defines a role/boundary/axis) · **sub** (a component) · **side** (grounding) · **umbrella** (kept under uncertainty).

### Region A — ARTIFACT: the flat operator gate today (what the roles REPLACE)
- **A1 · `OPERATOR_USER_IDS` — the ONE flat admin tier** — `core` / HIGH. A config list of user-ids; the system's *only* administrative concept. There is NO admin/operator/moderator distinction today — every gated action requires the same single "is an operator" check. The role model SPLITS this one tier into three.
- **A2 · `require_operator` repeated across endpoints** — `core` / HIGH. The gate appears in `routers/admin.py` (reads), `tasks.py` (verdict / cancel / sweep), `wallet.py` (faucet), `verification.py` (verify/reject), `clarifier_drafts.py` (held-draft resolution). Every one of these is a place a ROLE check will replace the flat check — the partition's attach-points.
- **A3 · the maker-checker SEAM** — `core` / HIGH. The structural finding already named `require_operator(op, action)` — the parametrized gate where roles attach. The role model is what gives `action` its meaning (which role may do which action).

### Region B — ARTIFACT: the User model + the launcher/jumper-as-action fact
- **B1 · no role column on User** — `sub` / HIGH. `db/models/user.py` has no role/permission field; the only privileged concept is the external `OPERATOR_USER_IDS`. A stored admin-role is genuinely absent (the structural layer adds it).
- **B2 · launcher/jumper are ACTIONS, not roles** — `core` / HIGH. The User docstring says "one account can act as both Launcher and Jumper; role is per-action." A user *launches* a task (owns it) or *jumps* on one — there is no stored "launcher"/"jumper" role. **This grounds axis B:** participation is per-action; administrative-access would be a stored role — two different things.

### Region C — ARTIFACT: the authorities the roles must partition
- **C1 · the money authorities** — `core` / HIGH. ADD-MONEY (`faucet`) · APPROVE-RELEASE (the G1 release authority, designed) · RESOLVE-DISPUTE (the reverse authority, designed). These MOVE or CREATE money — the highest-trust actions.
- **C2 · the work/content authorities** — `core` / HIGH. VERIFY-PROOF (the proof verdict `rule_jump` — "did the jumper do the task?") · EXTRACT-ATTRIBUTES (R3) · FLAG-TASK / APPROVE-TASK (task admission — NOT built). These judge WORK/CONTENT, not money.
- **C3 · EDIT/CANCEL TASK** — `sub` / MED. cancel exists; task-EDIT is NOT built. The user assigns "edit tasks" to the operator.
- **C4 · the READ authority** — `sub` / HIGH. overview/users (see money + activity). The user gives admin "see total money"; reads may be the broadest-shared authority.
- **C5 · built-vs-unbuilt note** — `side` / HIGH. Built: read, faucet, verify, extract, cancel. Designed-not-built: release, dispute. NOT-designed: task-edit, flag-task, approve-task (moderator's task-admission). So the moderator's task-authorities are partly NEW.

### Region D — ARTIFACT: adjacent task-admission gates (relevant to moderator)
- **D1 · the clarifier ToS gate** — `sub` / MED. `OPERATOR_USER_IDS` also gates held-draft resolution (`clarifier_drafts.py`); `CLARIFIER_TOS_KILLED_ROWS` kills ToS-violating categories. This IS a task-admission/moderation concept already — moderator's "approve/flag tasks" likely lands here.
- **D2 · launcher's own task-gates** — `side` / MED. `accept_jumpers_manually` + `launcher_review` on Task are the LAUNCHER's gates (the launcher curates their own jumpers) — DISTINCT from a moderator's platform-level task-approval. (A gap-clarifier: launcher-review ≠ moderator-review.)

### Region E — POSSIBILITY: the three role essences + member [CORE]
- **E1 · ADMIN** — `core` / HIGH. sees total platform money · adds money (faucet) · "full access to anything including DB." The top of the trust ladder.
- **E2 · OPERATOR** — `core` / HIGH. approves releases of money · edits tasks. The MONEY-execution tier (below admin).
- **E3 · MODERATOR** — `core` / HIGH. flags tasks for further check · approves tasks · approves jumper work. The WORK/CONTENT tier (no money authority named).
- **E4 · MEMBER** — `core` / HIGH. launcher or jumper — "thats all." The non-administrative default.

### Region F — POSSIBILITY: Axis A — the authority partition over a hierarchy [CORE]
- **F1 · the who-can-do-what matrix** — `core` / HIGH. roles × authorities: admin{read,add-money,+everything}, operator{release, edit-task, dispute, read}, moderator{verify-proof, approve/flag-task, extract?, read}, member{none}. The partition is the deliverable's core.
- **F2 · strict-ladder vs overlapping-sets** — `core` / HIGH. Is it admin ⊇ operator ⊇ moderator (each higher does all lower)? Or overlapping sets with a separation? **Tension surfaced:** a strict ladder would let an operator also verify work — but maker-checker WANTS verify (moderator) and release (operator) to be DIFFERENT people. So the hierarchy may NOT be purely strict at the operator/moderator boundary.

### Region G — POSSIBILITY: Axis B — the two orthogonal axes [CORE]
- **G1 · administrative-access ⟂ marketplace-participation** — `core` / HIGH. The admin ladder (admin/operator/moderator) is a DIFFERENT axis from participation (launcher/jumper). One user can be an operator AND launch tasks. The model must keep them separate (a stored admin-role; participation per-action).
- **G2 · do admin-roles even touch the marketplace?** — `sub` / MED. Are admin-roles PLATFORM-STAFF (they administer, they don't participate) or can-also-participate? (e.g., should an operator be allowed to launch/jump — conflict-of-interest? Or is that fine at solo scale?) An open boundary.

### Region H — POSSIBILITY: the 7 MEANING-GAPS (the given definitions' open boundaries) [CORE — CENTERED]
- **H-a · moderator "approve jumper work" vs the EXISTING proof-verdict** — `core` / HIGH. Is "approve jumper work" the SAME action as the proof verdict (`rule_jump` verify)? If yes, **moderator OWNS the verify authority** (not the operator) — and the natural split is *moderator verifies WORK → operator releases MONEY* (the maker-checker separation made concrete). Load-bearing.
- **H-b · "approve tasks / flag tasks"** — `core` / HIGH. moderator as the TASK-ADMISSION / content-moderation authority (ToS/quality) — relates to D1 (the clarifier ToS gate), distinct from D2 (launcher's own review). Is moderator the platform's task-gatekeeper?
- **H-c · admin "full DB access including anything"** — `core` / HIGH. Is this a DASHBOARD role, or an OUT-OF-BAND superuser (psql/infra) the app can't grant? Likely: the app-role "admin" = full dashboard + money-visibility + funding + everything-below; the *DB/infra superuser* is a separate, non-app concern that shouldn't live in the RBAC.
- **H-d · strict hierarchy?** — `core` / HIGH (links F2). Can admin do operator+moderator actions (likely yes)? Can operator verify work (maker-checker says NO — keep verify/release separate)? The containment is not uniform.
- **H-e · where does flat `OPERATOR_USER_IDS` map?** — `sub` / HIGH. Today's single tier = the founder doing everything = effectively ADMIN (all three at once). The migration: founder→admin; sub-admins→operator/moderator.
- **H-f · is "member" a stored role or the absence?** — `sub` / MED. Given B2 (launcher/jumper are actions), "member" = a user with NO admin role (the default), not a stored "member" role.
- **H-g · the MONEY-SENSITIVITY gradient** — `core` / HIGH. admin (create/see all money) > operator (move money: release + dispute) > moderator (touch WORK only: verify + task-approval, NO money) > member (none). The trust ladder is MONEY-centric — moderator is the "no money power" tier.

### Region I — POSSIBILITY: the trust/money gradient as the ordering principle
- **I1 · trust = money-power** — `sub` / HIGH. The natural ordering principle behind the ladder: the more money-power a role has, the more trust it requires. admin(creates money) > operator(moves money) > moderator(no money, only work) > member. This explains WHY the roles are ordered as they are (not arbitrary).
- **I2 · least-privilege as the design driver** — `side` / MED. Each role gets the MINIMUM authority for its job (a moderator never needs to move money; an operator never needs to fund the platform) — bounding the blast radius of a rogue/compromised sub-admin.

---

## THIN ARTIFACT

### Traversal Trace

| # | Region | Item id(s) | Verdict | Conf | Note | Recency |
|---|---|---|---|---|---|---|
| 1 | A flat-gate | A1 OPERATOR_USER_IDS; A2 gate-sites; A3 maker-checker-seam | core×3 | HIGH | one flat tier the roles SPLIT | fs / this-session |
| 2 | B User-model | B1 no-role-column; B2 launcher/jumper-as-action | sub,core | HIGH | grounds axis B (participation per-action) | fs |
| 3 | C authorities | C1 money; C2 work/content; C3 edit-task; C4 read; C5 built-vs-unbuilt | core,core,sub,sub,side | HIGH | what the roles partition | fs |
| 4 | D adjacent-gates | D1 clarifier-ToS; D2 launcher-review | sub,side | MED | moderator's task-authority lands near D1 | fs |
| 5 | E role-essences | E1 admin; E2 operator; E3 moderator; E4 member | core×4 | HIGH | the given definitions | none |
| 6 | F axis-A | F1 matrix; F2 ladder-vs-sets | core,core | HIGH | the partition + the hierarchy tension | none |
| 7 | G axis-B | G1 orthogonal-axes; G2 staff-vs-participant | core,sub | HIGH | admin-access ⟂ participation | none |
| 8 | H gaps | H-a verify-ownership; H-b task-admission; H-c admin-DB; H-d strict?; H-e flat-maps; H-f member; H-g money-gradient | core×5,sub,sub | HIGH | CENTERED — the open boundaries | none |
| 9 | I gradient | I1 trust=money-power; I2 least-privilege | sub,side | HIGH | the ordering principle | none |

### State Summary

- **Territory echo:** the existing auth code (the flat operator gate + the User model + the authorities + adjacent gates) ∪ the role-model space (essences + the two axes + the gaps), meaning layer.
- **Purpose echo:** clarify the admin roles' essences + boundaries + hierarchy + the two-axes, resolving the given definitions' overlaps/gaps.
- **Coverage map:**
  - A/B/C/D (what exists) — **confirmed** (the model replaces ONE flat tier; participation is per-action; the authorities + adjacent gates are known).
  - E (essences) — **confirmed** (the 3 roles + member, as given).
  - F/G (the two axes) — **confirmed + CENTERED** (the partition + the hierarchy tension; the orthogonality).
  - H (the 7 gaps) — **confirmed + CENTERED** (the load-bearing boundaries handed to sensemaking).
  - I (the gradient) — **scanned** (the ordering principle: trust = money-power).
- **Confirmed-absent (in code):** any admin/operator/moderator distinction (one flat tier today); a role column on User; task-edit / flag-task / approve-task authorities (moderator's task-powers partly new); an app concept of "full DB access" (that's infra, not app).
- **Concept-names:** flat-operator-tier-to-split · launcher/jumper-as-action · authority-partition-matrix · strict-ladder-vs-separation · admin-access⟂participation · moderator-owns-verify(work) · operator-owns-release(money) · maker-checker-separation(verify≠release) · task-admission-authority · admin-app-role-vs-infra-superuser · money-sensitivity-gradient(trust=money-power) · member-as-absence-of-role.
- **Recency:** A–D reference real files (fs); E–I are role-model candidates (`source:none`).
- **Frontier flags (for sensemaking):**
  - F-1 (CENTER): resolve the AUTHORITY PARTITION (axis A) — the who-can-do-what matrix + the hierarchy shape (strict-ladder vs separation-of-duties), especially the **operator/moderator boundary** (verify vs release).
  - F-2: resolve the key gaps — H-a (does moderator OWN the verify/work-approval authority, leaving operator the money-release?), H-b (moderator = task-admission?), H-c (admin app-role vs infra-superuser), H-g (the money-sensitivity gradient as the ordering).
  - F-3: resolve axis B (G1/G2) — admin-roles as stored vs participation per-action; whether admin-staff may also participate (conflict-of-interest).
  - F-4: resolve the small ones — H-e (flat→3-role migration; founder=admin), H-f (member = absence of admin role).
- **Workspace-populated:** {populated: true, populated-at: 2026-06-21_10-42, extent: Regions A–I read into attention with per-item tags}.

### Telemetry

- Mode: dual (artifact + possibility); entry: signal-first.
- Cycles: 9 regions; items ~34; tags — core: 19, sub: 11, side: 4, umbrella: 0.
- Sub-phase (boundary-discovery): not fired (explicit-bounded).
- Convergence: territory swept at role-model resolution; no item filtered under uncertainty.
- Workspace-overload: not triggered.
- Failure modes checked: Missed-relevance (mitigated via the H-region gap sweep), Interpretive-overstep (avoided — the gaps surfaced as OPEN, NOT resolved; e.g. H-a's verify-ownership is posed, not decided — sensemaking resolves), Purpose-loss (role-model purpose held), Recency-bias (role candidates correctly source:none).
- items_with_mtime: ~13 (A–D); items_without_mtime: ~21 (E–I).

**Self-assessment verdict: PROCEED** — the role-model space is surfaced with the flat-tier-to-split grounding clear, the two axes centered, and the 7 meaning-gaps isolated (esp. H-a moderator-owns-verify and H-g the money-gradient — which together hint at a clean verify-work/release-money separation). Resolution is correctly handed to sensemaking via sharp frontier flags.
