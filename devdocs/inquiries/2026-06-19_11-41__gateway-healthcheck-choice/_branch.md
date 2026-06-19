# Branch: Gateway Healthcheck Choice

## Source Input

```text
No, the aiogram/telegram-bot-api image does not ship with curl or wget. The official repository uses a multi-stage build based on Alpine Linux. The final layer strips out all build-essential packages and explicitly avoids adding overhead utilities. It installs a minimal set of runtime dependencies via apk add (such as libcrypto, libssl, stdc++) and copies over only the compiled telegram-bot-api binary and an entrypoint script. Because the binary does not offer an open /health route, a standard healthcheck requires strategic adjustments. The best options are detailed below.

Option 1: Use Native Shell TCP Checks (Recommended). Since Alpine includes bash or ash, you can leverage built-in /dev/tcp device files directly within a Docker healthcheck command without installing any extra packages. This is a shallow check (verifying the port is responsive), but it does not require passing exposed credentials.
healthcheck:
  test: ["CMD", "ash", "-c", "exec 3<>/dev/tcp/127.0.0.1/8081 && echo -e 'GET / HTTP/1.1\r\nHost: localhost\r\n\r\n' >&3 && close 3"]
  interval: 30s
  timeout: 5s
  retries: 3

Option 2: Build a Custom Image with curl. If a token-free endpoint check or deep validation is necessary, create a custom Dockerfile that layers curl directly onto the official aiogram base image.
FROM aiogram/telegram-bot-api:latest
USER root
RUN apk add --no-cache curl
Then either Shallow Route (Token-Free): curl -f http://localhost:8081/ (returns HTTP 404, which still proves the engine is up; if -f fails on 404 use CMD-SHELL with grep -E '404'); or Deep Route (With Token): curl -f http://localhost:8081/bot${TELEGRAM_BOT_TOKEN}/getMe (end-to-end check that the local instance can talk to Telegram).

Option 3: Use the Statistics Port. If the internal engine metrics are exposed using the TELEGRAM_STAT=1 environment flag, the server opens port 8082. Querying this port yields live server metrics and acts as an excellent, token-free vitality check. However, this still requires a custom image containing curl or a native TCP verification mechanism targeting port 8082.

which one makes more sense for our case and why?
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-19_11-41__gateway-healthcheck-choice/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** I1
- **Verdict:** HIGH-PROCEED
- **Flagged conditions:** none

## Question

**Literal statement (I1):** "Which one [of the three healthcheck options] makes more sense for our case, and why?"

The three options are: **(1)** a native shell TCP check via `/dev/tcp` (no extra packages, shallow port-up check, no credentials); **(2)** a custom image layering `curl`, then either a token-free shallow `GET /` (expects 404) or a deep `getMe` with the bot token; **(3)** the stats port (8082) via `TELEGRAM_STAT=1`, still needing curl or a TCP mechanism.

**What kind of ask this carries (MQ1 verdict-axis ambiguities):**
- A single pick-one-with-justification, **vs** a comparative trade-off map of all three.
- Decision-only ("Option X"), **vs** decision + the concrete drop-in healthcheck config for our `docker-compose.yml`.
- Generic best-practice, **vs** an answer grounded in *our* specific constraints ("our case" pulls toward the latter).

**What action-endpoints are plausible (MQ3 intent-axis ambiguities):**
- `select-within-the-3` **vs** `reframe-the-mechanism` — pick among the presented three, **vs** decide whether a Docker-healthcheck-inside-the-gateway is even the right mechanism vs an external check (e.g., the Python backend probing the gateway).
- `healthcheck-purpose` — is the probe FOR **liveness → auto-restart** (recover the SPOF), FOR **`depends_on` startup-ordering**, or FOR **observability**? The "more sense" criterion shifts with the purpose.

## Goal

**Deliverable shape (Deconstruct):** a **justified recommendation** — a decision ("use approach X") plus the reasoning that picks it over the alternatives; optionally the concrete healthcheck config (compose snippet) and any prerequisite (a custom Dockerfile or an env flag). **Bounds:** the gateway container's health-probing within our existing compose deployment; does not extend to the broader HA/monitoring posture (the deferred half of R8) unless the answer chooses to touch it.

**Why a good answer might be wanted (MultiDepth WHY-axis ambiguities — preserve as open):**
- `reliability-driven` — hardening the gateway SPOF before real traffic so it auto-recovers (the healthcheck exists to drive auto-restart).
- `simplicity/maintenance-driven` — AVOID standing up a custom image (Options 2 & 3 need one); keep the deployment lean.
- `security-driven` — avoid exposing the bot token in a healthcheck command/env (consistent with secrets-only-in-`.env`).
- `correctness-driven` — a sense that "Option 1 (Recommended)" rests on a shaky premise (the `/dev/tcp`-on-`ash` claim), and a wish for a *verified* answer over the research's default.

**Context downstream needs that isn't in the raw input (MQ2 context-need ambiguities):**
- **verdict:** the image's **actual** shell/tool inventory — does busybox `ash` really support `/dev/tcp` (a *bash* feature, not POSIX/busybox)? is `nc` present? a busybox `wget`? This is the load-bearing unknown.
- **verdict:** our deployment shape — internal-only network (no published host port), the bot reaching the gateway as `telegram-bot-api:8081`, polling not webhook, the R8 launch posture (single instance + `restart: unless-stopped`, already set).
- **kinds:** the deciding criteria — simplicity / no-new-image-to-maintain / credential-exposure / depth-of-check / *what consumes the result* (auto-restart vs `depends_on: service_healthy`).
- **stance:** launch-now-proportionate vs scale-future-proof; security-first vs deep-operational-confidence.

**Negative spec / boundary (MQ4):**
- `option-set-closure` — the answer may stay **within the three** or name a **fourth** approach (external/backend-side check, or "no healthcheck at launch"). No explicit exclusion was stated; this is a soft boundary held open, not assumed.

## Considered Articulations

- **Item I1 — the healthcheck choice:**
  1. **In-set, our-case-grounded decision:** of the three, pick the one that best fits our gateway (internal network, no token exposure, single+auto-restart posture) and justify it over the other two.
  2. **Verify-then-decide (correctness):** pick an option, but first verify the load-bearing assumption — does the image's busybox shell actually support `/dev/tcp`, or what TCP/HTTP tool does the image really have — because "Option 1 recommended" may not run as written.
  3. **Open-set / reframe-mechanism:** recommend an approach that may include a fourth option the research omitted — an external/backend-side reachability check (the backend already has `httpx`) instead of an in-container Docker healthcheck — if it fits our case better.
  4. **Purpose-first:** decide by first pinning what the probe is FOR (liveness→auto-restart vs `depends_on` startup-ordering vs observability), since the right option depends on the purpose.
  5. **Decision-plus-implementation:** give the concrete, drop-in healthcheck config for our compose (not just the choice), grounded in what the image actually supports, ready to paste.

## Scope Check

Question covers goal. The question (choose among the healthcheck options for our gateway) and the goal (a justified recommendation grounded in our constraints) are aligned; the Deconstruct bounds (the gateway container's health-probing within our compose) match the ask.

**Specific-vs-pattern:** the question points at three *specific* presented options, but the goal holds `option-set-closure` open (a fourth approach is admissible). The inquiry should address the **specific three as the primary frame** while keeping the open-set/reframe variant live (a better fourth approach, if one exists for our case, is in scope) — per the user's "our case" grounding, the deciding lens is our constraints, not a generic ranking.

_No Layer Commitment (this is an ordinary engineering decision, not a discipline/protocol/framework artifact). No Synthesis Trigger (the inquiry uses prior context — the R8 posture, the compose I built — as substrate; it does not roll up two or more prior findings into one output)._
