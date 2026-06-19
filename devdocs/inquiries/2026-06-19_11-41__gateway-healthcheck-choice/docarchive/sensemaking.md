# Sensemaking — Gateway Healthcheck Choice

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_11-41__gateway-healthcheck-choice/_branch.md` (+ prior `surfacing.md`)

---

## SV1 — Baseline

Pick one of the three healthcheck options for the gateway. The research recommends Option 1 (a native `/dev/tcp` TCP check) — shallow, no credentials, no custom image — so probably go with that.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- **C-img** [VERIFIED]: the image is Alpine/busybox — `bash` ABSENT, `/dev/tcp` UNSUPPORTED, `curl` absent; `nc` + `wget` PRESENT (busybox applets, v1.37.0).
- **C-internal**: the gateway is internal-only (no published host port) → the healthcheck must run **in-container**.
- **C-secrets**: secrets only in `.env`; the gateway env holds `TELEGRAM_API_ID/HASH`, **not** the bot token (only the bot service holds `BOT_TOKEN`).
- **C-restart** [VERIFIED mechanics]: `restart: unless-stopped` acts on container **EXIT**, not on `unhealthy` — a Docker healthcheck does not restart the container in plain compose.
- **C-proportionate**: low launch volume; the R8 posture is "proportionate to launch."

**Key Insights**
- **KI-broken**: the research's *recommended* option is the one that fails — Option 1 doesn't execute on this image.
- **KI-builtins**: `nc` + `wget` exist → "needs a custom image" is false; a no-custom-image check is achievable.
- **KI-consumer**: a healthcheck's value = **what consumes it**. In plain compose that's `depends_on: condition: service_healthy` (ordering) + `docker ps` visibility — **not** auto-restart.
- **KI-token-inert**: a deep `getMe` check needs the bot token in the gateway env AND its extra "unhealthy" signal is **inert** without a consumer that acts on unhealthy (which plain compose lacks).

**Structural Points**
- The decision is two **coupled** sub-decisions: (1) the probe **mechanism** (TCP-via-nc / HTTP-via-wget / curl-custom / stats-port / external); (2) the probe **purpose/consumer** (readiness-ordering / visibility / true-restart).
- Viable shallow candidates collapse to **TCP-via-nc** once `wget --spider /` is excluded (404 → false-unhealthy).

**Foundational Principles**
- **FP-proportionality**: the check should match the launch phase (shallow now; deep/HA later).
- **FP-simplicity**: avoid a custom image / token exposure if a built-in suffices.
- **FP-verify**: decide on the verified image, not the research's claims.

**Meaning-Nodes:** "liveness vs readiness vs end-to-end"; "what consumes the verdict."

### SV2 — Anchor-informed
The question is not "which of the 3." Given the image actually has `nc`+`wget` (not `/dev/tcp`, not `curl`), and given a healthcheck in plain compose buys ordering+visibility (not restart), the real question is: *what shallow in-container probe should we use, and is a healthcheck even the right tool for the SPOF-restart worry?* Option 1 is out (broken); the live choice is the corrected `nc` check + whether the restart goal needs a separate mechanism.

*Meta-inspection (post-SV2): H4 concept-names ("liveness/readiness/end-to-end", "corrected-shallow-tcp") are real structural distinctions. H5 motivating-example = the live image probe (the actual image we run), not an unrepresentative sample — solid.*

---

## Phase 2 — Perspective Checking

- **Technical/Logical:** `nc` connect-check is the simplest working in-container probe; `wget --spider` on `getMe` works but needs the token; the stats port needs `TELEGRAM_STAT=1` + a query tool for marginal benefit.
- **Human/User (operator):** wants "is the gateway up?" in `docker ps` and the bot/backend to not start before the gateway is ready. A shallow check delivers both; the deep check adds little at launch.
- **Strategic/Long-term:** at scale you want HA + true health-based restart (autoheal/Swarm). The launch check should be the cheap floor that the scale story builds on — don't over-invest now.
- **Risk/Failure:** the dominant launch failure is process-crash / not-listening — caught by the TCP check *and* by restart-on-exit. The "port-open-but-wedged" failure is rarer AND a deep healthcheck doesn't help in plain compose (it flips status but doesn't restart). So the deep check's extra signal **doesn't convert to extra recovery** at launch.
- **Resource/Feasibility:** `nc` = zero new infra; `wget`-getMe = token injection; curl-custom = a Dockerfile to build+maintain; external = backend code. `nc` is cheapest.
- **Risk/Security:** a token in the gateway healthcheck = a copy of `BOT_TOKEN` in the gateway's env/command (visible in `docker inspect`) → widens the token's exposure surface; frictions the secrets discipline.
- **Definitional/Internal-consistency:** the R8 finding said "single instance + auto-restart (Docker restart policy + a healthcheck)" — phrasing that **conflates** two mechanisms. Ground truth (C-restart) shows the healthcheck does NOT drive restart in plain compose. Do not defend the R8 wording (status-quo bias); **correct** it: healthcheck = readiness+visibility; restart-on-exit = crash recovery; true health-restart = a separate consumer.
- **Phase/Calibration-State (required — phase-dependent rule):** "shallow at launch, deep+HA at scale" IS phase-dependent. Current phase = launch → the early-stage default is the shallow `nc` check + restart-on-exit; the deep/HA/autoheal story is a later phase, explicitly deferred.

### SV3 — Multi-perspective
The decision resolves toward a **shallow in-container TCP check via busybox `nc`** (the corrected Option 1): cheapest working probe, token-free, no custom image, proportionate. The deep/curl/stats options are over-investment or token-exposure. Crucially, the healthcheck's launch job is **readiness-ordering + visibility, NOT auto-restart** (restart-on-exit already handles crashes; true health-restart is a scale concern). The R8 "restart policy + healthcheck" phrasing should be corrected.

*Meta-inspection (post-SV3): H1 candidate-set — the shallow candidates (`nc` vs `wget --spider /`) collapse because `wget --spider /` is broken (404); viable shallow = `nc` only. H2 frame-scope — the right frame INCLUDES "what consumes the check" (else we answer the wrong question). H3 question-framing — "which of the 3" presupposes one is right, but the answer is a CORRECTED option the research mis-stated; the answer must correct the framing, not pick within it.*

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 — Is the answer one of the literal three options?
- **Counter:** "The research recommends Option 1; just use it."
- **Why it fails (structural):** VERIFIED by running the image — busybox ash emits `can't create /dev/tcp/...: nonexistent directory`; `/dev/tcp` is a bash feature and bash is absent. Option 1 literally does not execute. (A run, not precedent.)
- **Confidence:** HIGH.
- **Resolution:** the answer is a **corrected shallow TCP check via `nc`** (the working realization of Option 1's intent), not the literal Option 1.
- **Fixed:** probe tool = busybox `nc`; no `/dev/tcp`, no `curl`, no custom image for the basic check. **No longer allowed:** the literal `ash -c "exec 3<>/dev/tcp..."` healthcheck.

### Ambiguity 2 — What is the healthcheck FOR?
- **Counter:** "For auto-restarting the SPOF — R8 said restart policy + healthcheck."
- **Why it fails (structural):** plain compose does NOT restart on `unhealthy`; `restart: unless-stopped` acts on EXIT only. An unhealthy verdict flips `docker ps` status and gates `depends_on: service_healthy`, but does not restart. "Healthcheck → auto-restart" is mechanically false here (the R8 finding is precedent, not structural evidence).
- **Confidence:** HIGH.
- **Resolution:** launch purpose = **readiness-ordering** (`depends_on: condition: service_healthy`) + **visibility**. Crash recovery = `restart: unless-stopped` (separate). True health-restart (port-open-but-wedged) = a deferred scale-phase consumer (autoheal sidecar / orchestrator).
- **Fixed:** the healthcheck is readiness+visibility, not restart. **Depends on this:** whether to wire `depends_on: condition: service_healthy` on bot/backend (recommended); whether autoheal is in scope (deferred).

### Ambiguity 3 (load-bearing: "shallow is enough") — shallow TCP vs deep getMe?
- **Counter:** "A shallow port check is a liar — the port can be open while the server can't reach Telegram; only `getMe` proves real health."
- **Why it fails (structural):** proportionality-bounded. The dominant launch failure (crash/not-listening) is caught by the TCP check + restart-on-exit. The rarer "port-open-but-can't-reach-Telegram" failure is **not actioned** by a deep healthcheck either, because an unhealthy verdict doesn't restart the container in plain compose — so the deep check's extra signal is **inert** at launch and only adds token exposure. The deep check earns its keep only once an autoheal/orchestrator consumes "unhealthy" — a scale concern.
- **Confidence:** HIGH (deep signal is inert without a consumer that acts on it).
- **Resolution:** shallow TCP-via-`nc` at launch; deep `getMe` (and the autoheal that would make it actionable) deferred to scale. **No longer allowed:** token-in-gateway-healthcheck at launch.

### Ambiguity 4 (option-set-closure) — reframe to an external/backend check?
- **Counter:** "The backend has `httpx`; have it probe the gateway and own health — skip the in-container tool fuss."
- **Why it fails (structural):** an external check does NOT integrate with Docker's healthcheck machinery — it can't gate `depends_on: condition: service_healthy` (only the container's own HEALTHCHECK does) and it puts gateway-liveness in the application layer (coupling). And since the in-container check is now a single `nc` line, the external check's reason-to-exist (avoiding tool fuss) evaporates.
- **Confidence:** HIGH for "in-container is the launch answer."
- **Resolution:** in-container `nc` healthcheck is the launch answer; external/backend health is a **deferred monitoring** option (revive if cross-process health/alerting is wanted).

### SV4 — Clarified
The answer is a **corrected shallow in-container TCP check via busybox `nc`**, whose launch purpose is **readiness-ordering + `docker ps` visibility**, NOT auto-restart. The literal Option 1 is dropped (broken); curl-custom, deep-getMe, and stats-port are over-investment / token-exposure at launch; the external/backend check is deferred monitoring.

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed:** probe tool = busybox `nc` (in-image); probe type = shallow TCP connect to `127.0.0.1:8081`; purpose = readiness + visibility; crash recovery = `restart: unless-stopped` (already set).

**Eliminated:** `/dev/tcp` (Option 1 literal — broken); curl custom image (unnecessary); deep `getMe` at launch (token exposure + inert signal); stats port at launch (extra config, marginal); `wget --spider /` (404 → false-unhealthy).

**Remaining viable / open:**
- The exact `nc` invocation + its connect-vs-refused **exit semantics** (e.g., `nc -w 1 127.0.0.1 8081 </dev/null`) — verify before shipping (frontier → critique/build).
- Whether to add `depends_on: condition: service_healthy` on bot/backend now (recommended; small DOF).
- Deferred (scale-phase): autoheal sidecar (true health-restart), deep `getMe`, stats port, external monitoring.

### SV5 — Constrained
Solution space reduced to one launch answer (the `nc` shallow check as the gateway's Docker healthcheck, consumed by `depends_on: service_healthy` + visibility) plus one verification (the exact `nc` line) and a clearly-bounded deferred set (everything that only pays off once an unhealthy-consumer or scale exists).

---

## Phase 5 — Conceptual Stabilization

### SV6 — Stabilized Model

**The decision, grounded in the verified image and how compose actually consumes a healthcheck:**

1. **Use a shallow in-container TCP check via the image's built-in busybox `nc`** (no custom image, no credentials). This is the working realization of the research's "Option 1" *intent*; Option 1 *as written* is broken (`/dev/tcp` is bash-only; the image has no bash).
2. **Its launch purpose is readiness-gating + visibility, not auto-restart.** Wire `depends_on: condition: service_healthy` on the bot/backend so they wait for a ready gateway; read health from `docker ps`. Crash recovery is already `restart: unless-stopped`. True "port-open-but-wedged" health-restart needs a separate consumer (autoheal sidecar / orchestrator) and is **deferred to scale**.
3. **Reject at launch:** curl-custom-image (built-ins suffice), deep `getMe` (needs the bot token the gateway doesn't hold, frictions the secrets discipline, and its signal is inert without an autoheal consumer), stats port (extra config, marginal), external/backend check (doesn't gate `depends_on`; a deferred monitoring option).
4. **Correct the R8 finding's "restart policy + healthcheck" phrasing** — it conflated two distinct mechanisms.

**Difference from SV1:** SV1 = "go with Option 1 (`/dev/tcp`) as recommended." SV6 = "Option 1 is broken on this image → use the corrected `nc` shallow check; and the deeper correction — a healthcheck in plain compose buys **readiness + visibility, not the auto-restart** the R8 framing implied; the restart goal is a separate, deferred mechanism."

---

## Self-Assessment (failure modes + telemetry)

- **Status-quo bias:** avoided — did not defend the research's Option 1 (falsified by a run) nor the R8 "restart+healthcheck" phrasing (corrected on mechanism).
- **Premature stabilization:** 4 ambiguities each tested with a structural counter; ≥3 perspectives produced new anchors (the consumer reframe, the token-inert insight, the proportionality bound). Not premature.
- **Anchor dominance:** the decision rests on three independent pillars (verified image-facts; compose consumer-mechanics; proportionality+secrets) — removing any one still leaves a standing case.
- **Perspective blindness:** the uncomfortable Risk perspective ("does shallow lie?") was checked (Ambiguity 3) and resolved on inert-signal + proportionality grounds, not dismissed.
- **Clean-resolution trap:** each resolution refuted its counter structurally (a run; compose mechanics), not by precedent.
- **Self-reference:** n/a (engineering decision).
- **Saturation:** perspectives saturated (last 2 only confirmed); SV1→SV6 delta is large (recommended option flipped + purpose reframed); anchors span 5 types. Ambiguity-resolution ratio: 4/4 resolved HIGH, 2 items flagged OPEN (exact `nc` line; depends_on wiring).
- **Verdict: PROCEED.** One correction (Option 1 broken → `nc`), one reframe (healthcheck = readiness+visibility, not restart), a bounded deferred set, and one OPEN verify (the exact `nc` invocation).
