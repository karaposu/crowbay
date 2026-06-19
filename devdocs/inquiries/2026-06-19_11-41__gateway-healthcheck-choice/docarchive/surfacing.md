# Surfacing — Gateway Healthcheck Choice

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_11-41__gateway-healthcheck-choice/_branch.md`

(Goal: a justified recommendation — which healthcheck approach fits our self-hosted Telegram gateway, decided by our constraints; option-set-closure held open; the research's "Option 1 recommended" treated as a claim to verify.)

---

## Mode + Entry

- **Mode:** hybrid — `artifact` (concrete territory: the actual `aiogram/telegram-bot-api` image + our `docker-compose.yml` gateway service) + `possibility` (the healthcheck solution space). **Entry:** signal-first (purpose given).
- **Territory:** explicit-bounded — (A) the image's real tool inventory [VERIFIED by probe], (B) the corrected solution space, (C) what consumes a healthcheck in our compose, (D) our-case constraints. No boundary-discovery sub-phase.
- **Focus-deep fired** on Region A (the load-bearing fact): ran the image to verify ground truth rather than inherit the research's claims.

---

## Traversal Trace

### Region A — The image's ACTUAL capabilities (VERIFIED; `docker run aiogram/telegram-bot-api:latest`)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| A1 | `/bin/sh → /bin/busybox`; `ash` present; **`bash` ABSENT** | core | HIGH | Alpine + BusyBox v1.37.0 |
| A2 | **`/dev/tcp` test FAILS** in the image's shell: `sh: can't create /dev/tcp/127.0.0.1/8081: nonexistent directory` | core | HIGH | **Decisive: Option 1 as written is BROKEN** — `/dev/tcp` is a bash feature; busybox ash has no such virtual path |
| A3 | **`nc` PRESENT** (`/usr/bin/nc`, busybox applet) — but usage shows only connect/listen, **no `-z`** | core | HIGH | TCP check viable via connect-and-EOF, not `-z` |
| A4 | **`wget` PRESENT** (`/usr/bin/wget`, busybox applet) — **has `--spider`** ("$? is 0 if exists") | core | HIGH | research's "no wget" claim is FALSE |
| A5 | **`curl` ABSENT** | core | HIGH | confirms the research (the one claim it got right) |
| A6 | no `/health` route on the binary; everything is `/bot<token>/...` | sub | HIGH | token-free HTTP can only hit `/` → 404 |

### Region B — The CORRECTED solution space (grounded in A)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| B1 | **Shallow TCP check via built-in `nc`** (`nc -w 1 127.0.0.1 8081 </dev/null`) — token-free, no custom image | core | HIGH | the *corrected Option 1*: same intent, using the tool that exists |
| B2 | Token-free HTTP via `wget --spider http://127.0.0.1:8081/` → **FAILS** (server returns 404 for `/` → `--spider` non-zero) | core | HIGH | a trap: looks token-free but reports a healthy server as unhealthy |
| B3 | Deep HTTP via `wget --spider .../bot$TOKEN/getMe` → works, **no custom image**, but needs the bot token in the gateway env | core | MED | end-to-end "can reach Telegram"; token-exposure cost |
| B4 | Custom image + `curl` (research Option 2) | sub | HIGH | **largely unnecessary** now — built-in `nc`/`wget` cover the need; curl only buys granular `http_code` handling |
| B5 | Stats port 8082 (`TELEGRAM_STAT=1`, research Option 3) queried by built-in `nc`/`wget` | sub | MED | token-free vitality; the research's "needs curl/custom image" is FALSE — built-ins suffice |
| B6 | **4th option (option-set-open):** external/backend-side check — the Python backend (`httpx`) probes the gateway, no in-container healthcheck | side | MED | de-risks but adds backend coupling; doesn't drive `depends_on` |

### Region C — What CONSUMES a healthcheck in our compose (decisive purpose nuance)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| C1 | gateway is **internal-only** (no published host port) → the healthcheck must run **in-container** → the in-container tool inventory (Region A) is exactly what matters | core | HIGH | rules out host-side probes for the Docker healthcheck |
| C2 | `restart: unless-stopped` is set, **but it restarts on container EXIT, not on `unhealthy`** — a Docker healthcheck does **NOT** auto-restart the container in plain compose | core | HIGH | **major nuance**: "healthcheck → auto-restart the SPOF" is NOT automatic |
| C3 | a healthcheck's real payoff in plain compose = **`depends_on: condition: service_healthy`** (backend/bot wait for the gateway to be ready) + `docker ps` health visibility | core | HIGH | this is the concrete value the healthcheck buys us today |
| C4 | auto-restart-on-unhealthy needs an extra actor (Swarm, or a `willfarrell/autoheal` sidecar) — not the healthcheck alone | sub | MED | the path if we truly want unhealthy→restart |
| C5 | R8 launch posture = single instance + auto-restart; the healthcheck serves it **partially** (readiness-ordering + visibility, not restart) | sub | HIGH | reconciles with the telegram-bot finding |

