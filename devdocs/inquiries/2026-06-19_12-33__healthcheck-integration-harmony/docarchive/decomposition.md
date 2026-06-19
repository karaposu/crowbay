# Decomposition — Healthcheck Integration Harmony

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_12-33__healthcheck-integration-harmony/_branch.md` (+ prior `surfacing.md`, `sensemaking.md`)

**The whole (from SV6):** apply the healthcheck change *safely* into the existing system = **commit-first** (the orthogonal-but-severe prerequisite) → **apply with the rebuild + the gates** → **first real boot validates the gateway gate, with a documented fallback**.

---

## 1. Coupling Map

Elements: the git commit · the Dockerfile `curl` line + the rebuild · the compose healthcheck/`depends_on` blocks · the first-boot gate test + the fallback.

**Clusters:**
- **Project-hygiene (commit)** → **P1** — orthogonal to the healthcheck; near-disconnected (a prerequisite that *protects* the existing work).
- **Image-side (Dockerfile curl + rebuild)** → **P2**.
- **Compose-side (healthchecks + gates)** → **P3**.
- **Validation (first-boot gate test + fallback)** → **P4** — temporally last (needs a real boot).

**Boundaries (low-coupling valleys):**
- **B1:** P1 separate from everything — a prerequisite, not part of the healthcheck change.
- **B2 (P2 ↔ P3):** the **rebuilt curl-bearing image** is the only thing crossing — and it's the **hidden coupling** (P3's backend check *assumes* a rebuilt P2 image → the rebuild-trap).
- **B3 (P3 ↔ P4):** the gateway gate (P4 validates it) + a feedback edge (P4 → P3 if the gate must be softened).

---

## 2. Question Tree

### P1 — commit the working tree (the fix-first prerequisite)
**Q:** Is the existing work safely committed *before* we add more change?
**Verification:**
- [ ] the 60 uncommitted changes reviewed; committed (on a **branch**, not `main`, per the repo norm) — or an explicit decision to leave them, made knowingly.
- [ ] the commit includes the load-bearing restored/new work (`api_client.py`, `config.py`, the R1–R7 compose/code, the proofs migration, the clarifier work).
- [ ] working tree is clean enough that a later git mistake can't silently lose work (the `git checkout` incident must not be repeatable).

### P2 — the Dockerfile curl + the rebuild discipline
**Q:** Does the image carry curl, and is the rebuild made mandatory (not optional)?
**Verification:**
- [ ] Dockerfile adds curl (`apt-get update && apt-get install -y --no-install-recommends curl && rm -rf /var/lib/apt/lists/*`).
- [ ] the **rebuild requirement is documented**: after this Dockerfile change you MUST `docker compose up --build` (a plain `up` reuses the stale curl-less image → the backend healthcheck fails → deadlock).
- [ ] `docker compose build backend` succeeds with curl present (`curl --version` in the image).

### P3 — the compose healthcheck + depends_on edits
**Q:** Are the compose healthchecks + gates declared correctly?
**Verification:**
- [ ] gateway: `test: ["CMD-SHELL", "nc -w 1 127.0.0.1 8081 </dev/null"]` + interval 30s / timeout 5s / retries 3 / `start_period 30s`.
- [ ] backend: `test: ["CMD", "curl", "-f", "--max-time", "3", "http://localhost:8000/health"]` + `start_period 10s`.
- [ ] `depends_on` long-form: backend → `{telegram-bot-api: {condition: service_healthy}}`; bot → `{telegram-bot-api: {condition: service_healthy}, backend: {condition: service_healthy}}`.
- [ ] `docker compose config` validates (pass dummy `TELEGRAM_API_ID/HASH` for the `${...:?}` guard).

### P4 — the first-boot gate validation + fallback
**Q:** Is the gateway gate validated on the first real boot, with a pre-written fallback?
**Verification:**
- [ ] on the first `docker compose up --build` with real `api_id/hash`, the **gateway service reaches `healthy`** (the `nc` line exits 0 against the live persistent server — this closes R4).
- [ ] **the fallback is documented BEFORE that boot:** if the gateway never goes healthy (the `nc -w 1` gate hangs against the persistent server), soften the gateway edge to `condition: service_started` (the bot/backend still wait for the gateway to *start*, just not to be *healthy*).
- [ ] the operator instruction is explicit: "if `up` hangs with the gateway not healthy → apply the fallback," so a silent hang is recoverable.

---

## 3. Interface Map

| Source → Target | What flows | Direction | Assumptions-not-data check |
|---|---|---|---|
| **P1 → P2/P3** | a committed/clean tree (protection + a clean base for the next commit) | one-way, temporal | P1 assumes the compose edits become their *own* clean commit *after* the pile is committed — so commit the pile FIRST, then edit. |
| **P2 → P3** | the **rebuilt curl-bearing image** | one-way | **THE hidden coupling:** P3's backend healthcheck assumes the image was rebuilt with curl; a plain `up` (stale image) deadlocks it. The rebuild (`--build`) is the interface — make it explicit. |
| **P3 → P4** | the gateway gate to validate + the wired `depends_on` | one-way | P4 assumes real creds exist at first-boot time (else the `${...:?}` guard blocks even starting). |
| **P4 → P3** | the fallback edit (soften the gateway edge) | feedback (DV2-style) | only fires if validation fails; pre-documented so it's not improvised mid-hang. |

---

## 4. Dependency Order

- **P1 first** — commit the existing pile before adding more change (the prerequisite that protects the 60 uncommitted changes; also gives the healthcheck edits a clean separate commit).
- **P2 → P3 next** — the edits. P2's curl image is P3's backend-check precondition; written together, but at RUN-time the rebuild must happen before P3's backend check can pass.
- **P4 last** — the first real `--build` boot validates the gateway gate (needs creds); may feed back to P3 (the fallback).

Order: **P1 → (P2 → P3) → P4**, with a **P4 → P3 feedback** edge (the fallback). No circular blocking — the feedback is conditional.

---

## 5. Self-Evaluation

**Minimum (3):**
- **Independence — PASS.** P1 (commit), P2 (image), P3 (compose), P4 (boot-validate) each answerable via the defined interfaces.
- **Completeness — PASS.** Covers SV6: the commit-first prerequisite (P1), the rebuild mechanic (P2), the compose change (P3), the first-boot gate validation + fallback (P4). The DB (cleared in sensemaking) correctly needs no piece.
- **Reassembly — PASS.** P1 (safe tree) + P2 (curl image) + P3 (the gates) + P4 (validated gate / fallback) = the change applied safely. Determination-mechanism check: the runtime determination "is the gateway healthy?" has its mechanism in P3 (the healthcheck) and its validation in P4 — addressed, not presupposed.

**Full (4 more):**
- **Tractability — PASS.** Each is a single focused pass (a commit; a Dockerfile line + a build; the compose blocks; a boot test).
- **Interface clarity — PASS** (with the one hidden coupling named): the P2→P3 rebuild-trap is the sole hidden coupling, now explicit as the `--build` interface.
- **Balance — PASS.** P3 (the compose edits) is heaviest but all four are small.
- **Confidence — HIGH.** Top-down clusters and bottom-up atoms agree on every boundary.

**Heaviest piece / Innovation focus:** **P4 (the first-boot gate validation + fallback)** + the **P2→P3 rebuild interface** — i.e., *how to make a hard startup gate on an unverified check safe without real creds available now*. Emergent note: the "hidden issues" are NOT in the design — they're in **applying** (the rebuild) and **sequencing** (commit-first) and **validating** (first-boot). Failure modes checked: premature-decomposition (no — sensemaking clarified first), wrong-boundaries (no — cut at the orthogonality + the rebuild seam), hidden-coupling (caught — the rebuild-trap, made the P2→P3 interface explicit), missing-pieces (no — reassembly holds), over-decomposition (no — 4 pieces for a 4-concern whole), ignoring-dependencies (no — P1→P2→P3→P4 + the conditional feedback), imbalanced (no). **Verdict: PASS (7/7).**
