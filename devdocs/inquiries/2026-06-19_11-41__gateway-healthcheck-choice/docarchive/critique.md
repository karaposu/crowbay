# Critique — Gateway Healthcheck Choice

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_11-41__gateway-healthcheck-choice/_branch.md` (+ all prior outputs: surfacing, sensemaking, decomposition, innovation — the problem context + the candidates E1–E8).

---

## (a) Dimensions (weighted, extracted from sensemaking)

| Dim | Asks | Weight | Critical? |
|---|---|---|---|
| **D1 Works-as-written** | does the chosen line actually run + discriminate healthy/unhealthy on THIS image? | 0.25 | **CRIT** |
| **D2 Purpose-fit / consumer-honesty** | does it tie the healthcheck to what consumes it (readiness, NOT auto-restart) + avoid false confidence? | 0.20 | **CRIT** |
| **D3 Proportionality / simplicity** | simplest sufficient for launch (no custom image, no token)? | 0.15 | — |
| **D4 Security / secrets-fit** | no bot-token exposure; fits secrets-in-`.env`? | 0.15 | **CRIT** |
| **D5 Coherence with R8 + compose** | corrects (not contradicts) R8; integrates with `restart: unless-stopped` + the services? | 0.10 | — |
| **D6 Forward-compatibility** | the launch choice extends to the scale story (autoheal) without rework? | 0.10 | — |
| **D7 Edge-coverage honesty** | honestly bounds what's NOT covered (wedged-but-alive; cold-boot)? | 0.05 | — |

**Frame-premise test** (the candidate-space rests on inherited commitments — R8 + the surfacing facts):
1. **"the image is busybox, has `nc`/`wget`, lacks bash/curl/dev-tcp"** — if wrong, the whole answer flips. → **VERIFIED by running the image (external anchor). HOLDS.**
2. **"plain compose does not restart on `unhealthy`"** — if wrong, the healthcheck WOULD auto-restart and the deep check would be worth more. → documented Docker semantics (`restart:` acts on exit; health-based restart needs Swarm/orchestrator/autoheal). **HOLDS** (well-established; the empirical confirm is "compose has no unhealthy→restart action").
3. **"a healthcheck without a consumer is near-decorative" (E2)** — if wrong, visibility alone justifies it. → **partially wrong** — `docker ps` health visibility has nonzero standalone value. Drives the E2 REFINE below.

---

## (b) Fitness Landscape

- **Viable:** token-free, in-image, **verified-working**, readiness-purpose, forward-compatible → the **`nc` connect-and-EOF check + `depends_on: service_healthy` + `start_period` + honest "≠ auto-restart" docs.**
- **Dead (verified):** anything that doesn't run on the image — research **Option 1 (`/dev/tcp`)** AND **`nc -z`** (both empirically return nonzero on an OPEN port → false-unhealthy); anything needing the bot token in the gateway (**deep `getMe`**); any claim the healthcheck **auto-restarts**.
- **Boundary:** the **external/backend check** (works as monitoring, can't gate `depends_on`); the **stats port** (works, extra config); **deep `getMe`** (works, but token + inert-without-autoheal).
- **Unexplored (bounded):** the `-w 1` timeout behavior of connect-and-EOF against the **live, persistent** gateway (vs the test listener) — a 1-line build-time confirmation once real creds exist.

---

## (c) Candidate Verdicts (adversarial)

### E1 — the `nc` connect-and-EOF check — **SURVIVE** (external-anchor VALIDATED)
- **Prosecution:** "any `nc` check is a trap — `nc -z` returns exit 1 even on an OPEN port (verified)." Also: "a TCP connect is a liar; the port can be open while the server is wedged."
- **Defense:** the **empirical run** discriminates: `nc -w 1 127.0.0.1 8081 </dev/null` → **OPEN exit 0 / CLOSED exit 1**. `-z` is the trap; connect-and-EOF is the fix. The wedged-case is out of scope at launch (D7) and not actioned by ANY healthcheck in plain compose anyway.
- **Collision:** defense wins on D1 (the run is the external anchor). **Residual:** the `-w 1` timeout against the *live persistent* server (the test used a listener that closed) — confirm in the build.
- **Verdict: SURVIVE** with one build-confirm caveat. Passes D1 (verified), D2, D3, D4 (token-free), D6.

### E2 — "P1+P2 are a package; healthcheck w/o `depends_on` is near-decorative" — **REFINE**
- **Prosecution:** even without `depends_on`, the healthcheck gives `docker ps` health **visibility** AND is the **autoheal substrate** — so "near-decorative" overstates it (Frame-premise #3).
- **Defense:** the **ordering** payoff is the main launch reason to add+tune it; visibility alone rarely justifies the work.
- **Collision:** prosecution lands partially. **Verdict: REFINE** — soften to: *"the healthcheck's launch payoff is maximized by `depends_on: service_healthy`; without it, value drops to **visibility + future-substrate** (still worth adding, but `depends_on` is the reason it's more than cosmetic)."* Keep `depends_on` as **strongly recommended**, not "P1 is useless without it."

### E3 — `start_period` is REQUIRED — **SURVIVE**
- **Prosecution:** "the server binds fast; is `start_period` needed?" **Defense:** tdlib init + first-request can take seconds; without it the container can flap `unhealthy` at boot and `depends_on` mis-waits. `start_period` costs nothing even if boot is fast. **Verdict: SURVIVE** (value ~10–20s; exact value a minor tune-open).

### E4 — the coverage map · E5 — forward-compatibility — **SURVIVE**
- E4 (restart=crash · nc=readiness · wedged=deferred): an honest accounting; no substantive prosecution. **SURVIVE.**
- E5: autoheal (`willfarrell/autoheal`) consumes the container's **existing** HEALTHCHECK unhealthy status → the same `nc` check becomes the restart trigger, **no rework**. **SURVIVE.**

### Rejected candidates (verified positions)
- **Deep `getMe`** — **KILL at launch.** D4: needs the bot token in the gateway (which holds only `TELEGRAM_API_ID/HASH`); D2: its unhealthy signal is inert without an autoheal consumer. *Seed:* revive WITH autoheal at scale (then the deep signal becomes actionable).
- **curl custom image** — **KILL at launch.** D3: unnecessary — built-in `nc` covers it. *Seed:* revive only if a curl-specific feature (granular `http_code`) is ever needed.
- **stats port (8082)** — **DEFER (boundary).** Works but needs `TELEGRAM_STAT=1` + a query tool for marginal benefit over the TCP check.
- **external/backend check** — **DEFER (boundary).** Valid as cross-process monitoring; can't gate `depends_on`. Revive if alerting is wanted.

---

## (d) Coverage Map

- D1 Works-as-written — **covered + externally validated** (ran the image; `nc -z` dead, connect-and-EOF works). The dimension that killed the research's recommendation.
- D2 consumer-honesty — covered (the readiness-not-restart reframe holds; E2 refined).
- D3/D4 proportionality+security — covered (token-free, no custom image survives; deep/curl killed).
- D5 coherence — covered (corrects R8's conflation; integrates with restart-on-exit).
- D6 forward-compat — covered (autoheal reuses the check).
- D7 edge-honesty — covered (wedged-but-alive + cold-boot explicitly bounded).
- **Thin spot:** the live-server `-w` timeout (E1 residual) — flagged for build, not landscape-blocking.

---

## (e) Signal: **TERMINATE** — ranked survivors

1. **E1** the `nc` connect-and-EOF healthcheck (externally validated) — the answer's core.
2. **E3** `start_period` (required) + **E2-refined** `depends_on: service_healthy` (strongly recommended) — the package around it.
3. **E4/E5** the coverage map + forward-compat framing (the honest scope + the staged restart story).
4. Deferred: E7 shared-health-convention, E8 autoheal (true health-restart), stats-port, external check.
5. Killed at launch: deep `getMe`, curl custom image, **`nc -z`**, research **Option 1 (`/dev/tcp`)**.

**The corrected answer:** use a **token-free in-image `nc` connect-and-EOF TCP check** as the gateway's Docker healthcheck, with a tuned `start_period`, wired to `depends_on: condition: service_healthy` — its honest scope is **readiness + visibility, not auto-restart** (corrects R8); the restart story is a forward-compatible, deferred autoheal step.

---

## (f) Convergence Telemetry

- **Dimension coverage:** 7 dimensions, all discriminating (D1 killed Option 1 + `nc -z`; D4 killed deep getMe; D3 killed curl). No noise dimensions.
- **Adversarial strength:** **STRONG** — the prosecution that "any nc check is a trap" was a real advocate-pause hit, defeated only by the empirical run; E2 was genuinely refined; three candidates KILLED.
- **Landscape stability:** STABLE (the viable region is a single point — the connect-and-EOF package).
- **Clean SURVIVE exists:** YES — E1, with external-anchor evidence.
- **External-grounding:** **VALIDATED, not quarantined** — the load-bearing claim was tested by *running the actual image* (the strongest external anchor: an empirical artifact), not argued structurally.
- **Failure modes checked:** Wrong-Dimensions (no — D1 was load-bearing + empirically tested) · Rubber-Stamping (no — 3 KILLs + 1 REFINE) · Nitpicking (no — E1 survived its residual; defense present) · Dimension-Blindness / Axis-Absence (no — D1 "works-as-written" spanned the failure plane the research fell through) · False-Convergence (no — clean SURVIVE with evidence) · External-Grounding-Absence (no — ran the image) — **none fired.**
- **Signal: TERMINATE. Output: PROCEED.** Carries to CONCLUDE: 1 correction (`nc -z` is also dead → connect-and-EOF is the only working line) + 1 refinement (E2 — `depends_on` strongly-recommended, not "P1 is useless without it") + 1 build-confirm (the live-server `-w` timeout) + the deferred set.