### Region D — Our-case constraints (the deciding lens)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| D1 | secrets-only-in-`.env` discipline → a token-bearing healthcheck (deep `getMe`) puts the bot token in the gateway's command/env | core | HIGH | friction with the project's security posture |
| D2 | the WHY-axis **simplicity** motivation → avoid a custom image / extra build if a built-in tool suffices | core | HIGH | favors B1/B5 over B4 |
| D3 | the gateway env has `TELEGRAM_API_ID/HASH`, **not the bot token** (only the bot service holds `BOT_TOKEN`) → deep `getMe` would require injecting `BOT_TOKEN` into the gateway | core | HIGH | kills the deep option's convenience |
| D4 | low launch volume + proportionate posture → a shallow liveness/readiness check is proportionate; deep end-to-end is over-engineering at launch | sub | HIGH | favors the shallow TCP check |

---

## State Summary

- **Territory echo:** the gateway healthcheck decision — the image's real capabilities + the corrected option space + what consumes the check + our constraints.
- **Purpose echo:** pick the approach that fits our gateway, grounded in our constraints; verify the research's claims.
- **Coverage map:**
  - Region A (image capabilities): **confirmed** (verified by running the image) — aggregate core.
  - Region B (solution space): confirmed — aggregate core.
  - Region C (consumers): confirmed — aggregate core.
  - Region D (constraints): confirmed — aggregate core.
- **Confirmed-absent:** none (every region carried relevant items).
- **Concept-names list:**
  - `option-1-broken` (structural-reference, A2) — the recommended `/dev/tcp` check does not run on busybox ash.
  - `busybox-nc-no-z` (vocabulary, A3) — `nc` exists but has no `-z`; use connect-and-EOF.
  - `busybox-wget-spider` (vocabulary, A4) — built-in `wget --spider` exists; token-free on `/` fails (404).
  - `corrected-shallow-tcp` (coined-term, B1) — `nc -w1 host 8081 </dev/null`, the working stand-in for Option 1.
  - `custom-image-unnecessary` (structural-reference, B4) — built-ins remove the need for the curl image.
  - `healthcheck-not-autorestart` (coined-term, C2) — plain compose does not restart on `unhealthy`.
  - `depends-on-service-healthy` (vocabulary, C3) — the real payoff: startup ordering + visibility.
  - `token-in-gateway-problem` (coined-term, D3) — deep `getMe` needs the bot token, which the gateway doesn't hold.
  - `external-backend-check` (coined-term, B6) — the 4th option held open by option-set-closure.
- **Recency distribution:** image probe = live (today); compose/config artifacts = this session's edits. (Descriptive only.)
- **Frontier flags:**
  - Verify the exact exit semantics of `nc -w1 host port </dev/null` on connect-success vs refused (sensemaking/critique).
  - Decide what the healthcheck is actually FOR (ordering+visibility vs true auto-restart) — drives whether C4's autoheal sidecar is in scope.
  - The option-set-closure axis (B6 external check) stays open for sensemaking to weigh vs the in-container check.
- **Workspace-populated:** `{populated: true, populated-at: 2026-06-19_11-4x, extent: 4 regions / 20 items}`.

---

## Telemetry

- Mode: hybrid (artifact + possibility) · Entry: signal-first
- Cycles: 4 (one per region) · Items: 20 · Tags: core 14 / sub 6 / side 1 (B6 counted in sub bucket above as side) / umbrella 0
- Sub-phase fired: no (explicit-bounded) · Focus-deep fired: yes (Region A, live image probe)
- Convergence: territory exhaustively traversed; no item filtered at uncertain-relevance; nothing rejected
- Workspace-overload: not triggered
- Failure modes checked — LAYER 1: Missed-relevance (guarded: probed ground truth instead of trusting the research) · Surfaced-irrelevance (none) · Over-coverage (no) · Territory-mis-binding (no) · Workspace-overload (no) · Artifact under-spec (no) · Recency-bias (n/a) — none fired. LAYER 2: Interpretive-overstep (held to item-tagging; the *interpretation* — which option wins — is left to sensemaking) · Purpose-loss (no) · Self-coupling (no) — none fired.
- `items_with_mtime`: 0 · `items_without_mtime`: 20 (facts/options, no filesystem backing)
- **Self-assessment: PROCEED** — the decisive ground truth is surfaced and verified; the option space is corrected; the consumer nuance (healthcheck ≠ auto-restart) and the constraint lens are on the table for sensemaking.
