# Sensemaking — Telegram Bot Application Architecture

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/_branch.md` (with `surfacing.md`'s 33 elements + 6 pivots). Codebase grounded against `src/bot/main.py`, `src/bot/api_client.py`, `src/bot/flows/submit.py`, `src/config.py`.

---

## SV1 — Baseline Understanding

The user wants a Telegram bot architecture where the bot is thin frontend logic and everything forwards to our own backend, using a self-hosted Local Bot API Server so there are no file-size limits — for control and security. The deep-dive = design that architecture and adopt the local server.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- **C1** — the bot is ALREADY a **pure API client by EXPLICIT, documented design** (verified: `main.py` — "The bot is a pure API client; it opens no database sessions and owns no business rules"; `api_client.py` — "the bot owns zero business logic: every rule lives behind these calls"). The user's principle is a **documented project invariant**, not a thing to build.
- **C2** — the bot↔backend seam is **already secured**: a `BOT_BRIDGE_SECRET` trust bridge (`/auth/telegram` via `X-Bridge-Secret`); the bot bridges a `telegram_id` → an access token, caches tokens in memory, stores no refresh tokens.
- **C3** — the **Local Bot API Server is already the planned "Stage B"** (config: `TG_FILE_LIMIT_MB = 20  # standard Bot API download cap; raise after self-hosting`; `submit.py` docstring: "Stage B (self-hosted Bot API server) only changes `TG_FILE_LIMIT_MB`"). The user's "no limits" = **activate Stage B now**.
- **C4** — the only **un-built** piece is the **file path** (`submit.py` TODO: "download via bot API / hand the `file_id` to the backend upload endpoint, flip jump to 'submitted'"); `PROOF_UPLOAD_ENABLED = False`.
- **C5** — the bot is **aiogram v3**, a **separate polling process** (`dp.start_polling`); the backend is **FastAPI** (separate process); the seam is **HTTP**.
- **C6** — a **video is not JSON**: the existing thin-HTTP-forward works for data; a file needs the local server to land the bytes on disk for the backend to read.

