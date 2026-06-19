# Concept-Map Index — Gateway Healthcheck Choice

> Persistent identity-set for this inquiry's onward route-field (routelister-owned; the `_route.md` state file).
> Records ONLY the within-concept concept-map — identities + their own depth/individuation/timestamps.
> No process/control-flow state. Load → integrate → persist across runs.
> Goal: ship the gateway healthcheck = a token-free in-image `nc` connect-and-EOF Docker check + tuned
> `start_period` + `depends_on: service_healthy`, readiness-scoped (NOT auto-restart, correcting R8),
> restart deferred to a forward-compatible autoheal step — resolving the telegram-bot finding's R8 healthcheck sub-decision.

## Identity-Set

| Identity | engagement-type | own-depth | depth-signal | first-seen | last-touched |
|---|---|---|---|---|---|
| R1 · the `nc` connect-and-EOF healthcheck stanza | DEVELOP | not drilled | the verified line (`nc -w 1 127.0.0.1 8081 </dev/null` → OPEN 0 / CLOSED 1); **`nc -z` and `/dev/tcp` are verified-dead traps**; added to the telegram-bot-api compose service | 2026-06-19_12-03 | 2026-06-19_12-03 |
| R2 · the `start_period` cold-boot tuning | DEEPEN | not drilled | REQUIRED (covers tdlib cold boot); value ~10–20s, empirical — measure real boot then set above it | 2026-06-19_12-03 | 2026-06-19_12-03 |
| R3 · the `depends_on: service_healthy` wiring | DEVELOP | not drilled | bot+backend wait for a healthy gateway; **the main launch payoff** (E2-refined: strongly-recommended, makes the check more than cosmetic); rests on R1+R2 | 2026-06-19_12-03 | 2026-06-19_12-03 |
| R4 · confirm the line against the LIVE gateway | TEST | not drilled | the one un-closed residual — does `-w 1` connect-and-EOF exit 0 against the *persistent* HTTP server (the test used a listener that closed)? fallback = `wget --spider` on a known-200 path | 2026-06-19_12-03 | 2026-06-19_12-03 |
| R5 · document the healthcheck + true scope + deferred set | CONSOLIDATE | not drilled | `how_to_run_gateway.md`: the readiness-NOT-restart clarification + the deferred set with revival triggers | 2026-06-19_12-03 | 2026-06-19_12-03 |
| R6 · correct the R8/telegram-bot finding's conflation | REFINE | not drilled | separate "restart policy" from "healthcheck" in the 2026-06-18 telegram-bot finding; add `impacted_by:` cross-link | 2026-06-19_12-03 | 2026-06-19_12-03 |
| R7 · the autoheal sidecar (true health-restart) | PURSUE-SEED | not drilled | deferred; `willfarrell/autoheal` consumes the gateway's unhealthy status → the same R1 check becomes the restart trigger (no rework); revival = when wedged-but-alive/SPOF bites or at HA | 2026-06-19_12-03 | 2026-06-19_12-03 |
| R8 · the shared health convention (backend/bot healthchecks) | PURSUE-SEED | not drilled | deferred; backend (`/health`) + bot get their own checks so `depends_on` chains on *healthy* end-to-end; revival = when the startup chain matters / at scale | 2026-06-19_12-03 | 2026-06-19_12-03 |
| R9 · the stats-port (8082) monitoring | INVESTIGATE-FRONTIER | not drilled | deferred; `TELEGRAM_STAT=1` → token-free metrics on 8082 (built-in nc/wget can scrape — no custom image); revival = when observability beyond up/down is wanted | 2026-06-19_12-03 | 2026-06-19_12-03 |
| R10 · the external/backend-side monitoring check | PURSUE-SEED | not drilled | deferred; backend `httpx` probes the gateway for cross-process health/alerting; does NOT replace R1 (can't gate `depends_on`); revival = when alerting is wanted | 2026-06-19_12-03 | 2026-06-19_12-03 |

## Individuation History

- **2026-06-19_12-03 (fresh):** 10 identities individuated from the inquiry artifacts.
  - **Splits held (lean-to-split):** R2 (`start_period`) kept split from R1 (the stanza) — it carries its own open value + the cold-boot concern; R4 (live-confirm) kept split from R1 — an epistemic TEST distinct from the build; R7 (autoheal) / R9 (stats) / R10 (external) kept separate — different mechanisms toward different sub-goals (restart vs metrics vs alerting).
  - **Folds:** the critique's empirical verdicts (`nc -z` dead, connect-and-EOF works) → into R1's depth-signal (the verified line + the two traps), not standalone routes. Deep `getMe`'s only revival folded into R7 (autoheal), not a standalone launch route.
  - **Routed to Excluded:** research Option 1 (`/dev/tcp`) [verified-dead], `nc -z` [verified-dead], deep `getMe` at launch [killed], curl custom image [killed], the telegram-bot inquiry's own build routes [different territory].

## Invocation Log

- **2026-06-19_12-03** · mode: root / project-space (breadth) · entry: fresh · 10 identities (teleological 7 / epistemic 3) · high-priority 3 (R1/R3/R4) · 0 stale · 0 uncertain-individuation · verdict: PROCEED.
