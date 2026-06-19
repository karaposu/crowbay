# Decomposition — Telegram Bot Application Architecture

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/_branch.md` (decomposing the SV6 model from `sensemaking.md`: the pure-API-client architecture is **already a documented invariant** → the inquiry **confirms it + activates the planned "Stage B"** [the Local Bot API Server] + builds the **one new piece, the co-located file path** [the bot forwards a file *reference*; the backend reads the bytes from the shared local-server file dir → bytea-in-Postgres → Jump `submitted`]; resolves proof-capture's R8).

---

## Step 1–3 — Coupling Map (with top-down + bottom-up validation)

**Atoms (bottom-up, irreducible):** the Local Bot API Server container (Docker) · a Telegram `api_id`/`api_hash` · the local server's file directory · the aiogram base-URL (session config) · the `TG_FILE_LIMIT_MB` config + the `submit.py` `FILE_TOO_BIG` guard · the bot submit-flow file handler · a backend ingest endpoint (the FastAPI route the bot calls) · the backend file-read (from the shared dir) · the `PROOF_UPLOAD_ENABLED` flag · the Jump `submitted` flip · the co-located deployment / shared volume.

**The seams that bound the concept (interfaces out):**
- **Proof-storage (proof-capture):** the bytes are stored as **bytea-in-Postgres** via the `Proof` model — that concept's domain; this inquiry *delivers the bytes to it*.
- **Verification component:** consumes the *submitted* proof (downstream); out.
- **The domain (the backend services + the Jump model):** the bot *forwards*; the backend *owns* the rules — the inquiry confirms this seam, doesn't change the domain.
- **Telegram:** the file source (external; now reached via the local server).

```
   Telegram ──video──► [P1 Local Bot API Server (Docker, api_id/hash)] ──saves to──► the file dir
                                  │ getFile → a LOCAL PATH                              │ (shared volume — P5)
   [P2 base-URL switch] ──aiogram points here──┘                                       ▼
   [bot submit handler] ──file reference (path) over the HTTP seam──► [P4 backend ingest endpoint]
        (P3: no cap)                                                        │ reads bytes from the shared dir
                                                                            ├──► proof-storage (bytea-in-Postgres, OUT)
                                                                            └──► flip Jump = submitted (domain, OUT) ──► verification (OUT)
   [P5 co-located deployment + shared volume]  ·  [P6 confirm + document the pure-API-client invariant]
