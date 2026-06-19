---
status: active
model: claude-opus-4-8[1m]
effort: high
---
# Finding: Gateway Healthcheck Choice

## Question

Crowdjump self-hosts a **Telegram gateway** (the Local Bot API Server, image `aiogram/telegram-bot-api`) as part of its bot↔backend architecture. A prior inquiry (`devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/finding.md`) flagged — as its route **R8** — that the gateway is a single point of failure and needs an availability posture, but left one piece open: the image has **no `/health` route** and (per the research) ships **no `curl`/`wget`**, so a Docker healthcheck "requires strategic adjustments."

The user supplied research proposing three options and asked **"which one makes more sense for our case and why?"**:
1. **Native shell TCP check** via bash's `/dev/tcp` (`ash -c "exec 3<>/dev/tcp/127.0.0.1/8081..."`) — shallow, token-free, no extra packages. *(Marked "Recommended.")*
2. **A custom image** layering `curl`, then either a token-free `GET /` (expects 404) or a deep `getMe` with the bot token.
3. **The stats port** (8082 via `TELEGRAM_STAT=1`), still needing `curl` or a TCP mechanism.

The goal: a **justified recommendation** grounded in *our* constraints — the gateway is on an internal-only network, the project keeps secrets only in `.env`, and the launch posture (from R8) is a single instance with auto-restart.

## Finding Summary

- **The headline: none of the three options as written is the answer.** The research was wrong on *both* of its load-bearing claims, which we verified by **running the actual image**. The right answer is a *corrected* option the research mis-stated.

- **Verified ground truth (ran `aiogram/telegram-bot-api:latest`):** the image is Alpine/busybox — **`bash` is absent** (so `/dev/tcp` does not exist: Option 1 errors with `can't create /dev/tcp/...: nonexistent directory`), **`curl` is absent** (the one claim the research got right), but **`nc` and `wget` ARE present** (busybox applets) — so the "needs a custom image for any check" premise is false.

- **A second trap, also verified:** the obvious fallback `nc -z` is **broken on this busybox** — it returns exit 1 even against an *open* port, which would falsely mark a healthy gateway as unhealthy. Only the **connect-and-EOF** form works: `nc -w 1 127.0.0.1 8081 </dev/null` → **open = exit 0, closed = exit 1** (verified).

- **The answer:** use a **token-free, in-image `nc` connect-and-EOF TCP healthcheck**. It needs no custom image and no credentials — the working realization of Option 1's *intent*, using the tool the image actually has.

- **The deeper correction (the reframe):** a Docker healthcheck **in plain `docker-compose` does NOT auto-restart the container** — `restart: unless-stopped` acts on container *exit*, not on `unhealthy`. So a healthcheck's real launch payoff is **readiness-ordering** (`depends_on: condition: service_healthy`, so the bot/backend wait for a ready gateway) **plus `docker ps` visibility** — *not* the auto-restart the R8 phrasing implied. True health-driven restart needs a separate consumer (an autoheal sidecar / orchestrator), deferred to scale.

