# Innovation — Healthcheck Integration Harmony

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_12-33__healthcheck-integration-harmony/_branch.md` (+ prior `surfacing.md`, `sensemaking.md`, `decomposition.md`)

---

## Seed + Methodology Mode

**Seed (Constraint/Dissatisfaction):** we want hard `service_healthy` gates, but the gated gateway check is **unverified** and we **can't verify it now** (no real Telegram creds) — and the hidden issues are in *applying/sequencing/validating*, not the design.

**Methodology-mode consideration:**
- **Inherited mode:** Standard default — elaborate the committed direction (commit-first → apply-with-rebuild → first-boot-validates-with-fallback).
- **Alternative named:** Contrarian-rethink — challenge whether to wire the *hard* gates at all right now.
- **What follows under the alternative:** the candidate space foregrounds "soft gates now, harden after a validated boot" as the safe default instead of "hard gates + fallback."
- **Decision:** **default mode**, with the contrarian force-applied via the **Inherited Frame Audit** (the seed's central assumption — "wire the hard gates now" — gets explicitly challenged + tested).

---

## Generate (7 mechanisms)

### Lens Shifting (Framer)
- **generic:** the lens is **validation-state** — under "the gate is validated," hard gates are fine; under "the gate is unverified" (our reality), they risk a silent hang.
- **focused:** under "**first boot is attended** (a human watching)," a hard-gate hang is immediately visible + fixable → hard-gate + fallback is *acceptable* at an attended launch. Under "unattended deploy," it's dangerous.
- **contrarian:** reframe "resolve hidden issues FIRST" → the only thing truly *first* is the **commit**; the healthcheck issues are **resolve-AS-you-apply**, not before.

### Combination (Generator)
- **generic:** the rebuild-trap + the first-boot test → **one operator runbook** ("commit → `up --build` → watch the gateway go healthy → fallback if it hangs").
- **focused:** `start_period` + the unverified `nc` gate → **start_period is also the R4 hedge** — a generous value (e.g. 40s) gives a slightly-flaky line room before counting failures.
- **contrarian (a real insight):** the backend `curl /health` gate and the gateway `nc` gate have **different verifiability** — the **backend gate is verifiable NOW** (build + run the backend with dummy creds + the present DB → confirm it goes healthy), while only the **gateway gate needs real creds**. → de-risk the backend gate now; narrow the first-boot unknown to *just* the gateway `nc` line.

### Inversion (Framer)
- **L1 (component):** "wire hard gates" → "wire soft gates (`service_started`)."
- **L2 (system):** "the gate must assert HEALTH" → "the gate asserts **ORDERING**; health is a separate, weaker concern at launch." `service_started` delivers the ordering payoff **without** gating on unverified health.
- **existence-axis (could the count of new HARD gates be ZERO at first apply?):** YES — **add the healthchecks (safe, visibility-only) but keep `depends_on: service_started`**, so NOTHING is gated on *health* until the checks are proven; upgrade to `service_healthy` after a validated boot. → decouple the *check* (add now) from the *gate* (harden later).

### Constraint Manipulation (Framer) — both directions
- **ADD:** "no real creds available" → you **cannot validate the gateway gate now** → so either soften it or defer the hard gate to first-boot. The constraint sharpens the choice.
- **REMOVE:** "drop the requirement that gates be `service_healthy`" → opens `service_started` (ordering without health-gating) — the safe middle. Soft gates are a legitimate launch option.

### Absence Recognition (Generator) — both levels
- **patch-level:** what's missing from the apply plan — a **safe ROLLBACK**. Reverting the compose via `git checkout` is **dangerous on this dirty tree** (the incident!). **ABSENT: a rollback that is a FORWARD edit (soften the gate), not a git revert.**
- **redesign-level:** a **compose-boot smoke-test in CI** (dummy creds) that catches the rebuild-trap + YAML + gate-hang *before* a real deploy. ABSENT today (deferred).
- **already-present-in-different-form:** `docker compose config` is a *partial* pre-flight (catches YAML, not the rebuild-trap or the gate-hang) — the missing piece is a *boot* test.

### Domain Transfer (Generator) — native + different
- **native (devops):** the **canary / progressive-rollout** pattern — validate on one boot, then commit the harder config. → soft-gate-then-harden / attended-first-boot.
- **different (medicine — titration):** you don't apply the full dose blind; you titrate and watch. → add the checks (low dose), watch the first boot (titrate), harden the gates (full dose).

### Extrapolation (Generator)
- at launch: attended first boot. Later: unattended CI deploys → you'd want the **boot-smoke-test** so a deadlock never reaches prod. The launch's "attended first boot" is the **manual seed of the CI gate** — forward-compatible.

---

## Inherited Frame Audit — FIRED + SATISFIED (the big flip)

**Seed central assumption:** "wire the hard `service_healthy` gates now (with a fallback)."
**Challenged in the candidate set?** YES — the Inversion existence-axis ("zero hard gates at first apply"), the Lens contrarian, and Constraint REMOVE all challenge it. Making it explicit + testing:

- **Challenge candidate:** "Don't wire `service_healthy` at first apply. Add the healthchecks (visibility — safe) but keep `depends_on: service_started` (ordering — no deadlock). After the first successful `--build` boot confirms BOTH checks go healthy, UPGRADE to `service_healthy`."
- **Test / counter:** strictly safer (no deadlock on the unverified gate) and loses almost nothing at launch — **ordering is the main launch payoff, and `service_started` delivers ordering**; you just don't gate on *health* until health is proven. The only thing deferred: the bot/backend may start a moment before the gateway is fully *ready* (vs merely *started*) — a brief transient the apps' retry handles.
- **RESOLUTION (the sharpening that supersedes the plan):** **the safest apply is "checks + `service_started` now → upgrade to `service_healthy` after the first validated boot."** The hard gate is the **END state, reached after one validated boot — not the first-apply state.** This **supersedes** the "hard gates now + fallback" plan with a strictly-safer staged plan.

---

## Test (5-test cycle) + Disposition

| # | Output | Novel | Survives | Fertile | Actionable | Mech-indep | Disposition |
|---|---|---|---|---|---|---|---|
| **E1** | **commit-first** (the prerequisite) | (from sensemaking) | yes | protects the tree | a commit | risk-perspective + git-incident | **ACTIONABLE** |
| **E2** | rebuild-trap → `--build` discipline + a one-line runbook | clarifying | yes | the operator sequence | always `--build` | combination | **ACTIONABLE** |
| **E3** | **STAGE the gate** — checks + `service_started` now, harden to `service_healthy` after a validated boot | yes (flips the plan) | survived the frame audit | strictly safer path | the apply strategy | inversion + lens + constraint + domain converge | **ACTIONABLE (supersedes hard-gates-now)** |
| **E4** | **verify the BACKEND gate NOW** (dummy creds + the DB) → narrow the first-boot unknown to just the gateway `nc` line | yes | yes | de-risks before boot | run backend standalone | combination | **ACTIONABLE** |
| **E5** | generous `start_period` as the R4 hedge | minor | yes | — | a stanza value | combination | **ACTIONABLE (minor)** |
| **E6** | **the fallback is a FORWARD edit, never `git checkout`** (the dirty tree + the incident) | yes | yes | safe rollback | a runbook note | absence-patch | **ACTIONABLE (incident-grounded)** |
| **E7** | a compose-boot smoke-test in CI (dummy creds) | redesign | yes | catches it pre-deploy | — | absence-redesign + extrapolation | **DEFERRED** — revive when unattended/CI deploys exist |

---

## Assembly Check

The survivors assemble into a **staged, safe apply plan** — and the emergent reframe is the headline:

> The answer to "resolve hidden issues first?" is NOT "fix 3 things then apply the original (hard-gates-now) plan." It is: **the original plan should be STAGED.**
> **(1) commit the tree (E1).** **(2) add curl + the healthchecks + `depends_on: service_started`** — the *checks* (visibility + ordering) without the *deadlock* risk (E3 stage-1); the rebuild is mandatory (E2); generous `start_period` (E5). **(3) verify the backend gate now with dummy creds (E4)** — narrowing the unknown to the gateway line. **(4) on the first real `--build` boot, confirm both checks go healthy → THEN upgrade the gates to `service_healthy`** (E3 stage-2). Any hang → a **forward edit, never `git checkout`** (E6). Later: a CI boot-smoke-test (E7).

Emergent value none of the pieces hold alone: the frame audit **flipped the apply strategy from "hard gates now + fallback" to "soft gates now, harden after validation"** — strictly safer, same launch payoff, no creds needed to start safely. Net additions beyond sensemaking: **E3 (stage the gate — supersedes hard-gates-now), E4 (verify the backend gate now), E6 (forward-edit fallback, not git-checkout).**

---

## Telemetry

- Generators applied: **4/4** (Combination, Absence, Domain-Transfer, Extrapolation) · Framers applied: **3/3** (Lens, Inversion, Constraint)
- Convergence: **YES** — "stage the gate (soft-now, harden-after-validation)" converges from Inversion (existence-axis) + Lens (validation-state) + Constraint REMOVE + Domain (canary/titration) — ≥3 independent grounds.
- Survivors tested: **7** (6 ACTIONABLE · 1 DEFERRED).
- Inherited Frame Audit: **fired + satisfied** — the contrarian "don't hard-gate now" was generated AND tested, **flipping the apply strategy** (avoids Survival Bias) rather than being dropped.
- Failure modes observed: **none** (generated before testing; 7 mechanisms; the audit forced the contrarian; all tested; no exhaustion; the uncomfortable soft-first alternative surfaced + won).
- **Overall: PROCEED** — sufficient coverage + convergence + tested survivors. Critique focus: stress-test E3 (does `service_started` actually deliver the launch payoff, or does it lose something material?) + E4 (is the backend gate truly verifiable without real creds, given the `${...:?}` guard?).
