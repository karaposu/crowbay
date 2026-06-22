# Critique — Dashboard UI design (separate web page)

## User Input

`devdocs/inquiries/2026-06-21_17-00__dashboard-ui-design/_branch.md` + consume ALL prior outputs (surfacing/sensemaking/decomposition/innovation). STRUCTURAL layer (the UI IA; backend settled, frontend BUILD deferred — greenfield). Evaluate the load-bearing claims of the UI model, grounding every verdict in REAL code + settled findings + the solo-founder cold-start reality. Especially: (1) the unified-index/typed-detail reconciliation, (2) capability-driven UI vs the un-built registry [sharpest], (3) inbox-is-primary + two-zero-surface, (4) ship-all-now/scope-later vs the real gate, (5) staff-only/no-signup vs `/auth/register` [verify the endpoint], (6) right-sizedness. SURVIVE/REFINE/KILL + landscape + coverage + PROCEED/FLAG/RE-RUN. Save to critique.md.

---

## Code grounding (external anchors — verified this pass)

| Claim referent | Actual code | Bearing |
|---|---|---|
| The role-gate | `OPERATOR_USER_IDS: list[int] = []` (`config.py:95`), checked by `require_operator(operator)`: `if operator.id not in settings.OPERATOR_USER_IDS` (`admin.py:56-57`; same pattern in `verdict.py`, `wallet.py`, `verification.py`, `clarifier_drafts.py`). **No `require_role`, no `User.role`, no "all" role.** A flat allow-list of integer IDs — binary in/out, zero role distinction. | C2, C4 |
| An "action→role registry" | **Does not exist.** `clarifier_registry` = the clarifier check-catalog (clarification prompts). `clarifier.py` `CapabilityRead` = the clarifier-backend feature-flag (`CLARIFIER_BACKEND != "off"`). `extraction_capabilities` JSON column = attribute/proof capabilities. **None is a staff-authority action→role registry.** | C2 |
| `/auth/register` | `@router.post("/register", response_model=TokenPair, status_code=201)` → `def register(body, request, db)` — **no auth dependency; OPEN public registration** (`auth.py:33-34`). Full public suite alongside: `login`, `refresh`, `verify_email`, `request_password_reset`, `reset_password`. | C5 |
| The `/admin` worklist rows | Typed + heterogeneous: verdict-row (proof_id/captured_at/mime/byte_size + `/recording` stream), extraction-row (proofs), release-row (amount). Three independent typed endpoints. | C1 |

