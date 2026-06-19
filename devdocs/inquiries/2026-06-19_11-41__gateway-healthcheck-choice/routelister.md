# Route-Map — Gateway Healthcheck Choice

## User Input

territory: `/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_11-41__gateway-healthcheck-choice/` (this inquiry's artifacts — `_branch.md` + the six discipline outputs). goal: "a justified recommendation for the gateway's healthcheck, decided on the verified image (busybox: `nc`/`wget` present; bash/curl/dev-tcp absent; `nc -z` broken; connect-and-EOF works) → a token-free in-image `nc` connect-and-EOF Docker healthcheck + tuned `start_period` + `depends_on: service_healthy`, scoped to readiness+visibility (NOT auto-restart, correcting R8), restart as a forward-compatible deferred autoheal step — serving correctness / proportionality / security / forward-compatibility / resolving R8's healthcheck sub-decision." Save the route-map to `…/routelister.md`; the index lives at `…/_route.md` (fresh — created this run).

---

## Map Header

- **Mode:** root / project-space (breadth) · **Entry:** fresh
- **Identities enumerated:** 10 · **High-priority:** 3 (R1, R3, R4) · **Excluded:** 5
- **At-a-glance:** the onward field is **3 build-routes** (R1 the `nc` stanza · R2 the `start_period` · R3 the `depends_on` wiring), **3 epistemic/consolidation routes** (R4 confirm-against-the-live-gateway · R5 document · R6 correct R8), and **4 deferred seeds** (R7 autoheal · R8 shared-health-convention · R9 stats-port · R10 external check). The decision is settled and *empirically verified*; the field is mostly **build + verify + document**. The one un-validated thing is **R4** (the `-w` timeout against the *live* persistent gateway — the build-confirm caveat). Critical path: **R1 + R2 → R4 → R3**, with **R5 + R6 ∥**.

---

## Route Index

| # | Direction | grain | kind | engagement-type | Priority |
|---|---|---|---|---|---|
| R1 | the `nc` connect-and-EOF healthcheck stanza | project-space | teleological | DEVELOP | HIGH |
| R2 | the `start_period` cold-boot tuning | project-space | teleological | DEEPEN | MED-HIGH |
| R3 | the `depends_on: service_healthy` wiring (bot + backend) | project-space | teleological | DEVELOP | HIGH |
| R4 | confirm the line against the LIVE gateway (`-w` timeout) | project-space | epistemic | TEST | HIGH |
| R5 | document the healthcheck + readiness-not-restart scope + deferred set | project-space | epistemic | CONSOLIDATE | MED |
| R6 | correct the R8/telegram-bot finding's "restart + healthcheck" conflation | project-space | epistemic | REFINE | MED |
| R7 | the autoheal sidecar (true health-restart) | project-space | teleological | PURSUE-SEED | LOW |
| R8 | the shared health convention (backend/bot healthchecks too) | project-space | teleological | PURSUE-SEED | LOW |
| R9 | the stats-port (8082) monitoring | project-space | teleological | INVESTIGATE-FRONTIER | LOW |
| R10 | the external/backend-side monitoring check | project-space | teleological | PURSUE-SEED | LOW |

---

## Per-Route Records

### R1 — the `nc` connect-and-EOF healthcheck stanza
- grain: project-space · kind: teleological · engagement-type: **DEVELOP** · **Priority: HIGH · Confidence: HIGH**
- **Movement:** add the verified healthcheck to the `telegram-bot-api` service in `docker-compose.yml`: `test: ["CMD", "nc", "-w", "1", "127.0.0.1", "8081"]` reading from `/dev/null` (connect-and-EOF), + interval/timeout/retries.
- **WHY:** critique's SURVIVE-with-external-anchor — the empirically verified line (OPEN→0 / CLOSED→1); the core of the answer.
- **Guidance Mode:** compact
  - · "the `CMD` exec form must achieve connect-and-EOF; in `CMD-SHELL` form: `nc -w 1 127.0.0.1 8081 </dev/null`" (the verified working shape)
  - · "do NOT use `nc -z` (verified: exit 1 even on OPEN → false-unhealthy) nor `/dev/tcp` (no bash)" (the two verified traps)
  - Meaning-gaps:
    - the interval/timeout/retries values — low — standard defaults (~30s / 5s / 3) are fine; tune if noisy.

### R2 — the `start_period` cold-boot tuning
- grain: project-space · kind: teleological · engagement-type: **DEEPEN** · **Priority: MED-HIGH · Confidence: MED**
- **Movement:** set `start_period` (~10–20s) so the gateway's tdlib boot isn't flagged unhealthy / doesn't make `depends_on` mis-wait.
- **WHY:** innovation E3 + the decomposition hidden-coupling — `start_period` is REQUIRED, not optional; its exact value is the one open tune.
- **Guidance Mode:** compact
  - · "measure the gateway's real cold-boot once running, then set `start_period` a bit above it" (the value is empirical)

### R3 — the `depends_on: condition: service_healthy` wiring
- grain: project-space · kind: teleological · engagement-type: **DEVELOP** · **Priority: HIGH · Confidence: HIGH**
- **Movement:** upgrade the bot + backend `depends_on` for `telegram-bot-api` from the bare list to `condition: service_healthy`.
- **WHY:** innovation E2 (refined by critique) — this is what makes the healthcheck *more than cosmetic*; strongly recommended (not "P1 is useless without it," but the main launch payoff).
- **Guidance Mode:** compact
  - · "rests on R1 (a healthcheck must exist to gate on) + R2 (start_period long enough, else the gate mis-waits)" (the interface)

### R4 — confirm the line against the LIVE gateway
- grain: project-space · kind: epistemic · engagement-type: **TEST** · **Priority: HIGH · Confidence: MED**
- **Movement:** once the gateway runs with real `api_id/hash`, confirm `nc -w 1 127.0.0.1 8081 </dev/null` exits 0 against the live, persistent server (the verification used a listener that *closed*; a real HTTP server holds the connection — does `-w 1` then yield 0 or non-0?).
- **WHY:** the critique's one open residual — the only load-bearing claim NOT yet empirically closed.
- **Guidance Mode:** compact
  - · "if `-w 1` against the live server yields non-0, fall back to `nc -w 1` with an explicit success-on-connect form, or `wget -q -O /dev/null --spider` on a known-200 path" (the fallback if the residual bites)

### R5 — document the healthcheck + its true scope + the deferred set
- grain: project-space · kind: epistemic · engagement-type: **CONSOLIDATE** · **Priority: MED · Confidence: HIGH**
- **Movement:** update `how_to_run_gateway.md` with the `nc` healthcheck, the `depends_on` wiring, the **readiness-not-auto-restart** clarification, and the deferred set (autoheal / deep getMe / curl / stats / external) with revival triggers.
- **WHY:** decomposition P3 — the load-bearing clarification (so a future reader doesn't re-assume the healthcheck restarts the SPOF).
- **Guidance Mode:** compact
  - · "state plainly: plain compose does NOT restart on `unhealthy`; `restart: unless-stopped` covers crashes; true health-restart = R7" (the anti-conflation note)

### R6 — correct the R8/telegram-bot finding's conflation
- grain: project-space · kind: epistemic · engagement-type: **REFINE** · **Priority: MED · Confidence: HIGH**
- **Movement:** edit `devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/finding.md` R8 phrasing ("restart policy + a healthcheck") to separate restart-on-exit from health-driven restart; cross-link this inquiry as the resolution of R8's healthcheck sub-decision.
- **WHY:** sensemaking's Definitional correction + decomposition P4 — keep the finding honest about the mechanism.
- **Guidance Mode:** compact · · "add an `impacted_by:` pointer to this inquiry" (consistent with the other R8-family findings)

### R7 — the autoheal sidecar (true health-restart) · DEFERRED
- grain: project-space · kind: teleological · engagement-type: **PURSUE-SEED** · **Priority: LOW · Confidence: LOW**
- **Movement:** add a `willfarrell/autoheal`-style sidecar (or move to an orchestrator) that consumes the gateway's `unhealthy` status and restarts it — turning the readiness check into a real recovery loop.
- **WHY:** innovation E5/E8 — the forward-compatible restart story; the same R1 check becomes the trigger (no rework).
- **Guidance Mode:** compact · · "revival trigger: when 'wedged-but-alive' / SPOF downtime actually bites, OR at the HA scaling step" (the deferred condition)

### R8 — the shared health convention (backend/bot healthchecks) · DEFERRED
- grain: project-space · kind: teleological · engagement-type: **PURSUE-SEED** · **Priority: LOW · Confidence: LOW**
- **Movement:** give the backend (its existing `/health` route) and the bot their own healthchecks so `depends_on` chains on *healthy* end-to-end, not merely *started*.
- **WHY:** innovation's redesign-level absence — a cleaner startup chain; aligns with the backend's existing `/health`.
- **Guidance Mode:** compact · · "revival trigger: when the startup-ordering chain matters more / at scale" (deferred)

### R9 — the stats-port (8082) monitoring · DEFERRED
- grain: project-space · kind: teleological · engagement-type: **INVESTIGATE-FRONTIER** · **Priority: LOW · Confidence: LOW**
- **Movement:** enable `TELEGRAM_STAT=1` and scrape port 8082 (token-free metrics) for gateway observability.
- **WHY:** surfacing B5 — a richer signal than liveness; needs no custom image (built-in `nc`/`wget` can query it).
- **Guidance Mode:** compact · · "revival trigger: when gateway observability/metrics are wanted beyond up/down" (deferred)

### R10 — the external/backend-side monitoring check · DEFERRED
- grain: project-space · kind: teleological · engagement-type: **PURSUE-SEED** · **Priority: LOW · Confidence: LOW**
- **Movement:** have the backend (`httpx`) probe the gateway and emit cross-process health/alerting (distinct from the in-container check, which gates `depends_on`).
- **WHY:** surfacing B6 / sensemaking Ambiguity-4 — monitoring + alerting, not startup-gating.
- **Guidance Mode:** compact · · "revival trigger: when cross-process health/alerting is wanted; does NOT replace R1 (can't gate `depends_on`)" (deferred)

---

## Excluded (candidate-concepts considered + rejected, with reasons)

| Candidate | Why excluded |
|---|---|
| **research Option 1 — `/dev/tcp` TCP check** | **DEAD (verified):** busybox ash has no `/dev/tcp` (bash-only); the image has no bash. Not a route. |
| **`nc -z` shallow check** | **DEAD (verified):** returns exit 1 even on an OPEN port on this busybox → false-unhealthy. A second trap. Not a route. |
| **deep `getMe` healthcheck (at launch)** | KILLED: needs the bot token the gateway doesn't hold + its unhealthy signal is inert without an autoheal consumer. Its only revival is *with* R7 (autoheal) at scale — folded there, not a standalone launch route. |
| **curl custom image** | KILLED: unnecessary — built-in `nc`/`wget` cover the need; curl only buys granular `http_code` handling no one needs here. |
| **the telegram-bot inquiry's own routes (the gateway/bot/file-path build)** | a different inquiry's territory (the parent R8 work); this inquiry is scoped to the healthcheck sub-decision only. |

---

## Telemetry

- **Mode:** root / project-space (breadth) · **Entry:** fresh (created `_route.md` this run)
- **Identities enumerated:** 10 · **Routes by kind:** teleological 7 (R1–R3, R7–R10) / epistemic 3 (R4–R6) · **High-priority:** 3 (R1, R3, R4)
- **Engagement-type distribution:** DEVELOP 2 · DEEPEN 1 · TEST 1 · CONSOLIDATE 1 · REFINE 1 · PURSUE-SEED 3 · INVESTIGATE-FRONTIER 1
- **Individuations made:** split R2 (`start_period`) from R1 (the stanza) — it has its own open value + cold-boot concern (lean-to-split); split R4 (live-confirm TEST) from R1 — an epistemic validation distinct from the build; kept R9 (stats) / R10 (external) separate from each other and from R7 (autoheal) — different mechanisms.
- **Uncertain individuations flagged:** none material (R1/R2 split is deliberate, not uncertain).
- **Stale entries:** none (fresh).
- **Convergence:** swept at identity resolution; a second sweep yielded no new goal-relevant identities. Frontier flags: none.
- **Failure modes checked** — LAYER 1: Over-merge (guarded — R2/R4 split out) · Under-coverage (the build + verify + document + deferred set all covered) · Wrong-grain (identities, not manifestations) · Goal-loss (every route biased to the healthcheck goal) · Type-misassignment (each verb partitioned by kind + checked) · Index-drift (fresh) — none fired. LAYER 2: Selection-creep (no winner chosen — Priority attributive) · Process-coupling (no control-flow routes — the critical path R1+R2→R4→R3 is a header signal, not a route) · Description-collapse (prescriptive directions) · Manifestation-dump (one route per identity) — none fired.
- **Self-assessment verdict: PROCEED** — the onward route-field is enumerated, typed, and guided; the dominant high-priority routes are R1 (the verified stanza), R3 (the depends_on wiring), and R4 (the one live-confirmation still owed).
