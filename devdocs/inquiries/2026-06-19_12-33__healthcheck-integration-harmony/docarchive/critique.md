# Critique — Healthcheck Integration Harmony

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_12-33__healthcheck-integration-harmony/_branch.md` (+ all priors — the problem context + the candidates E1–E7).

---

## (a) Dimensions (weighted, extracted from sensemaking)

| Dim | Asks | Weight | Critical? |
|---|---|---|---|
| **D1 Deadlock-avoidance** | does the apply avoid hanging the stack on the unverified gate? | 0.25 | **CRIT** |
| **D2 Reversibility** | if it goes wrong, can we recover WITHOUT destructive git on the dirty tree? | 0.20 | **CRIT** |
| **D3 Launch-payoff preservation** | does the (staged) plan still deliver the healthcheck's value (ordering/visibility)? | 0.15 | — |
| **D4 Work-protection** | is the 60-change uncommitted work protected (commit-first)? | 0.15 | **CRIT** |
| **D5 Proportionality** | proportionate, not over-engineered for a small change? | 0.10 | — |
| **D6 Verifiability-without-creds** | can the backend gate be validated NOW, narrowing the unknown? | 0.10 | — |
| **D7 Forward-compat** | extends to CI/unattended later? | 0.05 | — |

**Frame-premise test** (the candidate-space rests on the prior finding + the verified facts):
1. **"the verified facts"** (60 uncommitted; image-without-curl; DB-at-head; `nc -z` broken) — **VERIFIED by the probes**. HOLDS.
2. **"hard gates risk deadlock on an unverified check"** — HOLDS (mechanism: unhealthy gateway → backend never starts → bot never starts).
3. **"`service_started` delivers the launch payoff" (the innovation's flip)** — **PARTIALLY**: it delivers ordering-to-*started*, not ordering-to-*ready*, so it loses the *transient-boot-error avoidance* that `service_healthy` gives. → drives the **E3 REFINE** below.

---

## (b) Fitness Landscape

- **Viable:** the **staged apply** — commit-first → add checks + `service_started` (visibility + ordering, no deadlock) → verify the backend gate now → harden to `service_healthy` after a validated boot; forward-edit fallback; generous `start_period`.
- **Dead:** "paste the YAML + plain `up`" (stale image deadlock); reverting a deadlock via **`git checkout`** on the dirty tree (the incident); claiming the gate is validated when it isn't.
- **Boundary:** hard-gates-now-+-fallback (works at an *attended* boot, but strictly dominated by staging — same payoff, more risk); the CI smoke-test (right, but deferred).
- **Unexplored:** the live gateway `nc` `-w` behavior (R4) — closes on the first real boot; intentionally not blocked-on.

---

## (c) Candidate Verdicts (adversarial)

### E1 — commit-first — **SURVIVE** (the least-reversible risk, cheapest fix)
- **Prosecution:** "committing onto a messy 60-change tree is premature / messy." **Defense:** commit on a **branch** (not `main`), which is fully reversible and *protects* work the `git checkout` incident already showed is losable. D2/D4 demand it. **Verdict: SURVIVE** — the #1 fix-first.

### E3 — STAGE the gate (soft now → harden after validation) — **SURVIVE (refined)** — the headline
- **Prosecution:** "`service_started` is weaker — the bot starts before the gateway is *ready*, so it hits transient boot errors; you've thrown away the readiness benefit." **Also:** "two-step (soft then hard) is more ceremony than just hard + a fallback."
- **Defense:** the transient is **benign and temporary** — aiogram retries, and it lasts only until the harden step; meanwhile staging removes the **deadlock** risk entirely on the load-bearing D1 axis, with **no creds needed to start safely**. Hard-gates-now is *strictly dominated*: same eventual payoff, more first-boot risk.
- **Collision:** defense wins on D1 (deadlock) + D2 (reversibility); prosecution lands a real caveat on D3.
- **Verdict: SURVIVE — REFINE the claim:** stage-1 (`service_started`) **does lose the transient-boot-error avoidance** (a benign, temporary cost) — state it honestly; stage-2 (`service_healthy`, after the validated boot) restores it. Net: strictly safer on the load-bearing axis, at a brief benign cost.

### E4 — verify the BACKEND gate now — **SURVIVE** (sub-claims empirically established)
- **Prosecution:** "the `${TELEGRAM_API_ID:?}` guard blocks compose without creds — you can't test anything." **Defense:** **dummy** creds satisfy the guard (established this session: `docker compose config`/`build` ran with `TELEGRAM_API_ID=000000`), the backend image **builds** (the `crowdjump-backend` image exists), the **DB is at head**, and `/health` = `SELECT 1` → 200. So the backend gate is validatable now (build the curl image → run backend standalone with dummy creds → confirm healthy), narrowing the first-boot unknown to **just the gateway `nc` line**. **Verdict: SURVIVE.** (Residual: curl-in-image, trivially confirmed on build — and it's part of applying anyway.)

### E2 — rebuild discipline · E5 — start_period hedge · E6 — forward-edit fallback — **SURVIVE**
- **E2:** the rebuild-trap is real (verified: the current image lacks curl) → `--build` is mandatory; a one-line runbook. **SURVIVE.**
- **E5:** a generous `start_period` (~40s) hedges the unverified `nc` line cheaply. **SURVIVE (minor).**
- **E6:** **incident-grounded** — reverting via `git checkout` on the dirty tree is dangerous (it already lost `api_client.py` once); the fallback MUST be a forward edit (soften the gate). Passes D2 decisively. **SURVIVE.**

### E7 — CI compose-boot smoke-test — **DEFERRED** (boundary)
- Right long-term (catches the trap pre-deploy), but exceeds the launch scope. **DEFER** — revive when unattended/CI deploys exist.

---

## (d) Coverage Map

- D1 deadlock — covered (staging removes it; the rebuild-trap + gate-hang both addressed).
- D2 reversibility — covered (branch-commit + forward-edit fallback; no destructive git).
- D3 launch-payoff — covered (E3 refined: ordering preserved via `service_started`; readiness restored at harden).
- D4 work-protection — covered (commit-first).
- D5/D6 proportionality+verifiability — covered (staging is cheap; the backend gate verifiable now).
- D7 forward-compat — covered (first-boot manual validation = the seed of the CI smoke-test).
- **Thin spot:** the live gateway `-w` behavior (R4) — flagged for first-boot, not landscape-blocking.

---

## (e) Signal: **TERMINATE** — ranked survivors

1. **E1 commit-first** — the one true fix-FIRST (protect the work; branch-commit).
2. **E3 stage-the-gate (refined)** — add checks + `service_started` now, harden to `service_healthy` after a validated boot. Supersedes hard-gates-now.
3. **E2 rebuild discipline + E4 verify-backend-gate-now + E6 forward-edit fallback** — the apply mechanics.
4. **E5** generous start_period (minor hedge).
5. Deferred: **E7** CI smoke-test.

**The answer to "should we resolve hidden issues first?":** **Yes — commit the tree first** (the severe, least-reversible, cheapest item), and **stage the gate** (soft now, harden after a validated boot) rather than hard-gate-now. The healthcheck *design* is harmonious; the integration risks live in *applying / sequencing / validating*, and staging neutralizes them.

---

## (f) Convergence Telemetry

- **Dimension coverage:** 7, all discriminating (D1 superseded hard-gates-now; D2 killed git-checkout-rollback; D4 forced commit-first). No noise.
- **Adversarial strength:** **STRONG** — the E3 prosecution (the `service_started` readiness loss) was a real advocate-pause hit, producing a genuine REFINE; hard-gates-now was effectively superseded, not rubber-stamped.
- **Landscape stability:** STABLE (the viable region is the single staged plan).
- **Clean SURVIVE exists:** YES — the staged plan, with E1 + E3-refined + E2/E4/E6 as the core.
- **External-grounding:** **VALIDATED, not quarantined** — the load-bearing facts (60 uncommitted, image-without-curl, DB-at-head, dummy-creds-compose, the built image) were *probed this session*, not argued.
- **Failure modes checked:** Wrong-Dimensions (no — D1/D2/D4 are the real risk axes) · Rubber-Stamping (no — E3 refined, hard-gates-now superseded, git-rollback killed) · Nitpicking (no — every candidate survived with caveats, none over-killed) · Dimension-Blindness/Axis-Absence (no — D2 reversibility spanned the git-incident plane) · False-Convergence (no — clean SURVIVE with evidence) · External-Grounding-Absence (no — probed) — **none fired.**
- **Signal: TERMINATE. Output: PROCEED.** Carries to CONCLUDE: the staged apply plan (commit-first → checks + `service_started` → verify-backend-now → harden after validated boot), the E3 refine (the benign transient cost of `service_started`), the forward-edit fallback, and the one first-boot open (R4).
