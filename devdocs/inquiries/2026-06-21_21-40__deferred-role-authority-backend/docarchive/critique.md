# Critique — the deferred role-authority backend

## User Input

`devdocs/inquiries/2026-06-21_21-40__deferred-role-authority-backend/_branch.md` + consume ALL prior outputs. STRUCTURAL+PROCESS layer (the role-authority DESIGN; the BUILD is a downstream option, deferred to first-hire). Evaluate the load-bearing claims, grounding every verdict in REAL code (verified by grep this pass) + the settled findings + solo-founder cold-start. Especially: (1) the single-swap-point [keystone], (2) the backward-compat + the decomposition's hidden-coupling claim [the sharpest — verified factually wrong vs the grep], (3) expand/contract, (4) capability-middle-term + totality, (5) the permanent break-glass, (6) right-sizedness. SURVIVE/REFINE/KILL + landscape + coverage + PROCEED/FLAG/RE-RUN. Save to critique.md.

---

## Code grounding (external anchors — verified this pass by grep)

| Claim referent | Actual code | Bearing |
|---|---|---|
| `capabilities_for` callers | **EXACTLY ONE** non-test caller: `src/routers/auth.py:75` (the `GET /auth/me` endpoint). | C1, C2, C3 |
| `is_operator` callers | `auth.py:80` (the `/me` payload field) + `admin.py:60` (`require_operator` — the **/admin reads** gate, delegates post-R1) + internally by `capabilities_for` (`capabilities.py:77`). | C2, C3 |
| the 5 money-path inline gates | read `settings.OPERATOR_USER_IDS` **DIRECTLY** — `verdict.py:54,91`, `wallet.py:25`, `verification.py:97`, `clarifier_drafts.py:201`, `tasks.py:360` (`if operator.id not in settings.OPERATOR_USER_IDS`). They do **NOT** call `capabilities_for` or `is_operator`. | **C2 (the sharpest)** |
| `User.role` / `ROLE_CAPABILITIES` / `require_capability` | **do not exist** — this is a DESIGN (greenfield for R4's build). | C6 |

These anchors are grepped, not paraphrased → External-Grounding (Failure Mode #9) + Mechanism-Independence satisfied; survivors are `validated`, not `quarantined`.

---

## Phase 0 — Dimensions

| # | Dimension | What it asks | Weight | Extracted from |
|---|---|---|---|---|
| D1 | **Backend-fidelity (blast-radius accuracy)** | Does the claim match the real call-graph (who calls what)? | **CRITICAL** | the code anchors — the project-specific risk axis here is *call-graph accuracy* |
| D2 | **Layer-honesty** (DESIGN-now vs BUILD-now) | Does the claim stay at the design layer without presenting un-built parts as present? | **CRITICAL** | R4's deferred-to-first-hire scope |
| D3 | **Safety (no-lockout / money-path continuity)** | Does any intermediate state risk locking out the operator or mis-gating money? | **CRITICAL** | a money tool — P3/P5/P6 |
| D4 | **Right-sizedness** | Is anything over-abstracted for 4 roles at solo scale? | HIGH | the diamond + sensemaking SHOULDN'T-BE |
| D5 | **Build-divergence-prevention** | Does the model prevent what a plain "build RBAC" gets wrong? | HIGH | the model's value |
| D6 | **Parsimony** | Anything over-built for the design layer? | MED | Elegance default |

**Frame-premise test** (the candidate-space rests on the decomposition's coupling premise). Load-bearing premise: **"the inline gates call `is_operator`/`OPERATOR_USER_IDS`, so swapping `capabilities_for` without P5 locks them out."** What-if-wrong prosecution (constructed independently of the candidates): if the gates read `OPERATOR_USER_IDS` *directly* (not via the swapped function), the swap can't touch them and the whole P5-keeps-the-gates-working story is mis-aimed. **The grep confirms the premise is FALSE** → this prosecution fires and drives C2. (This is the frame-premise test catching an inherited error — exactly its purpose.)

**Dimension validation:** D1 (blast-radius accuracy) is the load-bearing axis — the model's central safety claim rests on a call-graph assertion that the grep tests. D3 (safety) and D5 (value) keep the critique from nitpicking the corrected model. External-anchor present (D1). PASS.

---

## Phase 1 — Fitness landscape

- **Viable:** claims whose call-graph assertions match the grep AND whose design binds to built state / names un-built parts as deferred. (C1, C4, C5, C6.)
- **Boundary:** claims with a *sound design core* resting on an *inaccurate call-graph premise* — they need the premise corrected. (C2 — strong core, false coupling skin; C3 — sound pattern, over-stated coexistence.)
- **Dead:** any claim that would big-bang the money-path gates, or assert a safety property the call-graph contradicts *without correcting it*. (Nothing lands here once C2 is corrected.)
- **Unexplored:** the never-zero-admins invariant (deferred); the DB registry (graduation). Out-of-frame, not gaps.

---

## Phase 2-3 — Adversarial evaluation + verdicts

### C1 — The single-swap-point (M1) — the keystone
- **Prosecution:** "one-function swap, not RBAC" might under-state the work — surely re-sourcing the auth core ripples widely.
- **Defense (D1, external-anchor):** the grep settles it — `capabilities_for` has **exactly one** non-test caller (`auth.py:75`, `/me`). So swapping it makes `/me` (and the UI that reads it) role-correct with **zero** other read-side change. The seam R1 left is real and the blast radius is a *single endpoint*.
- **Collision → SURVIVE (strengthened).** The claim is not under-statement; it's *verified* and even cleaner than stated (one caller, not "the read-side broadly"). The keystone holds: the read-side transition is one function body + a column + a dict. D1 ✓.

### C2 — Backward-compat (P5/M4) + the decomposition's hidden-coupling claim — **the sharpest**
- **Prosecution (D1, external-anchor):** the decomposition's headline coupling — *"P3-without-P5 = LOCKOUT: swapping `capabilities_for` strips the inline gates because they call `is_operator`/`OPERATOR_USER_IDS`"* — is **factually wrong.** The grep shows the **5 money-path gates read `OPERATOR_USER_IDS` directly** (`verdict.py`, `wallet.py`, `verification.py`, `clarifier_drafts.py`, `tasks.py`); they call **neither** `capabilities_for` **nor** `is_operator`. Swapping `capabilities_for` has **zero effect** on them — they keep reading the (still-populated) config. So P5's "redefine `is_operator` so the inline gates keep working" is **mis-aimed**: those gates don't call `is_operator`.
- **Defense:** the *intent* of P5 (no lockout) is right; only its *mechanism/target* is mis-described. The correct call-graph makes the model **safer**, not broken.
- **Collision → REFINE (the model's central correction).** Render the corrected model:
  - **The swap (P3) touches only `/me`** (one caller) — and, because `capabilities_for` stops calling `is_operator` internally after the swap, the only *remaining* `is_operator` consumer is **`admin.require_operator`** (the **/admin reads** gate) + the `/me` field.
  - **The 5 money-path gates are already decoupled** (read the config directly). They are *unaffected* by the swap and keep working until **Phase 2 (P4)** cuts each over to `require_capability` individually.
  - **The real Phase-1 lockout risk is narrow and is only `admin.require_operator`:** if `is_operator` is redefined to *drop* the `OPERATOR_USER_IDS` check **before** the migration backfills roles, then with no one holding a role yet, `/admin` reads 403 the founder. The fix: **keep the fallback in the predicate** — `is_operator(user) = has-any-staff-role OR (user.id in OPERATOR_USER_IDS)` — so `admin.require_operator` passes the founder regardless of migration timing. (This is M5's break-glass doubling as the no-lockout mechanism.)
  - **Constructive output:** correct the decomposition's coupling claim; re-scope P5 to *only* `admin.require_operator`; state explicitly that the money-path gates are already decoupled and carry no Phase-1 risk. D1 ✓ (after correction) D3 ✓.

### C3 — Expand/contract (M3)
- **Prosecution:** given C2, the "both sources coexist via P5's fallback" framing over-states — the money path was never on the swapped source, so there's no coexistence there.
- **Defense:** the expand/contract *pattern* holds and is in fact *more* textbook-correct once corrected: **EXPAND** adds the role read-path (`capabilities_for`→role + `/me`) **without touching the money-path gates** (they stay on the old `OPERATOR_USER_IDS` source — exactly what expand/contract prescribes: the old path is untouched while the new one is added). **MIGRATE** cuts each money-path gate to `require_capability` one at a time. **CONTRACT** narrows `OPERATOR_USER_IDS` to break-glass. The only genuine *coexistence* (two sources for one predicate) is `is_operator` for `admin.require_operator`.
- **Collision → SURVIVE (refined).** Pattern sound; refine the framing — the money-path "coexistence" isn't a fallback juggling act, it's "the old source stays put until its own cutover," which is *cleaner* expand/contract than stated. D5 ✓ (a plain build that didn't see this would couple the swap to the gate rewrite).

### C4 — Capability-middle-term (M2) + totality (M7)
- **Prosecution:** `ROLE_CAPABILITIES ∘ ACTION_CAPABILITY` + `require_capability` is over-abstraction for 4 roles — `require_role` is simpler.
- **Defense:** the composition **reuses the already-built `ACTION_CAPABILITY`** (R3) — half the indirection exists; the sister map is the cheap other half. Gating on the capability (not the role) means re-assigning a role's caps never touches a call-site (real even at 4 roles, and free since it mirrors built code). The **`admin == union` HARD invariant** (admin never silently loses a capability) + **no-orphan SOFT guard** (forward-capability carve-out) are the right invariants — they mirror R3's built `test_gating_model_exhausts_the_capability_vocabulary`.
- **Collision → SURVIVE.** Caveat (D4): the indirection's *payoff* is modest at 4 roles, but its *cost* is near-zero (mirrors built structure), so the right-sizing holds — it's not over-abstraction, it's parity with the action registry. D4 ✓ D5 ✓.

### C5 — The permanent break-glass (M5)
- **Prosecution:** keeping `OPERATOR_USER_IDS` forever is transitional debt dressed up as a feature.
- **Defense (strengthened by C2):** the grep makes it *load-bearing*, not debt — since the money-path gates **already** read `OPERATOR_USER_IDS`, keeping it as break-glass means the founder **retains money-path access via config even if the role data is bad/empty** — a genuine safety property a money tool wants. Test vs *never-zero-admins*: the config break-glass is simpler at solo scale; the invariant is the graduation.
- **Collision → SURVIVE.** **Caveat (D3, pin it):** the break-glass semantics must be **"grants admin when `role is None` / as an additive override," never "overrides a *set* role"** — otherwise a deliberately de-roled ex-admin could retain access via the config list (a security hole). Pin: break-glass is additive for `role is None`, never a re-grant over a set role. D3 ✓.

### C6 — Right-sizedness
- **Prosecution:** no role column, no first hire, solo/points-scale — the whole design is premature.
- **Defense:** R4 was explicitly **deferred to first-hire**; the user opened it (INVESTIGATE-FRONTIER) to *fix the design so the build isn't wrong*. The build is correctly deferred. The design's value (D5): a plain "build RBAC" would (a) inherit the **mis-aimed backward-compat** — "redefine `is_operator` to keep the gates working," missing that the money-path gates don't call `is_operator`, then either leave them on `OPERATOR_USER_IDS` silently or break them on a wrong assumption; (b) big-bang the gates; (c) over-build a generic RBAC. This model prevents all three.
- **Collision → SURVIVE.** DESIGN-now in scope; build deferred. The corrected call-graph (C2) is the single most valuable thing this design adds over a plain build. D2 ✓ D6 ✓.

---

## Phase 3.5 — Assembly check

After C2's correction the model is *sharper*, not weaker. The innovation's emergent — **"one reversible pivot guarded by a permanent break-glass"** — SURVIVES and is strengthened:

- The **pivot is even more isolated** than claimed: `capabilities_for` has a **single caller** (`/me`), so the read-side swap is a one-endpoint change.
- The **money-path gates are pre-decoupled** (read the config directly), so EXPAND is pure-additive (textbook expand/contract — the old path is untouched) and MIGRATE is N independent, individually-reversible cutovers.
- The **break-glass is more load-bearing** than a mere safety net: it is the *money-path's continuity source* during the entire transition (the gates literally read it), and the founder's permanent recovery path.
- The **only Phase-1 care** collapses to one thing: keep `is_operator`'s `OPERATOR_USER_IDS` fallback so `admin.require_operator` never 403s the founder mid-migration.

**Assembly verdict: SURVIVE (sharpened).** The corrected one-liner for routelister/finding: **R4 is a one-caller read-side pivot (`capabilities_for`→role) over pre-decoupled money-path gates that migrate individually, guarded by a permanent config break-glass that doubles as the money-path's continuity source — not "build RBAC."**

---

## Phase 4 — Coverage, convergence, signal

**Coverage map:** all 6 claims + the assembly evaluated against the critical dimensions (D1/D2/D3) + the high dimensions (D4/D5). The decomposition's coupling premise was tested by the frame-premise prosecution and **corrected** (the grep is the external anchor). Out-of-frame regions (never-zero-admins, DB registry) excluded deliberately.

**Landscape stability:** STABLE after one correction — C2 moved the model from "boundary (false-premise coupling)" to "viable (corrected, narrower coupling)"; all other claims viable. No oscillation.

**Convergence:** clean SURVIVEs (C1, C4, C5, C6 + the sharpened assembly); the one REFINE (C2) is the headline correction and it *strengthens* the model; C3 is a framing refinement. Decreasing new information.

**Signal: PROCEED (TERMINATE the critique loop).** The role-authority model SURVIVES, sharpened. Refinements: **(R1)** correct the hidden-coupling claim — the money-path gates read `OPERATOR_USER_IDS` *directly* and are unaffected by the swap; re-scope P5's `is_operator` redefinition to `admin.require_operator` only; **(R2)** state EXPAND as pure-additive (the money path's old source is untouched until its own Phase-2 cutover); **(R3)** pin the break-glass semantics (additive for `role is None`, never overrides a set role).

---

## Convergence Telemetry

- **Dimension coverage:** 6 dimensions (3 critical, 2 high, 1 med); D1 (blast-radius accuracy) carried the load and discriminated (C2 boundary→viable vs C1/C4/C5/C6 viable).
- **Adversarial strength:** STRONG — the prosecution landed a *code-grounded factual correction* on C2 (the decomposition's coupling claim is wrong vs the grep), not a nitpick; defenses recovered the design cores; collisions resolved to REFINE/SURVIVE (purpose-fitness: the C2 defect is absorb-the-fix — correct the premise — not replace-the-frame; the model's intent was right).
- **Landscape stability:** STABLE (one premise correction).
- **Clean SURVIVE exists:** YES (C1, C4, C5, C6 + the sharpened assembly).
- **External grounding:** PRESENT (grep cited — `auth.py:75`, the 5 inline gates, `admin.py:60`). Mechanism-independence: **validated**.
- **Failure modes checked:** not Rubber-Stamping (a real code-grounded correction on C2); not Nitpicking (the correction is on a CRITICAL dim D1 and *strengthens* the model, and D5 credited its value); not Wrong-Dimensions / Axis-Absence (the blast-radius/call-graph axis = D1 was explicitly constructed — the exact plane where the decomposition's claim failed; the frame-premise test fired and caught it); not External-Grounding-Absence (grep cited). None observed.
- **Overall: PROCEED** — sufficient coverage + convergence on the one corrective + clean survivors; hand R1/R2/R3 + the sharpened assembly to Routelister.