```

- **Strong coupling kept inside a piece:** the Docker container + api_id/hash + the file dir (the local server is one infra unit) → P1. The submit-handler + the backend ingest endpoint + the file-read + the Jump-flip (the file path is one flow — the bot forwards a reference, the backend ingests+reads+stores+flips) → P4.
- **Boundaries cut at low coupling:** the **base-URL switch (P2)** is a one-line session config, separable from the server itself (P1). The **cap change (P3)** is a config knob + a guard relaxation, independent. The **co-located deployment (P5)** is an ops concern (the shared volume), separable from the code. The **confirm/document (P6)** is a validation+doc act, independent of all the build pieces.
- **Bottom-up check:** the atoms group into these pieces; the proof-storage (bytea-in-Postgres) is correctly an interface out (proof-capture's), not folded into P4. Top-down ↔ bottom-up **agree → HIGH confidence**, except **P5's co-location** rests on the deployment topology (a real-but-external ops choice; the bot-streams-bytes fallback covers the no-co-location case) — flagged MED.

---

## Step 4 — Question Tree (the buildable pieces)

**P1 — The Local Bot API Server (infra).** *How does the project run its own Bot API server so files land on our disk (no 20MB cap)?*
- Verify: [ ] self-host `tdlib/telegram-bot-api` (or the aiogram image) via **Docker** · [ ] obtain + configure a Telegram **`api_id` + `api_hash`** (from my.telegram.org) · [ ] run in **`--local`** mode with a **file directory** · [ ] download/upload limit ~2GB (the cap gone) · [ ] keep it on the **internal network** (not public).
- *Launch:* one Docker container + the api_id/hash + a file-dir volume. *Leaner alt:* compile from source (heavier). *Graduates:* HA / multiple instances at scale.

**P2 — The aiogram base-URL switch.** *How does the bot use the local server instead of `api.telegram.org` — with identical code?*
- Verify: [ ] point the aiogram `Bot` session at the local server (`AiohttpSession(api=TelegramAPIServer.from_base("http://<local-server>:8081"))`) · [ ] make it **config-driven** (a `TELEGRAM_API_BASE` setting; default = the public API for dev) · [ ] **no handler/flow code changes** (the invariant — only the base URL).
- *Launch:* a config setting + the session wiring in `main.py`. *Leaner alt:* hard-code the URL (lose the dev/public fallback). *Graduates:* per-env config.

**P3 — The file-cap change.** *How does the project stop rejecting recordings over 20MB?*
- Verify: [ ] raise `TG_FILE_LIMIT_MB` to a **high sanity ceiling** (e.g. 500MB) — or relax the `submit.py` `FILE_TOO_BIG` guard — once P1+P2 are live · [ ] keep a *sane* ceiling (not literally unlimited) to bound abuse/disk · [ ] update the `texts.SUBMIT_ASK_FILE` limit hint.
- *Launch:* a config bump + the guard kept as a sanity ceiling. *Leaner alt:* remove the guard entirely. *Graduates:* a per-task size policy.

**P4 — The file path (submit → backend ingest → store → flip).** *How does a received recording get from the local server's disk into the Proof store, with the bot staying thin?*
- Verify: [ ] the `submit.py` handler, on a received video (now uncapped), gets the **local file path** (via `getFile` against the local server) and **forwards a file *reference*** (the path + metadata) to a **backend ingest endpoint** over the existing authed HTTP seam — **the bot never reads the bytes** · [ ] the **backend reads the bytes from the shared file dir** (P5) and stores them (**bytea-in-Postgres**, proof-capture's `Proof`) · [ ] flips the `Jump` to `submitted` + sets `submitted_at` · [ ] enables **`PROOF_UPLOAD_ENABLED`** · [ ] **fallback:** if not co-located, the bot streams the bytes to the ingest endpoint (worse for big files).
- *Launch:* the submit-handler reference-forward + the backend ingest+read+store+flip. *Leaner alt:* the bot streams bytes (no shared volume). *Graduates:* async/chunked ingest for very large files.

**P5 — The co-located deployment + shared volume.** *How are the server + backend deployed so the backend can read the file from disk?*
- Verify: [ ] the Local Bot API Server's **file directory is a shared volume mounted into the backend** (co-located: same host / same compose project) · [ ] the backend has read access to the path the bot hands it · [ ] (the bot can be a separate process; it needs the local server's HTTP endpoint + the backend's HTTP endpoint).
- *Launch:* a docker-compose with a shared `proofs` volume across the local-server + backend. *Leaner alt:* separate hosts → the P4 bot-streams fallback. *Graduates:* network storage at scale.

**P6 — Confirm + document the pure-API-client invariant.** *Is the architecture confirmed as already-correct, and the Stage-A→B transition documented?*
- Verify: [ ] confirm the invariant holds (the bot owns no domain logic; every rule behind the API; the seam authed by `BOT_BRIDGE_SECRET`) · [ ] document it + the **Stage-A→B** transition (update `tg_bot_bom.md`) · [ ] state the **client-agnostic backend** principle (the bot is *one* frontend; a Mini App/web is a future option, no backend rewrite).
- *Launch:* a confirmation + a doc update. *Leaner alt:* a one-line note. *Graduates:* an ADR.

---

## Step 5 — Interface Map

| Source → Target | What flows | Direction |
|---|---|---|
| Telegram → P1 local server | the uploaded video (downloaded to the file dir) | one-way (in, external) |
| P2 base-URL → P1 | the bot's aiogram session points at the local server | config (the seam) |
| P1 → bot submit handler | `getFile` → a local file **path** | one-way (read) |
| bot submit handler → P4 backend ingest | a file **reference** (path + metadata) over the authed HTTP seam (`BOT_BRIDGE_SECRET`) | one-way (call) |
| P5 shared volume → P4 backend read | the file bytes on disk (the backend reads the path) | one-way (read) |
| P4 → proof-storage (OUT) | the bytes → `Proof` (bytea-in-Postgres) | one-way (out, the seam) |
| P4 → domain (OUT) | flip `Jump = submitted` + `submitted_at` | one-way (write) |
| P4 → verification (OUT) | a `submitted` proof to judge | one-way (downstream) |
| P3 cap → bot submit handler | the (raised) `TG_FILE_LIMIT_MB` sanity ceiling | config |
| P6 confirm/document | validates the seam + the invariant (no data flow) | meta |

**Hidden-coupling (assumptions) check:** (a) **the bot stays thin** — P4 has the bot forward a *reference*, the *backend* reads the bytes; the bot must NOT read/stream bytes in the co-located path (preserving the documented invariant). (b) **the shared volume is the coupling between P1 and P4** — the backend reads the *same* dir the local server wrote; if not co-located, the fallback (bot-streams) decouples it at a cost. (c) **the authed seam (`BOT_BRIDGE_SECRET`) already exists** — P4's ingest endpoint reuses it; no new auth. (d) **the proof bytes path** — P4 hands bytes to proof-capture's `Proof`/bytea; that storage is OUT (don't re-design it). (e) **identical bot code (P2)** — only the base URL changes; if any handler logic changes, the invariant is violated.

---

## Step 6 — Dependency Order

- **Tier 0 (infra):** **P1** (the Local Bot API Server — Docker + api_id/hash + the file dir) + **P5** (the co-located deployment / shared volume — the file dir mounted into the backend). The substrate the file path needs.
- **Tier 0.5 (parallel, independent):** **P6** (confirm + document the invariant) — no code dependency.
- **Tier 1 (config):** **P2** (point aiogram at the local server) + **P3** (raise the cap) — both depend on P1 being live.
- **Tier 2 (the new build):** **P4** (the file path: submit-handler reference-forward → backend ingest → read shared dir → bytea-in-Postgres → Jump `submitted`) ← P1+P5 (the file on disk) + P2 (the uncapped getFile) + the proof-storage seam.

No circular dependencies. Critical path: **P1 + P5 → P2 + P3 → P4** — stand up the server + shared volume → point the bot + raise the cap → build the file path. P6 parallel. Proof-storage, the verification component, the domain, and Telegram are interfaces out.

---

## Step 7 — Self-Evaluation

**Minimum (3):**
- **Independence — PASS.** Each piece works via its interfaces; the shared volume (P5) is the explicit coupling between P1 and P4; the proof-storage (bytea) is an interface out (not folded in); P6 is independent.
- **Completeness — PASS.** Covers the local-server infra + the base-URL switch + the cap change + the file path + the co-located deployment + the confirm/document. The **proof-storage**, the **verification component**, and the **backend domain logic** are correctly interfaces out, per the `_branch` NOT-list — not gaps.
- **Reassembly — PASS.** Stand up P1 (the local server) + P5 (the shared volume) → P2 points the bot at it + P3 raises the cap → a Jumper sends a (large) recording → Telegram → the local server saves it to the shared dir → the bot's submit handler forwards the path to P4's backend ingest → the backend reads the bytes + stores them (bytea-in-Postgres) + flips the Jump to `submitted` → verification consumes it. The architecture is confirmed (P6). The whole reconstructs, and proof-capture's R8 is resolved (no cap).

**Determination-mechanism check:** the runtime determinations — "is the file > the (raised) ceiling?" → P3; "co-located → read-the-path vs bot-streams-bytes?" → P4/P5 (the file-read mechanism) — each has an explicit piece. Not missing.

**Full (4 more):**
- **Tractability — PASS (notes):** P2/P3/P6 are small (config + a doc); P5 is an ops setup; **P1 (the local server infra — Docker + api_id/hash) and P4 (the file path — the one genuinely new code) are the heaviest** — both coherent, both straightforward (a known Docker image; a standard ingest endpoint).
- **Interface clarity — PASS.** All cross-piece flows + the four seams out (proof-storage, verification, the domain, Telegram) + the five hidden-coupling spots are explicit.
- **Balance — PASS (lean):** P1 + P4 carry the work; P2/P3/P5/P6 are light — honest, since the architecture already exists (the bulk is "stand up the server" + "build the file path," not a rewrite).
- **Confidence — PASS.** Top-down SV6 ↔ bottom-up atoms agree; the MED is P5's co-location (an ops topology choice; the bot-streams fallback covers the alternative).

**Verdict: PROCEED to Innovation.** The architecture decomposes into 6 pieces around one idea — *confirm the already-correct pure-API-client architecture, activate the planned local-server Stage B, and build the one new piece (the co-located file path), with the bot staying thin.* Innovation should focus on (a) the heaviest pieces P1 (the local server) + P4 (the file path) and the **shared-volume read** (the key simplification that keeps the bot thin), and (b) emergent simplifications (e.g. the whole activation is config + one endpoint over an already-correct architecture; the client-agnostic backend means a Mini App is a *drop-in* future frontend; the local server doubles as the **send** path for the rail's refund/withdrawal — one self-hosted server for all Telegram I/O).
