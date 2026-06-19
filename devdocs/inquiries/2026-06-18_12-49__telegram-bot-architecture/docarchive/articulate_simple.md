# Articulate-Simple — Telegram Bot Application Architecture

## User Input

```text
How to Bypass the Limit. If your application depends on reliably receiving large video recordings, you have two primary workarounds to prevent these files from being dropped. 1. Run a Local Telegram Bot API Server (Recommended) — Telegram provides an open-source version of the Bot API server that you can host on your own infrastructure. Increased Limits: running a local server completely removes the 20MB restriction (download 2GB, upload 2GB). Local Network Speed: files are transferred directly to your local server. Setup: via Docker or compile from the Telegram Bot API GitHub repo; change your bot library's base URL from https://telegram.org to your local server's URL. 2. Use a Telegram Client Framework (MTProto) — log in with a standard Telegram account (userbot) instead of a bot token; download up to 2GB (4GB with Premium); Telethon/Pyrogram/GramJS. [research excerpt: the local Bot API server acts as a middleware proxy between Telegram's main servers and your backend — user sends video → Telegram pushes it to your local Bot API server → it saves to your disk → notifies your backend via webhook/polling → getFile points to the local file path; identical bot code, only the base URL changes. MTProto is different: bypasses the Bot API entirely, logs in as a user account, streams files into memory, no separate server, but users must DM a user account (not a bot Start button) and Telegram is strict about userbot spam.]

based on this Local Bot API Server doesnt have limitations. and this is what i wanted from the very begining to not have limiattions.

lets dive deep and better refine our understanding of telegram bot application. tg bot part should be just a frontend logic and everything else should be forwarding to our own backend. this allows us have more control and security.

---
SAVE OUTPUT TO: /Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/articulate_simple.md
```

---

## Itemize

- **count:** 1
- **items:**
  - **Item A** — "Refine the Telegram bot application architecture: the bot is **thin frontend logic**; **everything forwards to our own backend**; the **Local Bot API Server** (self-hosted, no file limits) is the chosen transport — for **control + security**."

**Keep-together rationale:** the pasted research (local Bot API server vs MTProto) is *substrate* the user supplied; the actual ask is a single architectural principle — "the bot is thin frontend, everything forwards to our backend, via the local Bot API server." The "no limitations" stance and the "control + security" motivation are facets of that one principle, not separate work items. No clause-boundary or deliverable-type split → count = 1.

---

## Item A — Per-item Articulation

**Item text:** "Refine the Telegram bot application architecture — bot = thin frontend; everything forwards to our own backend; the Local Bot API Server (no limits) is the transport; for control + security."

### Stage 2 — Meta-questions + MQA

#### MQ1 — verdict-axis: *"What is the user asking for?"*
**Answer (identified-ambiguities-list):**
- **deliverable kind:** `articulate/establish the architecture principle` (bot = thin-frontend; forward-everything-to-backend; local-Bot-API-Server) vs `decide the open sub-questions` (Local Bot API Server vs MTProto; webhook vs long-polling; *where* the frontend/backend boundary sits; how it retrofits the existing bot) vs `a build/migration plan` (stand up the local server; refactor the bot to thin) vs `a control/security rationale` (why thin-bot + own-backend + local-API yields control + security).
- **"telegram bot application architecture" scope:** the `file-handling` (the local server removing the 20MB cap) vs the `thin-bot principle` (bot = frontend; everything forwards) vs the `infra` (the Local Bot API Server, Docker, the base-URL change) vs the `control/security posture` vs all of these.