- **The package, not just the line:** the healthcheck is worth adding mainly *with* `depends_on: condition: service_healthy` (without a consumer it's near-cosmetic), and it needs a tuned **`start_period`** so the gateway's cold boot isn't flagged unhealthy.

- **One thing still owed:** the `nc` line is verified to discriminate open/closed against a test listener; confirm it against the **live, persistent** gateway (the `-w 1` timeout behavior) before relying on it.

## Finding

### Why this question mattered, and the surprising result

This is a small decision, but it sits on the project's single biggest availability risk (the gateway SPOF), and the research came with a confident "Recommended" that — it turns out — does not run on our image. The most useful thing this inquiry did was **refuse to inherit the research's claims and instead run the image**. That single act overturned the recommendation and corrected a misconception carried in the R8 finding.

### The verified ground truth

Running `aiogram/telegram-bot-api:latest` with an overridden entrypoint showed:

- `/bin/sh → busybox`; **`bash` absent**; the `/dev/tcp` test fails (`sh: can't create /dev/tcp/127.0.0.1/8081: nonexistent directory`). `/dev/tcp` is a *bash* feature; busybox `ash` has no such virtual path. **Option 1 literally does not execute.**
- **`curl` absent** — the research's one correct claim.
- **`nc` and `wget` present** (busybox applets, v1.37.0) — so a TCP or HTTP check is possible **with no custom image**, contradicting the premise behind Options 2 and 3.
- A direct exit-semantics test settled the exact line: `nc -z` returns exit **1 even on an open port** (broken — a false-unhealthy trap, just like `/dev/tcp`), while `nc -w 1 <host> <port> </dev/null` (connect, send nothing, close) returns **0 on open and 1 on closed** — the discriminating behavior a healthcheck needs.

### The answer: a token-free in-image `nc` check

Use the gateway's own busybox `nc` in connect-and-EOF form as the Docker healthcheck — roughly `nc -w 1 127.0.0.1 8081 </dev/null` (shell form) or the `CMD` exec equivalent. This is **token-free** (no bot token anywhere near the gateway, honoring the secrets-in-`.env` discipline), needs **no custom image** (honoring the simplicity goal), and is **proportionate** to a low-volume launch (a shallow "is the port accepting connections" vital sign, not a full end-to-end diagnostic). It is the working realization of what Option 1 was *trying* to be.

The deep alternatives were rejected on our constraints. A **deep `getMe` check** would prove the gateway can reach Telegram, but it needs the **bot token in the gateway's environment** — which the gateway doesn't even hold (it carries only `TELEGRAM_API_ID`/`HASH`; the bot service holds `BOT_TOKEN`) — and exposing the token there frictions the secrets discipline. A **custom `curl` image** buys nothing the built-in `nc`/`wget` don't already cover. The **stats port** adds configuration for a marginal gain over the TCP check.

### The reframe: a healthcheck is readiness, not auto-restart

The most important correction is about what a healthcheck *does*. In plain `docker-compose`, marking a container `unhealthy` **does not restart it** — `restart: unless-stopped` triggers on the container *exiting*, not on a failing healthcheck. So a healthcheck delivers two things at launch: it gates **`depends_on: condition: service_healthy`** (the bot and backend wait until the gateway is actually ready, avoiding transient boot-time connection errors), and it surfaces **health in `docker ps`**. It does **not** auto-recover the SPOF.

This corrects the R8 finding, which wrote "single instance + auto-restart (Docker restart policy + a healthcheck)" — phrasing that conflated two distinct mechanisms. The accurate decomposition is: **`restart: unless-stopped` handles crashes** (the container exits → Docker restarts it); **the healthcheck handles readiness + visibility**; and **true health-driven restart** (the "port is open but the server is wedged" case) needs a *third* mechanism — an autoheal sidecar or an orchestrator — which is deferred.

### The package around the line

Two companions make the healthcheck worth its keep:

- **`depends_on: condition: service_healthy`** on the bot and backend. Without a consumer, the healthcheck only colors `docker ps` — useful but near-cosmetic. The ordering gate is the main reason to add and tune it. (This is *strongly recommended*, not strictly mandatory: visibility has some standalone value, and the check is also the substrate a future autoheal step reuses.)
- **A tuned `start_period`** (~10–20s, to be measured against the gateway's real cold boot). The Telegram Bot API server takes a moment to initialize; without `start_period` it can be flagged unhealthy during boot, making `depends_on` mis-wait.

### What's deferred, and why building now isn't throwaway

The "wedged-but-alive" failure and true auto-restart are deferred to an **autoheal sidecar** (e.g. `willfarrell/autoheal`) — and crucially, that step **reuses the same `nc` healthcheck** as its trigger, so building the check now is **forward-compatible**, not rework. Also deferred: a shared health convention (giving the backend and bot their own healthchecks too), stats-port monitoring, and an external/backend-side health probe for alerting. Each has a revival trigger recorded in the companion route-map.

### The buildable pieces

The companion **`routelister.md`** (kept in this inquiry's folder) lists ten typed onward routes — three build (the `nc` stanza, the `start_period`, the `depends_on` wiring), three epistemic/doc (confirm against the live gateway, document the true scope, correct the R8 finding), and four deferred seeds (autoheal, the shared convention, the stats port, the external check).

## Next Actions

### MUST

- **What:** Add the `nc` connect-and-EOF healthcheck to the `telegram-bot-api` service in `docker-compose.yml` — `nc -w 1 127.0.0.1 8081 </dev/null` (shell) or the `CMD` exec equivalent — with `interval`/`timeout`/`retries` at sane defaults (~30s / 5s / 3) and a **`start_period`** (~10–20s).
  - **Who:** infra (a compose edit).
  - **Gate:** condition-bound — the gateway's availability floor; do before real traffic.
  - **Why:** the verified, token-free, no-custom-image liveness/readiness signal. Do NOT use `nc -z` or `/dev/tcp` (both verified to mis-report).

- **What:** Wire `depends_on: condition: service_healthy` on the bot and backend (for `telegram-bot-api`), replacing the bare `depends_on`.
  - **Who:** infra (a compose edit).
  - **Gate:** condition-bound — after the healthcheck exists.
  - **Why:** the healthcheck's main launch payoff — the bot/backend wait for a *ready* gateway, avoiding boot-time connection errors. (Strongly recommended; the healthcheck is near-cosmetic without it.)

- **What:** Confirm the line against the **live** gateway once it runs with real `api_id`/`api_hash` — verify `nc -w 1 127.0.0.1 8081 </dev/null` exits 0 against the persistent HTTP server (the verification used a listener that closed; a real server holds the connection, so the `-w 1` timeout path is unconfirmed).
  - **Who:** whoever first runs the gateway (a one-line check).
  - **Gate:** condition-bound — before relying on the healthcheck in production.
  - **Why:** closes the one load-bearing claim not yet empirically settled; fallback if it fails is `wget --spider` against a known-200 path.

### COULD

- **What:** Document the healthcheck in `how_to_run_gateway.md` — the `nc` check, the `depends_on` wiring, and the **load-bearing clarification that a healthcheck = readiness + visibility, NOT auto-restart** (with the deferred set + revival triggers).
  - **Who:** a doc update.
  - **Gate:** condition-bound — alongside the compose change.
  - **Why:** prevents a future reader from re-assuming the healthcheck recovers the SPOF.

- **What:** Correct the R8 phrasing in `devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/finding.md` — separate "restart policy" (crash recovery) from "healthcheck" (readiness/visibility); add an `impacted_by:` cross-link to this inquiry.
  - **Who:** a finding edit.
  - **Gate:** condition-bound — anytime; independent of the build.
  - **Why:** keeps the R8 finding honest about the mechanism; this inquiry resolves R8's healthcheck sub-decision.

### DEFERRED

- **What:** An **autoheal sidecar** (or orchestrator) that consumes the gateway's `unhealthy` status and restarts it — true health-driven restart; reuses this healthcheck as the trigger (no rework).
  - **Gate:** observable — when "wedged-but-alive" downtime bites, or at the HA scaling step.
  - **Why (if revived):** the actual SPOF-recovery the R8 posture ultimately wants.

- **What:** A shared health convention (backend + bot healthchecks too); stats-port (8082) monitoring; an external/backend-side health probe for alerting.
  - **Gate:** observable — when the startup chain / observability / cross-process alerting is wanted.
  - **Why (if revived):** a cleaner end-to-end `depends_on` chain; richer signals than up/down.

## Reasoning

The recommendation — a token-free in-image `nc` connect-and-EOF healthcheck, scoped to readiness, with the restart story deferred — is held with high confidence because its load-bearing claim was settled by **running the actual image**, not by argument. The critique's strongest prosecution ("any `nc` check is a trap — `nc -z` is broken") was real and was defeated only by the empirical exit-code test, which is the strongest possible external anchor.

**What was rejected, and why:**

- **Option 1 (`/dev/tcp`)** — killed: `/dev/tcp` is a bash feature and the image has no bash; the shell errors on it. The research's "Recommended" option does not run.
- **`nc -z`** (the obvious fallback) — killed: verified to return exit 1 even on an open port on this busybox, which would mark a healthy gateway unhealthy. The connect-and-EOF form is the fix.
- **Deep `getMe` check** — killed at launch: it needs the bot token in the gateway's environment (which the gateway doesn't hold), frictions the secrets discipline, and — because plain compose doesn't act on `unhealthy` — its extra signal is inert until an autoheal consumer exists. Its revival is *with* autoheal, at scale.
- **Custom `curl` image (Options 2/3)** — killed: unnecessary, because the image already ships `nc` and `wget`; a custom image only buys `curl`-specific features no one here needs.
- **An external/backend-side check** — deferred, not adopted at launch: it can't gate Docker's `depends_on: service_healthy` (only a container's own healthcheck can), so it doesn't deliver the launch payoff; it's a fine monitoring/alerting add later.

**The correction to carry forward:** the R8 finding implied a healthcheck auto-restarts the gateway. In plain compose it does not. Stating the three mechanisms separately — restart-on-exit (crashes), healthcheck (readiness + visibility), autoheal (health-driven restart, deferred) — is the honest model.

## Open Questions

### Monitoring
- **The live-server `-w` timeout** — whether `nc -w 1 ... </dev/null` exits 0 against the persistent running gateway (vs the test listener that closed). Observable the first time the gateway runs with real credentials; the MUST "confirm against the live gateway" closes it.

### Refinement Triggers
- **The `start_period` value** — set it just above the gateway's measured cold-boot time once observable.
- **The deferred set re-opens** on its recorded triggers: autoheal when "wedged-but-alive" downtime bites or at HA; the shared convention / stats / external check when the startup chain, observability, or alerting is wanted.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
No, the aiogram/telegram-bot-api image does not ship with curl or wget. [Alpine/busybox; only the telegram-bot-api binary + an entrypoint.] No open /health route. Three options:
Option 1 (Recommended): native shell TCP check via /dev/tcp — ash -c "exec 3<>/dev/tcp/127.0.0.1/8081 && ..." — shallow, token-free, no extra packages.
Option 2: a custom image layering curl, then either a token-free GET / (returns 404 but proves the engine is up) or a deep getMe with the bot token.
Option 3: the stats port (TELEGRAM_STAT=1 → port 8082), still needing curl or a native TCP mechanism.

which one makes more sense for our case and why?
```

</details>