These anchors are quoted, not paraphrased → the External-Grounding (Failure Mode #9) and Mechanism-Independence requirements are satisfied; survivors are `validated`, not `quarantined`.

---

## Phase 0 — Dimensions (extracted from sensemaking + the project's designed-not-built risk axis)

| # | Dimension | What it asks | Weight | Extracted from |
|---|---|---|---|---|
| D1 | **Backend-fidelity** | Does the claim bind to what is BUILT, or assume un-built backend presented as present? | **CRITICAL** | C4/C5 (API bindings) + the code anchors |
| D2 | **Layer-honesty** (DESIGN-now vs BUILD-now) | Does the claim stay at the design layer (fix the target) without smuggling a build dependency in as a present fact? | **CRITICAL** | P1 (mirror, don't reinvent) + the right-sizedness ask — *the project-specific risk axis (the recurring "designed-not-built" trap)* |
| D3 | **Seam-realism** | Does the now/later seam actually work against the real gate, or is it imagined? | HIGH | C5/K4/P2 (ship-all-now/scope-later) |
| D4 | **IA-coherence** | Does the structure hold (unify-index/typed-detail; inbox-centric + board-alert without contradiction)? | HIGH | C2 (two faces) + K2/K3 |
| D5 | **Build-divergence-prevention** | Does the model prevent what a literal build gets WRONG (N pages / merged endpoint / role-string drift / inherited open register)? — *the model's value* | HIGH | the decomposition's anti-patterns |
| D6 | **Parsimony** | Anything over-built for the design layer / solo scale? | MED | P3 + Elegance default |

**Frame-premise test** (the candidate-space rests on inherited commitments — the sensemaking model + settled findings). Load-bearing premises + what-if-wrong:
- **P-a "the dashboard is staff-only (members = TG)."** If wrong (members get web access), the no-signup + staff-scoped IA breaks. Surfacing evidence: an OPEN `/auth/register` *hints* a web-member-auth already exists → tested in C5.
- **P-b "the role-gate seam is real (User.role is coming)."** If wrong (solo founder forever / the gate never grows a role model), all role-scoping design is dead weight → tested in C4 + C6.
- **P-c "the work is queue-shaped (two faces are the right top structure)."** Grounded: the built worklist endpoints ARE queues → premise holds; not separately prosecuted.

**Dimension validation:** D1+D2 are the critical axes (the grounding + the designed-not-built trap — exactly where the args predicted over-reach). D5 captures the model's *value* (not just its risks) → prevents Nitpicking. External-anchor dimension present (D1) → the code must be cited, not argued-about. PASS.

---

## Phase 1 — Fitness landscape

- **Viable region:** claims that are *design-layer commitments* binding to *built* endpoints OR honestly naming un-built parts as deferred seams. (C1 index-design, C3 two-faces, C6 right-sizing live here.)
- **Boundary region:** claims whose *design core is sound* but which *overstate the present backend* — they need the present-tense corrected + the un-built dependency named. (C2, C4, C5 live here — strong cores, false-present-tense skins.)
- **Dead region:** any claim that would force the rejected merged-queue ENDPOINT, hardcode role-strings, or assert a security property the code contradicts *without flagging it*. (Nothing lands here once refined — but C5-unrefined grazes it.)
- **Unexplored:** the member-web-portal (deliberately OUT — separate app); the design-kit/framework choice (correctly a build-time open flag). Topologically: OUT-of-frame, not gaps.

---

## Phase 2-3 — Adversarial evaluation + verdicts

### C1 — Unified-index / typed-detail reconciliation (M1) — the load-bearing IA claim
- **Prosecution:** the client-side merge over 3 heterogeneous typed endpoints *relocates* the heterogeneity the structural finding rejected — different row shapes, different sort keys (captured_at vs amount-age), different actions. A unified list either lossily projects to a lowest-common-denominator row (losing typed affordances) or special-cases each row type (heterogeneity is back, in the client).
- **Defense:** the heterogeneity at the INDEX is shallow — triage needs only common fields (type-chip, subject, age, one-line summary, deep-link); email inboxes do exactly this over heterogeneous messages. Typed affordances live in the DETAIL pane (P4's 3-pane), which is type-specific by design. The structural finding rejected a merged **endpoint** (a backend union type + combined query); this is **3 parallel typed fetches composed in the view** — no backend coupling, each endpoint stays independently typed/sortable. Different object.
- **Collision → SURVIVE (refined).** Defense holds: index = triage-only (common fields + a type-agnostic age sort), detail = typed. Prosecution's real residue → the **caveat that becomes the refinement:** make the *"triage-only index, act-in-the-typed-detail"* boundary explicit, and bind the merge as **client-side composition over the 3 typed fetches — never a new merged endpoint** (that would resurrect the rejected coupling). D4 ✓ D5 ✓ (prevents both the N-bespoke-pages build and the merged-endpoint build).

### C2 — Capability-driven UI vs the un-built registry (M2) — **the sharpest test**
- **Prosecution (D1, external-anchor):** M2 says render from a capability set *"derived from the action→role registry the gate already reads."* **The code says otherwise:** the gate reads `settings.OPERATOR_USER_IDS`, a flat integer list (`config.py:95` / `admin.py:56-57`). There is **no registry, no `require_role`, no `User.role`.** The premise is false in the present tense — it describes a backend that does not exist as something the gate "already reads." At solo scale every capability resolves `true` (everyone in the list can do everything), so the indirection buys nothing *today* and presupposes a registry that may never be built as imagined. This is the over-reach the args predicted.
- **Defense:** the DESIGN commitment ("gate on capability-predicates, not role-strings") is *separable* from the BUILD dependency ("the registry computes them"). The cheap, correct-now commitment: UI gates buttons/sections on `can_release` / `can_verify` predicates instead of `if role==operator`. Today those predicates resolve trivially from OPERATOR_USER_IDS membership via a `/me` payload — **no registry needed yet.** The value: when `User.role` + the registry land, the predicate's *source* swaps with **zero change to the UI call-sites**, and it prevents role-string drift (D5).
- **Collision → REFINE.** Prosecution wins the **factual claim** (no registry; the gate reads a flat list). Defense wins the **design commitment** (capability-predicate gating is cheap, correct, drift-preventing). Restate honestly, in three parts: **(a)** commit NOW to capability-predicate gating in the UI; **(b)** TODAY the predicates resolve from `OPERATOR_USER_IDS` (operator ⇒ all-true; non-operator ⇒ none) via a thin `/me` capability payload the backend computes from the *flat* gate; **(c)** the **action→role registry is the DESIGNED-NOT-BUILT capability source** that lands *with* `User.role` — name it as the backend dependency, **not** as "what the gate already reads." Removes the false present-tense; splits cheap-design-now from deferred-registry-build. D1 (after refine) ✓ D2 ✓.

### C3 — Inbox-is-primary + the two-zero-surface synthesis (M3/M4)
- **Prosecution:** M4 (board-as-alert) re-elevates the board to an attention surface the operator must act on → two competing "primary" surfaces, contradicting "the inbox is THE workspace, the board is glance-and-go." And at cold-start both are empty → the synthesis is just an empty app.
- **Defense:** the faces split by ROLE, not primacy: the **Inbox HOSTS the work** (discrete units to clear — the queue endpoints are literally lists of parked decisions); the **Board ROUTES** (system-level conditions the per-item queue can't show — solvency-at-risk, an aging queue, a stuck settlement) and every alert **deep-links INTO** the inbox/entity — it never hosts the action. Two different zeros: *alert-zero* (nothing wrong) + *inbox-zero* (nothing queued) = healthy + caught-up; emptiness-when-healthy is the feature, and the design is validated by what it shows when NON-empty.
- **Collision → SURVIVE.** Board routes, inbox hosts — no primacy contradiction. **Caveat (explicit boundary):** the board's alerts must stay **deep-links (routers), never in-place actions** — otherwise the board becomes a second worklist and blurs the anti-god-mode / never-an-edit principle. D4 ✓.

### C4 — Ship-all-now/scope-later vs the real gate; M5 diamond-grouping
- **Prosecution (D1/D3):** the model says the sidebar *"reads a role that's currently 'all'."* **There is no role on the session to read** — the gate is `OPERATOR_USER_IDS` (flat IDs), no `User.role`, no "all". A literal build either invents a role field (un-built) or falls back to binary is-operator (which has no admin/operator/moderator distinction to scope). M5 groups the sidebar by a role-model (the diamond) that doesn't exist yet.
- **Defense:** make the seam real with a **thin client-side resolution shim, no backend change:** `is_operator = (me.id ∈ OPERATOR_USER_IDS)` → maps to a "founder/all" capability set today. "Role-on-session" is the DESIGN NAME for that resolution's output, implemented now from the flat gate (via `/me`). The diamond-grouping risk is bounded: the diamond is the **settled roles finding**, and `User.role` — when built — is *designed to BE that diamond* → grouping-by-diamond is grouping-by-the-settled-target, not a guess. Cost = section headers (~free) vs a future restructure + retrain at hiring.
- **Collision → REFINE.** Prosecution wins the literal "reads a role currently 'all'" (overstates the present — nothing to read). Defense wins that the seam is real **if specified as a shim**. Restate: the UI needs a **thin role/capability-resolution shim NOW** (map `OPERATOR_USER_IDS` membership → a founder/all capability set, exposed via `/me`); "role-on-session" is that shim's output, not an existing field; swap the shim's source when `User.role` lands. **M5 diamond-grouping SURVIVES** (grouping by the settled diamond = the designed `User.role` target). Composes with C2 — **same shim** feeds both capability-gating and sidebar-grouping (one resolution point). D3 (after refine) ✓.

### C5 — Staff-only / no-public-signup vs OPEN `/auth/register`
- **Prosecution (D1, external-anchor):** `/auth/register` is **OPEN** (`auth.py:33` — no auth dependency, returns a TokenPair). "No public signup" contradicts the built endpoint; "signup = invite-completion" papers over an open registration endpoint. A plain build pointing the dashboard's auth at the existing `/auth` would **inherit open public registration on a money/ops console** — a security hole the model claims is closed.
- **Defense:** the open `/auth/register` is the **platform's web auth** (email+password) for the platform's users, not the staff dashboard — which is a *separate app*. The model's claim is about the dashboard's **UI surface**: it exposes **no signup screen** (login + accept-invite only). That IA commitment is separable from whether the endpoint exists for other clients.
- **Collision → REFINE (security-relevant flag).** Defense correctly separates the dashboard surface from the platform endpoint — but the prosecution's security residue stands: the model asserts "no public signup" as settled when **(a)** the only built registration is OPEN and **(b)** the staff-invite path is un-built, so a literal build has nothing to point staff-onboarding at *except* the open register. Make it honest + actionable: **(a)** the dashboard surfaces NO signup screen (login + accept-invite only) — a real IA commitment; **(b) FLAG:** the built `/auth/register` is currently open public registration — staff provisioning must NOT reuse it; the dashboard needs a **separate invite / staff-onboarding path (designed-not-built)**, and the existing open register must be scoped to its intended (member/platform) audience or closed if unused. *(Surfaced by the UI design; in-scope to FLAG, out-of-scope to FIX here.)* D1 ✓ D2 ✓.

### C6 — Right-sizedness (whole-run)
- **Prosecution:** no frontend exists, solo founder (all roles), points-scale — a full IA is premature; it'll rot before use.
- **Defense:** the user explicitly asked "how the UI should be" → the **DESIGN layer** (fix the target so the build isn't wrong), not the build. The build-y bits are already DEFERRED with triggers (keyboard batch-review → >20 verdicts/day; 2FA + magic-link → the `real_crypto` settlement flag). The design's value (D5) is preventing the expensive wrong-build (N bespoke pages / merged endpoint / role-string drift / inherited open register).
- **Collision → SURVIVE.** DESIGN-now is in scope; the deferrals are correctly placed (the `real_crypto` trigger is a real existing seam; >20/day is observable). **Caveat:** keep the design at the IA/decision level (it did); the framework/kit choice is correctly an open flag. The three BUILD-dependencies the design *exposes* (C2 registry, C4 shim, C5 invite-path + register-scoping) are the backend seams the eventual build needs — log them for the routelister. D2 ✓ D6 ✓.

---

## Phase 3.5 — Assembly check

The survivors (C1, C3, C6) + the refined (C2, C4, C5) compose into one emergent architecture: **a capability-rendered ops console over a thin role-resolution shim.**

- The **shim** (C4) is the single point resolving `OPERATOR_USER_IDS` → a capability set; it feeds **both** the capability-gating (C2) **and** the diamond-grouped sidebar (C4/M5).
- The console presents **two zero-surfaces** (C3): a **triage-only unified index** (C1) routing to typed detail panes, and an **alert-board** routing to the same work.
- Auth surfaces **login + accept-invite only** (C5).

**Emergent insight — the shim is the keystone.** It converts the *three "imagined backend" prosecutions* (C2's registry, C4's role-on-session, C5's invite-source) into **one concrete, buildable seam**: a `/me` capability payload computed from the flat gate today, re-sourced from `User.role` + the registry later. The assembly is *more* than any single claim — it makes C2/C4/C5 real instead of imagined, with one small backend addition. **Assembly verdict: SURVIVE — and it is the headline for routelister.** (Evaluated against D1-D6: binds to built state today, names the one deferred seam honestly, prevents every divergence in D5.)

---

## Phase 4 — Coverage, convergence, signal

**Coverage map:** all 6 load-bearing claims + the assembly evaluated against all critical dimensions (D1/D2) and the relevant high dimensions (D3/D4/D5). External anchors cited per claim (the code). The two OUT-of-frame regions (member-portal, kit-choice) are deliberately excluded, not gaps.

**Landscape stability:** STABLE — every claim lands either viable (C1/C3/C6 + assembly) or boundary-with-named-target (C2/C4/C5); none dead. No claim moved regions under collision except the predicted boundary-corrections.

**Convergence:** clean SURVIVEs exist (C1, C3, C6, assembly) with no critical-dimension caveats; the three REFINEs share **one** convergent target — *name the role-resolution shim + treat the registry/invite-path as deferred seams* — i.e. they collapse to the assembly's keystone, not three separate fixes. Decreasing new information.

**Signal: PROCEED (TERMINATE the critique loop).** The UI model SURVIVES. Three refinements SHARPEN it toward layer-honesty (no structural kills): **(R1)** make C1's index *triage-only, client-composed, never a merged endpoint*; **(R2)** restate C2 as *capability-gating now (resolved from the flat gate) + registry-as-deferred-source* and C4 as *a named `/me` resolution shim* — one keystone; **(R3)** C5 — *dashboard surfaces no signup; FLAG the open `/auth/register` + the un-built invite path as a security-relevant backend seam.*

---

## Convergence Telemetry

- **Dimension coverage:** 6 dimensions (2 critical, 3 high, 1 med); all applied; D1 (backend-fidelity) and D2 (layer-honesty) carried the load — both discriminated (C2/C4/C5 boundary vs C1/C3/C6 viable).
- **Adversarial strength:** STRONG — prosecution landed code-grounded killers on C2 (no registry) and C5 (open register), not minor issues; defense recovered the design cores; collisions resolved to REFINE not KILL (purpose-fitness: the defects don't stop the design doing its job once the present-tense is corrected — they're absorb-the-fix, not replace-the-frame).
- **Landscape stability:** STABLE.
- **Clean SURVIVE exists:** YES (C1, C3, C6, + the assembly keystone).
- **External grounding:** PRESENT (code quoted — `config.py:95`, `admin.py:56`, `auth.py:33`; registry-absence verified). Mechanism-independence: **validated**, not quarantined.
- **Failure modes checked:** not Rubber-Stamping (3 code-grounded REFINEs); not Nitpicking (REFINEs on CRITICAL dims D1/D2, and D5 credited the model's value); not Wrong-Dimensions / Axis-Absence (the designed-not-built risk axis = D2 was explicitly constructed — the plane where C2/C5 actually fail); not External-Grounding-Absence (anchors cited). None observed.
- **Overall: PROCEED** — sufficient coverage + convergence on the one keystone + clean survivors; hand R1/R2/R3 + the shim-keystone to Routelister.
