# Innovation — Gateway Healthcheck Choice

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_11-41__gateway-healthcheck-choice/_branch.md` (+ prior `surfacing.md`, `sensemaking.md`, `decomposition.md`)

---

## Seed + Methodology Mode

**Seed (Dissatisfaction/Gap):** the answer is largely settled (the corrected `nc` shallow check, restart/HA deferred), but the heaviest piece (P1 — the exact robust line + `start_period`) and the deeper "what is the healthcheck FOR" reframe carry the remaining innovation potential.

**Methodology-mode consideration:**
- **Inherited mode:** Standard default — elaborate the committed direction (the `nc` check + readiness wiring) into ship-ready output.
- **Alternative named:** Contrarian-rethink (Framer-weighted) — challenge whether an in-container healthcheck is the right launch move at all.
- **What follows under the alternative:** the candidate space would foreground "add NO healthcheck at launch" (DO-NOTHING) as a first-class candidate, since a healthcheck doesn't auto-restart.
- **Decision:** **default mode**, with the contrarian challenge force-applied via the Inherited Frame Audit (the seed's central assumption "add a healthcheck" gets explicitly challenged + tested). `Methodology-mode-alternative` folded into the audit rather than a full mode-switch.

---

## Generate (7 mechanisms)

### Lens Shifting (Framer)
- **generic:** under the "what consumes it" frame → readiness + visibility (confirms sensemaking).
- **focused:** under the "Docker auto-restart" frame the healthcheck is worthless (compose doesn't restart on `unhealthy`); under the "readiness-gate" frame it's valuable. The lens determines the value.
- **contrarian (false-confidence):** a green `docker ps` "healthy" could LULL operators into thinking the SPOF self-recovers when it does not — so a healthcheck **without an autoheal consumer + without honest docs** can be worse than none. → pair it with the explicit "does NOT auto-restart" doc (P3).

### Combination (Generator)
- **generic:** `nc` check + `depends_on: service_healthy` = startup ordering.
- **focused (coverage map):** `nc` check + the EXISTING `restart: unless-stopped` → **what's covered:** crash/exit (restart) + not-listening (nc) + readiness-ordering (nc→depends_on); **what's left:** "wedged-but-alive" (port open, server hung) — the deferred autoheal gap. A clean coverage map.
- **contrarian:** the backend (FastAPI) already exposes a `/health` route (`health_router` in `app.py`) → the project already has a partial health convention; the gateway check should align with it (→ feeds the redesign-level absence below).

### Inversion (Framer)
- **L1 (component):** "the healthcheck probes the gateway" → "the consumers probe the gateway" (external check) — a workaround.
- **L2 (system):** "something must actively probe the gateway" → "nothing needs to, IF startup ordering is handled by the dependency graph" — but in plain compose the dependency graph (`depends_on: service_healthy`) *needs* the healthcheck. So the healthcheck's reason-for-existing at launch **is** `depends_on`, not monitoring.
- **existence-axis (could the count be ZERO?):** YES — a healthcheck with **no consumer** (no `depends_on`, no autoheal) only colors `docker ps`. → the contrarian "add zero healthcheck" candidate (tested in the Frame Audit).

### Constraint Manipulation (Framer) — both directions
- **ADD:** "no bot token in any container beyond where strictly needed" → eliminates the deep `getMe` option; forces the token-free `nc` check. (Sharpens the security rationale.)
- **REMOVE:** "drop the in-container requirement" → opens the external/backend check (B6) — but it loses `depends_on` integration, so the in-container constraint is load-bearing for the launch payoff. The external check survives only as *monitoring*, not as a startup gate.

### Absence Recognition (Generator) — both levels
- **patch-level:** the compose has no healthcheck AND no `start_period` → the gateway could be flagged unhealthy during its (tdlib) cold boot. **MISSING: a `start_period`** (this is the decomposition's hidden coupling, surfaced as an absence) — REQUIRED, not optional.
- **redesign-level (from-scratch):** a **shared health convention across all three services** (gateway → backend → bot) so `depends_on` chains on *healthy* not merely *started*. ABSENT: backend/bot healthchecks. (Scope-expansion beyond R8 → deferred COULD.)
- **already-present-in-different-form:** the backend's existing `/health` route is a partial convention — align with it rather than invent a parallel one.

### Domain Transfer (Generator) — native + different
- **native (devops/minimal-images):** the standard "curl-absent minimal image" healthcheck pattern is a TCP check (`nc`) or hitting a known-200 endpoint with the built-in `wget`. The community pattern for *this* server is exactly `nc`/stats-port — `nc` is the idiomatic choice. **Robustness caveat imported:** busybox `nc` lacks a documented `-z`, so the robust form is a connect-and-EOF (`nc -w1 host port </dev/null`) — verify exit semantics.
- **different (medical triage):** a "vital sign" (pulse = port open) vs a "full diagnostic" (getMe). Triage proportionality → the cheap vital sign at launch.

### Extrapolation (Generator)
- at launch: `nc` check + restart-on-exit. At 5× volume the "wedged-but-alive" failure starts mattering → add an **autoheal sidecar** that consumes the healthcheck → the **same `nc` check now drives restart**. So the launch healthcheck is **forward-compatible** — the autoheal step builds on it with **no rework**. Building it now is not throwaway; it's the substrate.

---

## Inherited Frame Audit — FIRED + SATISFIED

**Seed central assumption:** "add an in-container `nc` healthcheck to the gateway."
**Challenged in the candidate set?** YES — the Inversion existence-axis ("count = ZERO?") + the Lens contrarian (false-confidence) both challenge it. Audit's challenge requirement met; making it explicit and testing it:

- **Challenge candidate:** "Add NO healthcheck at launch — `restart: unless-stopped` already covers the dominant failure (crash); a healthcheck without an autoheal consumer adds no recovery, only `docker ps` color."
- **Test / counter:** the healthcheck's launch value is the `depends_on: condition: service_healthy` **ordering** (without it the bot/backend can start before the gateway is ready → transient boot errors) PLUS forward-compatibility (the autoheal substrate). So the healthcheck earns a small-but-real keep **only when paired with `depends_on`**.
- **RESOLUTION (the sharpening):** **P1 (healthcheck) and P2 (`depends_on: service_healthy`) are a PACKAGE.** P1 *without* P2 is near-decorative at launch; P1 *with* P2 earns its keep. This promotes decomposition's "P2 optional-recommended" to **"P2 essential to P1's value."**

---

## Test (5-test cycle) + Disposition

| # | Output | Novel | Survives | Fertile | Actionable | Mech-indep | Disposition |
|---|---|---|---|---|---|---|---|
| **E1** | the corrected token-free `nc` TCP healthcheck (the answer) | corrects the research | yes (the run) | → autoheal | a stanza | domain-transfer + absence + surfacing facts converge | **ACTIONABLE** |
| **E2** | **P1+P2 are a package** — healthcheck w/o `depends_on` is near-decorative | yes (vs "P2 optional") | survived the frame audit | reframes the build | wire `depends_on` | inversion + lens converge | **ACTIONABLE** |
| **E3** | **`start_period` is REQUIRED** (covers tdlib cold boot) | yes (absence) | yes | — | a stanza field | absence + decomposition's hidden-coupling converge | **ACTIONABLE** |
| **E4** | the **coverage map** (restart=crash · nc=readiness · wedged=deferred) | clarifying | yes | bounds the deferred set | scope the docs | combination | **ACTIONABLE** |
| **E5** | **forward-compatibility** — the launch check becomes the autoheal trigger, no rework | yes | yes | justifies building now | build now | extrapolation | **ACTIONABLE** |
| **E6** | the **exact-line verification crux** — busybox `nc -z` undocumented; verify connect=0/refused≠0 else `nc -w1 host port </dev/null` | — | the build must verify | gates P1 | run the line in the container | single-source | **ACTIONABLE (build-gated)** |
| **E7** | shared health convention (backend/bot healthchecks too) | redesign-level | yes | a cleaner chain | — | absence redesign | **DEFERRED** — revive when the startup-ordering chain matters / at scale |
| **E8** | autoheal sidecar (true health-restart) | — | yes | the restart story | — | extrapolation | **DEFERRED** — revive when "wedged-but-alive" / SPOF cost bites |

---

## Assembly Check

The survivors assemble into an emergent reframe of the question: not "pick a healthcheck option" but **"ship a proportionate, honestly-scoped, forward-compatible readiness PACKAGE."**

> Add the corrected token-free **`nc` TCP healthcheck (E1)** with a **tuned `start_period` (E3)** AND wire **`depends_on: condition: service_healthy` (E2 — the package)** → giving crash-recovery (existing `restart`) + readiness-ordering + visibility, per the **coverage map (E4)**, leaving only "wedged-but-alive" to a **forward-compatible (E5)** deferred autoheal step (E8). **Verify the exact `nc` line (E6)** before shipping.

The emergent value none of the pieces hold alone: the launch answer is a *small package whose honest scope is readiness*, with the restart story explicitly staged and zero rework on the path to it. Innovation's net additions beyond sensemaking: **E2 (P1+P2 are a package), E3 (start_period required), E5 (forward-compat justifies now), E6 (the verification is the build crux).**

---

## Telemetry

- Generators applied: **4/4** (Combination, Absence, Domain-Transfer, Extrapolation) · Framers applied: **3/3** (Lens, Inversion, Constraint)
- Convergence: **YES** — the corrected `nc` shallow check converges from Domain-Transfer (native pattern) + Absence (only token-free, no-extra-config option) + Lens (readiness frame) + the verified surfacing facts (≥3 independent grounds).
- Survivors tested: **8/8** (6 ACTIONABLE · 2 DEFERRED).
- Inherited Frame Audit: **fired + satisfied** — the contrarian "no healthcheck" was generated AND tested (avoids Survival Bias), yielding the E2 package-sharpening rather than being silently dropped.
- Failure modes observed: **none** (no premature evaluation — generated before testing; no single-mechanism trap — 7 applied; no early frame lock — the audit forced the contrarian; no innovation-without-grounding — all tested; no exhaustion; no survival bias — contrarian surfaced+tested).
- **Overall: PROCEED** — sufficient coverage + convergence + tested survivors. Critique focus: the E6 verification crux (is the `nc` line actually robust?) and the E2 package claim (is P1 really near-decorative without P2?).