#### MQ2 — context-need axis: *"What context does the response need that isn't in the statement?"*
**Answer (identified-ambiguities-list):**
- **verdict (what project state / prior outputs are needed):** the existing **bot** (`src/bot/` — the Telegram surface that runs the clarifier flow + handlers; which framework — aiogram / python-telegram-bot?); the **backend** (FastAPI + SQLAlchemy services + routers); the **proof-capture finding** (`devdocs/inquiries/2026-06-17_09-26__proof-capture-storage/`) whose **R8 (the `getFile` ~20MB cap)** this resolves; the **rail finding's "bot + web clients"** + the operator-runbook (the bot as a client); the settled frame.
- **kinds:** whether the deliverable is a written architecture principle/spec, a resolved decision-set (local-API vs MTProto; webhook vs polling), or an architecture diagram + the thin/thick boundary + a migration.
- **stance:** the transport — the **Local Bot API Server** (the user's chosen direction: self-hosted, no limits, identical bot code) vs the **public Bot API** (capped) vs **MTProto** (userbot, no server, but user-account constraints); and the **thin-bot** principle (the surface owns no domain logic).

#### MQ3 — intent-axis (WHAT): *"What action-endpoint is plausible?"*
**Answer (identified-ambiguities-list):**
- an `architecture-principle articulation` vs an `infra decision` (Local Bot API Server vs MTProto) vs a `build/migration plan` vs a `control/security-rationale map`.
- **which part:** the `file-handling` vs the `thin-bot principle` vs the `infra` vs the `security posture`.
- **what "the bot is thin frontend, everything forwards to backend" precisely means (load-bearing sub-ambiguity):** is the **bot a separate thin process** that relays Telegram updates to the FastAPI backend (a webhook/relay seam)? Or the **bot library running inside the backend** with handlers that immediately delegate to services (thin handlers, one process)? Or a **Mini App / web frontend** that POSTs to the backend (a different "frontend" entirely)? — materially different architectures.

#### MQ4 — boundary-axis: *"What is the user explicitly excluding?"*
**Answer (identified-ambiguities-list):**
- the **backend DOMAIN logic** (the clarifier, the verification, the money loop) — the bot *forwards* to it, it does not *own* it; this inquiry is the bot↔backend *architecture*, not the domain logic;
- the **proof-storage design** (the prior proof-capture inquiry — the Proof model / bytea / retention) — this inquiry resolves only the *transport* (the getFile cap via the local server), not the storage;
- **re-litigating** the local-Bot-API-Server choice as undecided — the user has *chosen* it ("this is what i wanted from the very beginning"); the principle articulation positions MTProto as the considered-and-rejected alternative, not an open contest;
- **re-deciding** the launch stance / the settled frame.

#### MQA — Meta-question alignment
**reconcile** + **surface:**
- **Reconcile (joint axis):** MQ1's "scope → thin-bot-principle" and MQ3's "what 'thin frontend, forward to backend' precisely means" name the **same underlying axis — the frontend/backend boundary axis**: *where does the Telegram surface end and our backend begin, and what shape is the seam* (a thin relay process forwarding updates · in-process thin handlers delegating to services · a Mini App POSTing to the backend)? Folded into one axis. This is the inquiry's load-bearing ambiguity. Preserved, not resolved.
- **Surface (irreducible overlap):** MQ3's infra (Local Bot API Server vs MTProto) overlaps MQ2's stance + MQ4's boundary: the user has *chosen* the local server, so this is not an open contest — but the principle articulation should still **position MTProto as the considered alternative + why local-API wins** (identical code, bot UX preserved, no userbot-spam risk). Named, not forced.

### Stage 3 — Deconstruct + MultiDepth

#### Deconstruct
**Tuple `(deliverable, kinds, bounds)`:**
- **deliverable:** a refined architecture understanding/principle of the Telegram bot application.
- **kinds:** an **architecture principle** (bot = thin frontend; everything forwards to our backend) + the **frontend/backend boundary** (the seam's shape) + the **Local-Bot-API-Server infra decision** (self-hosted, no limits; the base-URL change; webhook vs polling) + the **file/update flow** (user → Telegram → local API server → our backend) + the **control/security rationale**.
- **bounds:** the Telegram-surface ↔ backend *architecture*; **serves** the whole project (every bot interaction — the clarifier, proof-upload, payments-UX); **excludes** the backend domain logic, the proof-storage design, and re-litigating the chosen transport.

**Late-split check:** one coherent architecture-principle ask; the infra/boundary/security facets are aspects of it, not separate items. Keep-together holds; count remains 1.

#### MultiDepth
**Literal-statement:** "Based on the research that a Local Bot API Server removes the file-size limitations (which is what I wanted from the beginning), let's dive deep and refine our understanding of the Telegram bot application: the bot part should be just frontend logic, and everything else should forward to our own backend — this gives us more control and security."

**Identified-purpose-motivation-ambiguities (WHY-axis):**
- **control** — owning the pipeline: with the Local Bot API Server, files + updates flow through *our* infrastructure (not Telegram's cloud), so we control the data and the processing.
- **security** — the data (recordings, user data) lands on *our* infra rather than a third party's; the Telegram surface (the bot token) is isolated from the backend's domain logic, shrinking the attack surface.
- **no-limitations** — the explicit driver: remove the 20MB cap (and other Bot-API limits) *from the very beginning*, rather than designing around constraints (the recording-length cap the proof-capture inquiry proposed becomes unnecessary).
- **separation-of-concerns / maintainability** — a thin bot keeps the Telegram-specific code isolated; the backend stays framework-agnostic (the same backend can serve a web/Mini-App client — echoing the "bot + web clients" pattern).
- **future-proofing** — a clean bot↔backend seam lets the surface evolve (Mini App, web, other messengers) without rewriting the backend.

### Stage 4 — Rephrase (Considered Articulations)

Bounded by: deliverable = a refined architecture principle; identified ambiguities = the frontend/backend boundary axis, the local-API-vs-MTProto infra, the webhook-vs-polling, the control/security rationale, the file-flow; NOT-list = the backend domain logic / the proof-storage design / re-litigating-the-transport / re-deciding-the-stance; substrate = warm (the existing bot, the FastAPI backend, the proof-capture R8, the rail's bot-client).

1. **Architecture-principle articulation (literal):** establish the principle — the Telegram bot is thin frontend logic; everything forwards to our own backend; the Local Bot API Server removes file limits — and what that buys (control + security).
2. **Frontend/backend-boundary decision:** define precisely *where* "bot frontend" ends and "our backend" begins (a thin relay process forwarding updates · in-process thin handlers delegating to services · a Mini App POSTing to the backend) — the seam's shape is the deliverable.
3. **Infra decision (Local Bot API Server vs MTProto):** justify the transport — the Local Bot API Server (self-hosted, no limits, identical bot code, bot UX preserved) over MTProto (userbot, no server, but user-account/spam constraints), and the webhook-vs-polling + Docker setup.
4. **Control/security-rationale map:** articulate WHY thin-bot + own-backend + local-API yields control + security (data on our infra, isolated surface, smaller attack surface, no third-party limits).
5. **Build/migration plan:** stand up the Local Bot API Server (Docker), point the bot's base URL at it, refactor the existing bot toward thin-frontend-forwards-to-backend — interfaces + dependency order.
6. **Minimal-throwaway:** state the leanest version (run the Local Bot API Server, point the bot at it, keep handlers thin/delegating to backend services) and name precisely when the architecture needs more (MTProto, scaling, a separate relay process).

---

## Statement-Level Bundle

- **Itemize count:** 1
- **Per-item identifiers:** Item A — "Refine the Telegram bot application architecture (thin bot + forward-to-backend + Local Bot API Server, for control + security)."
- **LAYER 1 self-check (single LIGHT pass):**
  - Mode 1 Premature-split — not fired (count = 1; the research is substrate, the facets are one principle).
  - Mode 2 Late multi-item — not fired (checked at Deconstruct).
  - Mode 3 MQ bounded-extensibility — not fired (no fifth axis).
  - Mode 4 Per-operation firing missed — not fired (all operations emitted).
  - Mode 5 MQ2 missing verdict/kinds/stance — not fired (all three present).
  - Mode 6 MQ2 missing kinds/stance specifically — not fired.
  - Mode 7 2-shape violation — not fired (every MQ answer is an identified-ambiguities-list; the user's chosen-transport is recorded as a *given stance* in MQ2/MQ4, and the boundary-shape sub-decision is preserved as an ambiguity — not a commitment).
  - Mode 8 AMBIGUITY-NATURE conflation — not fired (MQ3 = WHAT/endpoints; MultiDepth = WHY/motivations; clean).
  - Mode 9 Considered-articulations drift — not fired (all 6 preserve the architecture-principle deliverable-shape, span identified ambiguities, exclude NOT-list vocab, stay within the warm substrate).
- **Friction:** low-MED — the ask is clear (refine the architecture: thin bot + forward-to-backend + local API server); the warm substrate (the existing bot + backend + proof-capture R8) is strong; the one load-bearing open (the frontend/backend boundary shape) is cleanly identifiable, and the chosen transport (local server) is a given the articulation records rather than re-opens.

## Self-Assessment Verdict

**HIGH-PROCEED** — clean self-check (zero fires) + low-MED friction. The Local Bot API Server is recorded as the **user's given stance** (not re-litigated); the load-bearing openness — the **frontend/backend boundary axis** (a thin relay process vs in-process thin handlers vs a Mini App POSTing to the backend) — is preserved as an ambiguity for the downstream pipeline, not adjudicated here.