**Key Insights**
- **KI1** — **The user's instinct is correct AND already implemented.** "tg bot = thin frontend; everything forwards to our backend" is the project's explicit, documented design invariant (the bot is a pure API client). So this inquiry **CONFIRMS the architecture** (validates the user's instinct) **+ activates the planned local-server "Stage B"** — it does not design from scratch.
- **KI2** — **"No limitations from the beginning" = flip to Stage B.** Self-host the Local Bot API Server (Docker + a Telegram `api_id`/`api_hash`), point aiogram's base URL at it, and raise `TG_FILE_LIMIT_MB` — the code already anticipated this exact change (the cap is a config knob marked "raise after self-hosting").
- **KI3** — **The one new build is the file path.** The local server saves the recording to its file directory; the cleanest completion **co-locates the server + backend on a shared file volume**, so the bot hands the backend the file **path** (via the existing HTTP seam) and the **backend reads the bytes directly** — keeping the bot thin (it never handles the bytes) and avoiding re-streaming gigabytes over the internal HTTP.
- **KI4** — **This resolves proof-capture's R8.** The local server removes the `getFile` cap → the **recording-length cap is unnecessary** → `TG_FILE_LIMIT_MB` becomes a high ceiling (or the `FILE_TOO_BIG` guard in `submit.py` rarely fires).
- **KI5** — **The backend is already client-agnostic** — the thin-bot principle's future-proofing, realized. The same FastAPI API serves the bot today and could serve a **Mini App / web client** tomorrow with no backend rewrite. "frontend" is **plural**; the bot is one realization.
- **KI6** — **The control/security payoff is partly already banked.** The seam is authed (`BOT_BRIDGE_SECRET`); the bot owns no data/logic. The Local Bot API Server adds the remaining piece: **files + the download path stay on *our* infrastructure**, not Telegram's cloud.

**Structural Points**
- **SP1** — the architecture: `[aiogram bot process: renders TG UI + collects input]` → `[ApiClient (httpx), authed via BOT_BRIDGE_SECRET]` → `[FastAPI backend: all domain logic + the DB]`. The **Local Bot API Server** sits between Telegram and the bot for *file transport*.
- **SP2** — the **file path** (the new piece): user sends video → Telegram → **Local Bot API Server** (downloads to its file dir) → the bot's `getFile` returns a **local path** → `[the backend reads the file from the shared dir + stores it as bytea-in-Postgres]` → flip the Jump to `submitted`.
- **SP3** — deployment: the Local Bot API Server + the backend **co-located** (a shared file volume); the bot can share the host. **Webhook** is a later scaling option (currently polling).

**Foundational Principles**
- **FP1** — house style: the bot is a pure API client (the documented invariant); config knobs (`TG_FILE_LIMIT_MB`, the base URL); the trust-bridge auth.
- **FP2** — thin-frontend / **client-agnostic backend**: every rule behind the API; the backend serves any client.
- **FP3** — own-the-pipeline: files + downloads on our infra (the local server), not Telegram's cloud.

**Meaning-Nodes**
- **MN1** the bot = a pure API client (already) · **MN2** the local server = the planned "Stage B" file-transport · **MN3** the file path = the one new build · **MN4** the client-agnostic backend (plural frontends).

*Meta-Inspection after SV2 — H4 (concept names): "pure API client," "Stage B," "the file path," "client-agnostic backend" are grounded in code (docstrings + the config knob). H5 (motivating examples): the user's "let's design this" is actually "confirm + activate" — the design exists; watch Status-Quo Bias (failure mode #1): the evidence (the explicit docstrings + the Stage-B knob) genuinely supports "already correct," so this is confirmation-with-evidence, not protection-because-documented.*

### SV2 — Anchor-Informed Understanding
The thin-bot-forwards-to-backend architecture the user wants is **already the project's explicit, documented invariant** (the bot is a pure API client; the seam is authed via `BOT_BRIDGE_SECRET`). The "no limits" goal is the **planned "Stage B"** the code anticipates: self-host the Local Bot API Server, point aiogram at it, raise `TG_FILE_LIMIT_MB`. The **one new build** is the file path (the local server lands the recording on a shared disk → the backend reads it → bytea-in-Postgres), which **resolves proof-capture's R8**. The backend is already client-agnostic (the bot is one frontend of many possible).

---

## Phase 2 — Perspective Checking

- **Technical** — aiogram v3 lets you point the `Bot` at a custom server via the session (`AiohttpSession(api=TelegramAPIServer.from_base("http://local-server:8081"))`); the Local Bot API Server (Docker, `tdlib/telegram-bot-api`) needs a Telegram `api_id`/`api_hash`. The `submit.py` TODO is the integration point. *New anchor: the base-URL switch is a known aiogram session-config pattern; the integration is the file-dir read + the submit-flow endpoint.*
- **Human/User** — the Jumper's UX is unchanged (still sends a video to the bot); the `FILE_TOO_BIG` rejection disappears (no cap). *New anchor: a strictly-better UX — no "file too big" failure.*
- **Strategic** — confirm the architecture (it's already right + documented); activate the planned Stage B. *New anchor: a low-risk activation, not a rewrite — the riskiest framing ("redesign the bot") is moot.*
- **Risk/Failure** — the Local Bot API Server is **new infra** (a Docker container to run, monitor, secure); the file dir **grows** (couples to proof-capture's delete-after-dispute-window retention); the `api_id`/`api_hash` is a credential to protect. *New anchor: the local server is the one new operational surface — keep it on the internal network; let proof-capture's retention clean the file dir.*
- **Resource/Feasibility** — small change: self-host the server (Docker), one config (base URL + `TG_FILE_LIMIT_MB`), implement the submit-flow file path + a backend upload/read endpoint. *New anchor: days of work, mostly the file-path endpoint + the Docker/api-id setup.*
- **Ethical/Systemic** — files on our infra = our responsibility (personal data; couples to proof-capture's retention/erasure). *New anchor: owning the data is the control win AND the liability — handled by proof-capture's delete-after-dispute-window policy.*
- **Definitional/Internal-Consistency** — the architecture is internally consistent + documented (pure API client; authed seam; Stage B planned). The local server fits the existing seam (only the base URL + a file-read path change). *(Consistent; grounded in code.)*
- **Definitional/Frame-exit Completeness** — gating fires (inherited multi-value term; **"frontend"** used at ≥2 values). **Existence enumeration of "frontend":** (a) the **aiogram bot** (the current frontend); (b) a **Telegram Mini App** (a web frontend inside Telegram); (c) a future **web client**. **Role:** the backend is **client-agnostic**; the bot is *one* frontend behind the API. **Verdict:** "frontend" is plural — the thin-bot principle = a client-agnostic backend; the future-proofing (add a Mini App/web later with no backend rewrite) is real. *(Frame-exit catch: "frontend" ≠ only the bot; the principle is "the backend serves any client.")*
- **Phase/Calibration-State** (required — the architecture is explicitly phase-staged) — **Stage A** (current: public Bot API, 20MB cap, proof stubbed) → **Stage B** (self-hosted local server, no cap, the file path built). The user wants Stage B now. *New anchor: this inquiry activates the planned Stage B; the code is Stage-A-with-Stage-B-hooks.*

*Meta-Inspection after SV3 — H1 (candidate set): the upload paths are **the bot via the local server** (chosen) vs **a Mini App direct POST** (an alternative *frontend*), not co-equal — the user committed to the bot surface. H2 (frame): in = the bot↔backend architecture + the local-server file path; out = the backend domain logic + the proof-storage design. H3: "Telegram bot application architecture" accurately named. H7: phase-staged (Stage A→B) handled.*

### SV3 — Multi-Perspective Understanding
The architecture is **already the documented invariant** (a pure-API-client aiogram bot → authed HTTP seam → FastAPI backend) and the Local Bot API Server is **already the planned Stage B**. So the inquiry **confirms + activates**: self-host the server (Docker + api_id/hash), switch aiogram's base URL, raise `TG_FILE_LIMIT_MB`, and build the **one new piece — the file path** (local server → shared file dir → the backend reads → bytea-in-Postgres → Jump `submitted`), resolving proof-capture's R8. The backend is **client-agnostic** (the bot is one frontend; a Mini App is a possible future alternative). The new operational surface is the local server (secure it; let proof-capture's retention clean its file dir).

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 (the reframe) — is this design-from-scratch, or confirm-and-activate?
**Strongest counter-interpretation:** the user said "let's dive deep and refine our understanding... the bot should be just frontend, everything forwards to backend" — that reads like *designing/establishing* the architecture, implying it isn't there yet.
**Why confirm-and-activate wins (structural):** the code is explicit and documented — `main.py` ("the bot is a pure API client; owns no business rules; opens no DB sessions"), `api_client.py` ("the bot owns zero business logic; every rule lives behind these calls"), the authed `BOT_BRIDGE_SECRET` seam, and the **Stage-B config knob** (`TG_FILE_LIMIT_MB # raise after self-hosting`). The architecture the user describes is *already the invariant*; the local server is *already the plan*. (Status-quo-bias check: this is **confirmation-with-evidence**, not protection — the docstrings + the staged config knob are positive evidence, not "it exists so defend it.")
**Confidence:** HIGH. **Resolution:** **the inquiry CONFIRMS the architecture (the user's instinct is right + already realized) and ACTIVATES the planned Stage B (the local server) + builds the one missing piece (the file path).** **No longer allowed:** treating this as a from-scratch redesign of the bot.

### Ambiguity 2 (load-bearing) — what does "everything forwards to backend" mean for a FILE (not JSON)?
**Strongest counter-interpretation:** the bot downloads the file (now uncapped via the local server) and POSTs the bytes to the backend over the existing HTTP seam — uniform with the JSON forwards.
**Why the shared-volume read wins for files (structural):** re-streaming a multi-GB recording from the bot to the backend over HTTP double-handles the bytes and is slow/memory-heavy. The Local Bot API Server already **wrote the file to its disk**; if that file dir is a **shared volume mounted into the backend**, the bot hands the backend the **path** (via the existing HTTP call) and the backend reads the bytes **directly** — the bot never touches the bytes (staying truly thin), no re-stream.
**Confidence:** HIGH for the principle (the backend owns the file read); MED for forcing co-location. **Resolution:** **the bot forwards a file *reference* (the local path / file metadata) over the HTTP seam; the backend reads the bytes from the shared file dir + stores them (bytea-in-Postgres).** **Flagged sub-decision:** if co-location/shared-volume isn't available (separate hosts), fall back to the bot streaming the bytes to a backend upload endpoint — worse for big files, but still works.

### Ambiguity 3 — Local Bot API Server vs a Mini App for the upload?
**Counter:** a Mini App could POST the recording directly to the backend, bypassing the Bot API (and any cap) entirely.
**Why the local server wins here (structural):** the user explicitly chose the local server ("this is what i wanted from the very beginning"), and it keeps **the bot the upload surface** (preserving the bot UX + the existing `submit.py` flow) with **identical bot code** (only the base URL changes). The Mini App is a *different frontend* — a valid future option the client-agnostic backend would also support, but not the chosen path and not needed.
**Confidence:** HIGH. **Resolution:** **the Local Bot API Server is the upload path; the Mini App is a considered alternative *frontend* (future-optional), not the choice.** **What's fixed:** the bot remains the recording-upload surface.

### Ambiguity 4 (load-bearing concept test) — is "the bot" *the* frontend, or *a* frontend?
**A frontend.** The backend is **client-agnostic** (every rule behind the API); the aiogram bot is *one* client. "frontend" is plural — a Mini App or web client could be added with no backend rewrite. This is the thin-bot principle's future-proofing, already realized in the code (the bot is a pure API client, not the system). **Confidence:** HIGH. **Resolution:** **the principle = "the backend serves any client"; the bot is one frontend.**

### Ambiguity 5 — the deployment/co-location constraint?
**Counter:** keep the bot, the backend, and the local server as fully independent services on separate hosts.
**Structural:** the file-read efficiency (Ambiguity 2) wants the **local server's file dir shared with the backend** — which means co-locating them (same host / a shared volume). The bot can be separate (it only needs the local server's HTTP endpoint + to hand the backend a reference).
**Confidence:** MED-HIGH. **Resolution:** **co-locate the Local Bot API Server + the backend (shared file volume); the bot is a separate process pointed at both.** (If co-location is impossible, the bot-streams-bytes fallback applies.)

### Ambiguity 6 (re-test proof-capture's R8) — does the local server resolve the getFile cap?
**Yes.** The Local Bot API Server raises the download cap to ~2GB → the `getFile` ~20MB cap (proof-capture's R8) is gone → the **recording-length cap is unnecessary** → `TG_FILE_LIMIT_MB` becomes a high sanity ceiling (or the `FILE_TOO_BIG` guard is relaxed). **Confidence:** HIGH. **Resolution:** **proof-capture's R8 is RESOLVED by activating Stage B; the length-cap mitigation it proposed is dropped.**

### SV4 — Clarified Understanding
The architecture is **already the documented invariant** (pure-API-client aiogram bot → authed HTTP seam → FastAPI backend; client-agnostic). The inquiry **confirms + activates Stage B**: self-host the Local Bot API Server (Docker + api_id/hash), switch aiogram's base URL, raise `TG_FILE_LIMIT_MB`. The **one new build** is the file path: the bot forwards a file *reference*; the backend reads the bytes from the **shared local-server file dir** (co-located) + stores them (bytea-in-Postgres) + flips the Jump to `submitted`. This **resolves proof-capture's R8** (length-cap dropped). The bot is *one* frontend (a Mini App/web is a future option).

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed:** the architecture is confirmed (a pure-API-client aiogram bot → an authed [`BOT_BRIDGE_SECRET`] HTTP seam → a client-agnostic FastAPI backend) · activate the planned **Stage B**: self-host the Local Bot API Server (Docker + Telegram api_id/hash), switch aiogram's base URL (session config), raise `TG_FILE_LIMIT_MB` · the **file path**: the bot forwards a file *reference*, the **backend reads the bytes from the shared local-server file dir** (co-located) + stores bytea-in-Postgres + flips the Jump to `submitted` · the local server is the **upload path** (the bot stays the surface; the Mini App is a future alternative frontend) · **resolves proof-capture's R8** (the length-cap is dropped; `TG_FILE_LIMIT_MB` → a high ceiling) · the local server is the **one new operational surface** (internal network; proof-capture's retention cleans its file dir).

**Eliminated:** from-scratch redesign of the bot (it's already a pure API client) · the bot owning domain logic (it never has) · the bot streaming GB bytes to the backend over HTTP as the *primary* path (use the shared-volume read; streaming is the no-co-location fallback) · a Mini App as the *required* upload path (the bot + local server is the choice) · MTProto (rejected — loses the bot UX, spam risk) · keeping the 20MB cap (Stage B removes it).

**Open:** the exact **backend file-read mechanism** (shared-volume path read [preferred] vs bot-streams-bytes [fallback]) · the **co-location/deployment topology** (the shared volume) · **webhook vs polling** at scale (currently polling; not blocking) · whether to keep a **high `TG_FILE_LIMIT_MB` sanity ceiling** (e.g. 500MB) vs fully unlimited.

### SV5 — Constrained Understanding
The solution space is **confirm the (already-documented) pure-API-client architecture + activate Stage B (the Local Bot API Server) + build the co-located file path (backend reads the shared file dir → bytea-in-Postgres)**, resolving proof-capture's R8. Open: the file-read mechanism (shared-volume vs stream), co-location, webhook-at-scale, a sanity ceiling.

---

## Phase 5 — Conceptual Stabilization

**Accommodation check:** converged — the moment the code showed the bot is an explicitly-documented pure API client with a `BOT_BRIDGE_SECRET` seam and a Stage-B config knob, the inquiry reframed cleanly from "design it" to "confirm + activate"; the file path and the R8 resolution fell out. No thrash. (Status-quo-bias watched: the confirmation rests on positive evidence — the docstrings + the staged knob — not on "don't touch what exists.")

### SV6 — Stabilized Model

**The Telegram bot application architecture the user describes — "the bot is thin frontend; everything forwards to our own backend" — is already the project's explicit, documented design invariant.** The bot is a **pure API client**: a separate aiogram-v3 polling process that, per its own docstrings, "owns zero business logic; every rule lives behind the API calls; opens no DB sessions," talking to the FastAPI backend over an HTTP seam **already secured** by a `BOT_BRIDGE_SECRET` trust bridge. So this inquiry **confirms the architecture (the user's instinct is right and already realized) rather than designing it** — the riskiest framing, "redesign the bot," is moot.

The **"no limitations from the beginning" goal is a planned "Stage B"** the code already anticipates: the file cap is a config knob (`TG_FILE_LIMIT_MB`, commented *"raise after self-hosting"*), and the submit flow notes *"Stage B only changes `TG_FILE_LIMIT_MB`."* Activating it is three small moves: **self-host the Local Bot API Server** (Docker + a Telegram `api_id`/`api_hash`), **point aiogram's base URL at it** (a session-config change — identical bot code), and **raise the cap.**

The **one genuinely new build is the file path.** When a recording arrives, the Local Bot API Server downloads it to its file directory; the cleanest completion **co-locates the server + backend on a shared file volume**, so the bot forwards the backend a file **reference** (the local path) over the existing HTTP seam and the **backend reads the bytes directly** — keeping the bot truly thin (it never handles the bytes) and avoiding re-streaming gigabytes — then stores them as **bytea-in-Postgres** (per the proof-capture finding) and flips the Jump to `submitted`. (If co-location isn't available, the fallback is the bot streaming the bytes to a backend upload endpoint — workable, worse for big files.) This **resolves proof-capture's R8**: the `getFile` cap is gone, so the recording-length cap that finding proposed becomes **unnecessary** (`TG_FILE_LIMIT_MB` becomes a high sanity ceiling, or the guard is relaxed).

And the architecture's deeper payoff is **already banked**: because the backend is **client-agnostic** (the bot is just *one* frontend behind the API), "frontend" is plural — a **Mini App or web client** could be added later with **no backend rewrite**, which is the future-proofing the thin-bot principle buys. The Local Bot API Server adds the remaining control/security piece: **files + the download path stay on *our* infrastructure**, not Telegram's cloud — at the cost of one new operational surface (the local server: secure it on the internal network; let proof-capture's retention clean its file dir).

**How SV6 differs from SV1:** SV1 read it as "design the thin-bot-forward-to-backend architecture and adopt the local server." SV6 discovers the architecture **already exists as a documented invariant** (the bot is a pure API client; the seam is authed) and the local server is **already the planned Stage B** — so the inquiry **CONFIRMS + ACTIVATES** rather than designs; names the **one new build (the co-located file path)**; **resolves proof-capture's R8**; and surfaces the **client-agnostic backend** as the realized future-proofing (the bot is *one* frontend, not *the* frontend).

**Forward-resolution (for CONCLUDE):** this finding **resolves** `devdocs/inquiries/2026-06-17_09-26__proof-capture-storage/finding.md`'s **R8** (the Telegram `getFile` ~20MB cap) — by activating Stage B (the Local Bot API Server), the cap is removed and proof-capture's recording-length-cap mitigation is dropped. (Not an inherited commitment; a forward fix this inquiry hands back to proof-capture.)

**Open (flagged):** the file-read mechanism (shared-volume path read [preferred] vs bot-streams-bytes [fallback]); the co-location/deployment topology; webhook-vs-polling at scale; whether to keep a high `TG_FILE_LIMIT_MB` sanity ceiling vs fully unlimited.

---

## Telemetry

- **SV delta (SV1→SV6):** large — "design the thin-bot architecture + adopt the local server" → "the architecture is **already a documented invariant**; the local server is **already the planned Stage B**; the inquiry **confirms + activates** + builds the **one new piece (the co-located file path)** + resolves proof-capture's R8."
- **Perspective saturation:** Definitional/Internal-Consistency (the documented pure-API-client + the authed seam), Technical (the Stage-A→B config knob; the aiogram base-URL switch), and Strategic (confirm-not-redesign) produced the load-bearing anchors; Frame-exit caught the plural "frontend." Approaching saturation.
- **Ambiguity resolution ratio:** 6 collapsed (5 HIGH, 1 MED-HIGH); 4 OPEN (file-read mechanism, co-location, webhook-at-scale, the sanity ceiling). Plus a forward-resolution of proof-capture's R8.
- **Anchor diversity:** all five types across nine perspectives.
- **Failure modes watched:** **Status-quo bias (PRIMARY here, explicitly checked)** — the answer is "the architecture is already correct," so I tested whether that rests on *evidence* (the explicit docstrings + the Stage-B config knob — positive evidence) vs *protection* (it-exists-so-defend-it); it is evidence-based confirmation · Premature-stabilization (the reframe tested against the "design-from-scratch" counter and beaten on the documented-invariant evidence) · Anchor-dominance (the already-realized anchor is load-bearing, but the file-path build, the client-agnostic-backend, and the R8 resolution are independent pillars) · Perspective-blindness (Frame-exit caught the plural "frontend"; Risk surfaced the new operational surface) · Clean-resolution (Ambiguity 2 kept the co-location forcing at MED; Ambiguity 5 kept the fallback) · Self-reference (n/a).
- **Verdict: PROCEED** to Decomposition (the local-server infra, the base-URL switch, the file-path endpoint, the co-located file-read, the `TG_FILE_LIMIT_MB` change — as buildable pieces; mostly small, over an already-correct architecture).
