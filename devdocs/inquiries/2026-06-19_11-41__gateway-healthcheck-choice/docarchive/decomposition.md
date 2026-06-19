# Decomposition — Gateway Healthcheck Choice

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_11-41__gateway-healthcheck-choice/_branch.md` (+ prior `surfacing.md`, `sensemaking.md`)

**The whole (from SV6):** add a shallow in-container TCP healthcheck via the image's built-in busybox `nc` to the gateway, wired for readiness-ordering + visibility (NOT auto-restart), with the restart/HA/deep story deferred — and correct the R8 finding's "restart policy + healthcheck" conflation.

---

## 1. Coupling Map

Elements: the `nc` line · the compose healthcheck stanza · the `depends_on: condition: service_healthy` keys on bot+backend · the gateway-doc paragraphs · the telegram-bot finding's R8 phrasing · the deferred set.

**Clusters (high coupling within):**
- **Gateway-side** — the healthcheck stanza *contains* the `nc` line; tightly coupled. → **P1**.
- **Consumer-side** — the `depends_on: service_healthy` keys on bot + backend; coupled to each other (same change, two services). → **P2**.
- **Knowledge artifacts** — the gateway doc (P3) and the finding correction (P4); each internally coherent, weakly coupled to the build.

**Boundaries (low-coupling valleys):**
- **B1 (P1 ↔ P2):** the only thing crossing is the gateway's **health status**. Low traffic, clean.
- **B2 (build ↔ knowledge):** the decisions flow one-way into the docs. Low traffic.
- **B3 (P3 ↔ P4):** different files (this inquiry's doc vs the telegram-bot finding). A low-traffic cross-reference.

---

## 2. Question Tree

### P1 — the gateway healthcheck block
**Q:** What is the exact gateway healthcheck block, using an in-image tool with *verified* exit semantics?
**Verification:**
- [ ] tool = busybox `nc` (confirmed in-image; `/dev/tcp` and `curl` are not available).
- [ ] exact line chosen and **verified**: connect-success → exit 0, connection-refused → exit ≠ 0. Candidates to test: `nc -z -w 1 127.0.0.1 8081` (probe showed `-z` accepted + nonzero on closed) vs `nc -w 1 127.0.0.1 8081 </dev/null`.
- [ ] stanza fields set proportionate to launch: `test` (CMD form), `interval` (~30s), `timeout` (~5s), `retries` (~3), `start_period` (long enough to cover gateway boot, e.g. ~10–20s).
- [ ] added to the `telegram-bot-api` service in `docker-compose.yml`; `docker compose config` validates.

### P2 — the readiness-ordering wiring
**Q:** How do the bot and backend consume the gateway's health for startup ordering?
**Verification:**
- [ ] bot + backend `depends_on` for `telegram-bot-api` upgraded from the bare list form to `condition: service_healthy`.
- [ ] `docker compose config` validates the long-form `depends_on`.
- [ ] note recorded: the backend needs the gateway for the R4 file path; the bot needs it for Telegram I/O — both legitimately wait.

### P3 — the gateway documentation
**Q:** What does the gateway doc say about the healthcheck and its TRUE scope?
**Verification:**
- [ ] `how_to_run_gateway.md` documents the `nc` healthcheck + the `depends_on: service_healthy` wiring.
- [ ] states the load-bearing clarification: **a healthcheck in plain compose = readiness + `docker ps` visibility, NOT auto-restart**; `restart: unless-stopped` covers crashes; true health-restart needs a separate consumer.
- [ ] lists the **deferred set** with revival triggers: deep `getMe` (+ autoheal sidecar to make it actionable), curl custom image, stats port (8082), external/backend check.

### P4 — the R8 / telegram-bot finding correction
**Q:** How is the telegram-bot finding corrected for the healthcheck-≠-restart conflation?
**Verification:**
- [ ] the finding's R8 phrasing ("single instance + auto-restart (Docker restart policy + a healthcheck)") edited to **separate** the two mechanisms (restart-on-exit ≠ health-driven restart).
- [ ] a cross-reference to this inquiry added (it resolves R8's healthcheck sub-decision).
- [ ] no residual overclaim that the healthcheck auto-restarts the gateway.

---

## 3. Interface Map

| Source → Target | What flows | Direction | Assumptions-not-data check |
|---|---|---|---|
| **P1 → P2** | the gateway's `healthy` status (prerequisite) | one-way | **P2 assumes P1's `start_period` is long enough** that the gateway isn't flagged unhealthy during boot (else the bot/backend wait too long, or the gateway flaps). This is the one hidden-coupling risk — tune `start_period` in P1. |
| **P1 → P3** | the chosen line + stanza (information) | one-way | P3 assumes the verified line from P1 (don't document an untested line). |
| **(P1+P2 insight) → P4** | the "healthcheck ≠ auto-restart" mechanism fact (information) | one-way | — |
| **P3 ↔ P4** | cross-reference (this inquiry ↔ the finding) | bidirectional, low | `impacted_by` / "resolves R8" pointers. |

---

## 4. Dependency Order

- **P1 first** — the healthcheck must exist before P2 can gate on it and before P3 can document the exact line.
- **P2 after P1** — consumes P1's health status.
- **P3 after P1 + P2** — documents what was built.
- **P4 in parallel** — a finding correction grounded in the SV6 mechanism insight; independent of the build, doable anytime once the insight exists.

Order: **P1 → P2 → P3**, with **P4 ∥** (parallel). No circular dependencies.

---

## 5. Self-Evaluation

**Minimum (3):**
- **Independence — PASS.** P1 (gateway block), P2 (consumer wiring via P1's interface), P3 (doc), P4 (finding edit) each answerable without reading siblings except through the defined interfaces.
- **Completeness — PASS.** Covers SV6: the healthcheck (P1), its launch payoff (P2), the documented true-scope + deferred set (P3), the R8 correction (P4). The deferred set is *documented* (P3), correctly not a build piece.
- **Reassembly — PASS.** P1 + P2 + P3 + P4 = the SV6 decision realized and recorded. Determination-mechanism check: the only runtime determination is the healthcheck itself, whose mechanism IS P1 — addressed, not presupposed.

**Full (4 more):**
- **Tractability — PASS.** Each piece is a single focused pass (P1 = a stanza + a verify; P2 = two `depends_on` edits; P3 = doc paragraphs; P4 = a finding edit).
- **Interface clarity — PASS** (with the one risk named): the P1→P2 `start_period` assumption is the sole hidden-coupling point, now explicit.
- **Balance — PASS.** P1 is heaviest (it carries the verification) but not ~80%; all four are small.
- **Confidence — HIGH.** Top-down clusters and bottom-up atoms (the `nc` line; the `condition` keys; the doc paragraphs; the finding edit) agree on every boundary.

**Heaviest piece / Innovation focus:** **P1** — the exact robust `nc` line (verified connect/refused exit semantics) + the P1→P2 `start_period` tuning (the hidden coupling). Emergent note for Innovation: the whole build is ~one compose stanza + two `depends_on` edits + two doc touches — the "decision" is larger than the "code." Failure modes checked: premature-decomposition (no — sensemaking clarified first), wrong-boundaries (no — cut at the health-status valley), hidden-coupling (caught — the start_period assumption), missing-pieces (no — reassembly holds), over-decomposition (no — 4 pieces for a 4-concern whole), ignoring-dependencies (no — P1→P2→P3, P4 ∥), imbalanced (no). **Verdict: PASS (7/7).**
