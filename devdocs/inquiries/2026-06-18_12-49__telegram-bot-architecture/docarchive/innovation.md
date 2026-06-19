# Innovation — Telegram Bot Application Architecture

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/_branch.md` (seed = the 6 decomposition pieces; the user's stance = the Local Bot API Server, "no limitations from the beginning").

## Seed + Methodology-Mode

**Seed:** the pieces (P1 local-server · P2 base-URL-switch · P3 cap-change · P4 file-path · P5 co-located-deployment · P6 confirm/document), reframed by sensemaking as **confirm the already-correct pure-API-client architecture + activate the planned local-server "Stage B" + build the one new piece (the co-located file path)**. Where are the emergent collapses, simplifications?
**Inherited mode:** Standard-default. **Alternative named:** Contrarian-rethink — challenge whether the bot / the local server is even needed (a Mini App instead). **Decision:** Standard-default, route the contrarian work through the **Inherited Frame Audit**.

**Central assumptions (audit):** A1 the bot is the surface · A2 the architecture is already correct (confirm not redesign) · A3 activate the local server (Stage B) · A4 the co-located shared-volume file path (the bot stays thin) · A5 the local server is for the proof download.

---

## Phase 2 — Generate (7 mechanisms × generic / focused / contrarian)

**1. Lens Shifting (Framer)**
- *generic* — under a **"the local server is our private Telegram gateway"** lens: it's a self-hosted edge that owns ALL Telegram I/O (in AND out), not just the file download.
- *focused (P1)* — under a **"Stage B is a config flip"** lens: the activation isn't a project — a known Docker image + one config + one endpoint; the architecture work is already done.
- *contrarian* — under a **"drop the bot, use a Mini App"** lens: skip the Bot API file pipe entirely; the Jumper uploads via a Mini App directly to the backend (HTTP), no gateway needed for files. (challenges A1/A3.) → the user chose the bot+gateway; this names the Mini App as the alternative the client-agnostic backend already supports.

**2. Combination (Generator)**
- *generic* — **the local server (Telegram I/O) + the rail's send path (refund/withdrawal sends) = ONE self-hosted Telegram gateway for ALL Telegram traffic** (the bot's messages, the file downloads, AND the sends) — one gateway we control.
- *focused* — **the shared volume + bytea-in-Postgres + proof-capture's delete-after-dispute = the gateway's file dir is ephemeral STAGING**; the durable copy is bytea; the backend ingests + deletes from staging.
- *contrarian* — **the pure-API-client invariant + the client-agnostic backend = the bot is just ONE of N frontends**; the "Telegram bot architecture" is really "a client-agnostic backend with pluggable frontends" (the bot is incidental). *(near-miss — confirms the future-proofing.)*

**3. Inversion (Framer; depth-checked)**
- *generic* — "the bot downloads the file and sends it to the backend" → "the LOCAL SERVER puts the file on disk; the bot hands the backend a path" (component) → again → "**the bot doesn't touch the file at all; the backend ingests from the gateway's disk — the bot's only job is to relay the EVENT (a file arrived for jump X), not the DATA**" (system; the bot relays events, never data).
- *focused (the thin-bot invariant)* — "the bot forwards everything to the backend" → "**the bot forwards REFERENCES + EVENTS, never bytes — the data plane (files) bypasses the bot entirely; the bot is the CONTROL plane**" (system; control-plane / data-plane split).
- *contrarian (A2)* — "we need to design the architecture" → "**the architecture is DONE — there's nothing to design, only to activate + document**" (the confirm-not-design realization, sharpened; the deliverable is a confirmation + a 3-step activation).

**4. Constraint Manipulation (Framer; both directions)**
- *ADD* — "the bot must never read file bytes" → forces the shared-volume/backend-read design (the control-plane/data-plane split); keeps the invariant airtight.
- *ADD* — "all Telegram I/O goes through our self-hosted gateway" → one chokepoint to secure, monitor, rate-limit — full control.
- *REMOVE* — "remove the public Telegram cloud from the data path" → the gateway means files never leave our infra (the control/security win, by construction).
- *REMOVE* — "remove the bot from the file path" → the Mini App direct upload (= Lens-contrarian) OR the gateway-writes-disk / backend-reads (the bot relays only the event).

**5. Absence Recognition (Generator; both levels)**
- *patch* — **the staging-dir cleanup** — the gateway's file dir fills up; the **staging copy** must be deleted after the backend ingests it (distinct from proof-capture's durable-copy retention).
- *patch* — **the gateway failure mode** — if the gateway is down, NO Telegram I/O at all (a single point of failure) → monitor + auto-restart.
- *redesign (from-scratch)* — the architecture is a **control-plane (the bot: events + commands over the authed HTTP seam) / data-plane (files: gateway disk → backend, bypassing the bot)** split — the canonical "thin client, fat backend, out-of-band data" pattern.
- *redesign (already-present)* — the project **already** has the pure-API-client bot + the authed seam + the Stage-B config knob → the "design" is done; the redesign-level absence is just the file path + the gateway.

**6. Domain Transfer (Generator; native + different)**
- *native (web / proxy)* — the local Bot API server is a **reverse-proxy / API gateway** (like nginx in front of an app, or an API gateway in front of microservices) — it terminates Telegram's protocol and hands our backend clean HTTP + files-on-disk. The canonical gateway pattern.
- *native (media / upload)* — the **large-file upload pattern**: the client uploads to an edge/staging store; the app server ingests from staging (NOT through the app's request path) — exactly the gateway-disk → backend-read split (avoids streaming GBs through the app).
- *different (mailroom / package receiving)* — a mailroom receives packages, logs them, and **notifies** the recipient (the event); the recipient picks up from the mailroom (the data). Validates the event/data split (the bot = the notification; the file = picked up from the gateway).

**7. Extrapolation (Generator)**
- *generic* — as more clients are added (Mini App, web), the client-agnostic backend serves them all; the bot becomes one of several thin frontends → "Telegram bot architecture" generalizes to "a multi-frontend backend."
- *focused* — as Telegram I/O grows (files, sends, the rail), the self-hosted gateway becomes the **single Telegram integration point**; everything Telegram routes through it → consolidate all Telegram code behind the gateway.
- *contrarian* — as the project scales, the gateway (a stateful container with a file dir) becomes an ops burden / SPOF → HA it, OR move uploads to a Mini App direct path that needs no gateway. The gateway may be a transitional choice.

---

## Inherited Frame Audit

| Assumption | Type | Challenged? | By |
|---|---|---|---|
| A1 the bot is the surface | Design | **YES** | the Mini App (Lens/Constraint-REMOVE contrarian) — the user chose the bot+gateway; the Mini App is the named drop-in alternative the client-agnostic backend supports |
| A2 the architecture is already correct | Belief | **YES → stronger** | "we need to design it" FAILED (the code is the documented invariant) → confirm-not-design |
| A3 activate the local server | Design | **YES → broadened** | the Mini App (no gateway for files) → the gateway still wins for the bot-surface + ALL Telegram I/O (one integration point); the Mini App only handles uploads |
| A4 the co-located shared-volume file path | Belief | **YES → stronger** | "the bot streams the bytes" FAILED the thin-bot invariant → the control-plane/data-plane split (bot never touches bytes) |
| A5 the local server is for the proof download | Design | **YES → broadened** | "it's for ALL Telegram I/O" (Combination-generic) → the gateway is the single Telegram integration point (in + out), not just the proof download |

All five challenged → audit **strengthens** (the gateway reframe broadens the local server; the control-plane/data-plane split makes the thin-bot invariant airtight; confirm-not-design holds; the Mini App is named-not-chosen). No override.

---

## Phase 3 — Test (survivors + dispositions)

| # | Candidate | Nov | Survives | Fertile | Action | Mech-indep | Disposition |
|---|---|---|---|---|---|---|---|
| **E1** | **The local server is OUR self-hosted Telegram GATEWAY** (the single Telegram integration point — in AND out: messages · file downloads · the rail's sends), an API-gateway/reverse-proxy pattern | HIGH | survives — the canonical gateway pattern | HIGH | HIGH | domain + lens + combination (3) | **ACTIONABLE** — the headline reframe |
| **E2** | **Control-plane / data-plane split** (the bot relays EVENTS + commands [control]; FILES bypass the bot entirely [data: gateway disk → backend read]) | HIGH | survives — makes the thin-bot invariant airtight | HIGH | HIGH | inversion + constraint | **ACTIONABLE** — the file-path design principle |
| **E4** | **The client-agnostic backend = pluggable frontends** (the bot is ONE frontend; a Mini App / web is a drop-in, no backend rewrite) | HIGH | survives — grounded in the pure-API-client code | HIGH | HIGH | combination + extrapolation | **ACTIONABLE** — the future-proofing |
| **E3** | **The architecture is DONE — the output is a confirmation + a 3-step activation, not a design** | MED-HIGH | survives — the documented invariant | HIGH | HIGH | inversion | **ACTIONABLE** — the honest scoping |
| **E5** | **The gateway's file dir is ephemeral STAGING** (the durable copy is bytea-in-Postgres; the backend ingests + deletes from staging) | MED-HIGH | survives | HIGH | HIGH | combination + absence | **ACTIONABLE** — the staging lifecycle |
| **E8** | **Large-file ingest = upload-to-staging → app ingests** (not through the request path) — the gateway-disk→backend-read IS this pattern | MED | survives | MED | HIGH | domain | **ACTIONABLE** — folds into E2/P4 |
| **E6** | **The gateway is a SPOF + an ops surface** (a stateful container; if down, no Telegram I/O) — monitor/restart; HA at scale | MED | survives | MED | HIGH | absence | **ACTIONABLE** — the operational caveat |
| **E7** | **The Mini App is the alternative data path** (direct upload to the backend, no gateway for files) — a future frontend OR a fallback | MED | survives — the client-agnostic backend supports it | MED | needs the frontend | lens + constraint | **DEFERRED** — a future-optional alternative frontend |

**RE-TEST trigger:** E1 (gateway for ALL Telegram I/O) recasts the decomposition's "P1 = the proof download fix." Re-tested: the local server is the **single Telegram integration point** — it also serves the rail's send path (if the bot sends), so consolidating ALL Telegram I/O behind it is the bigger win, not just proof. ✓ And E2 (control-plane/data-plane) recasts "P4 = the bot forwards a reference": the bot relays the **event**; the file is **data-plane**; the bot never touches bytes — a cleaner, airtight invariant. ✓

---

## Assembly Check — the emergent architecture

Combining the ACTIONABLE survivors:

> **The Telegram bot application architecture is a client-agnostic backend with thin, pluggable frontends, fronted by our self-hosted Telegram gateway — and it already exists; the inquiry confirms + activates it.** The bot is a **pure API client** (a documented invariant): a separate aiogram process relaying **events + commands** to the FastAPI backend over an authed HTTP seam (the **control plane**), owning zero domain logic. The **Local Bot API Server is our self-hosted Telegram gateway** (E1) — the single Telegram integration point, in and out — which removes the file-size limits and splits **files onto a data plane that bypasses the bot entirely** (E2): the gateway writes the recording to its disk (ephemeral **staging**, E5), the bot relays only the *event* ("a file arrived for jump X"), and the **backend reads the bytes from the shared dir** and stores them durably as **bytea-in-Postgres** (then the staging copy is deleted). Because the backend is **client-agnostic** (E4), the bot is *one* frontend — a **Mini App** is a drop-in future frontend / no-gateway data-path alternative (E7). Activation is **three small moves over an already-correct architecture** (E3): self-host the gateway (Docker + api_id/hash), point aiogram's base URL at it, build the one file-path endpoint — resolving proof-capture's R8 (the cap, and its length-cap mitigation, gone). The gateway is **one new operational surface** (E6: a stateful container / SPOF — monitor it).

**Emergent value:** the reframe from "fix the file download" to **"our self-hosted Telegram gateway + a control-plane/data-plane split over an already-client-agnostic backend"** does three things: (1) it **broadens the local server** from a one-off proof fix to the **single Telegram integration point** (in + out — it also serves the rail's send path, consolidating ALL Telegram I/O behind one gateway we control); (2) it makes the **thin-bot invariant airtight** — the bot relays events/commands (control plane), never file bytes (data plane), so "the bot is a pure API client" holds even for large media; (3) it **confirms the architecture is done** — the deliverable is a confirmation + a 3-step activation, not a redesign — and surfaces the **client-agnostic backend** (the bot is one frontend, the Mini App a drop-in) as the realized future-proofing. This serves control (all Telegram I/O on our infra, one chokepoint), security (the bot isolated, the authed seam, files never leave our infra), no-limitations (the gateway removes the caps), and ship-readiness (config + one endpoint, not a rewrite). One operational caveat: the gateway is a stateful SPOF to monitor.

---

## Telemetry

- Generators: **4/4** (Combination, Absence, Domain-Transfer, Extrapolation) · Framers: **3/3** (Lens, Constraint, Inversion)
- **Convergence: YES** — Domain (the API-gateway / reverse-proxy pattern) + Lens (our private Telegram gateway) + Combination (all Telegram I/O behind it) converge on **"the local server is our self-hosted Telegram gateway"** (E1); Inversion + Constraint independently reach the **control-plane/data-plane split** (E2). High confidence.
- Survivors tested: **8/8** (6 ACTIONABLE [E1/E2/E3/E4/E5/E6/E8], 1 DEFERRED [E7 Mini App], [E8 folds into E2]) · RE-TEST fired (the gateway is for ALL Telegram I/O, not just proof; the bot relays events, never bytes).
- Inherited Frame Audit: fired-and-satisfied (all 5 challenged; A2/A4 stronger, A3/A5 broadened; the Mini App named-not-chosen; no override).
- Failure modes observed: **none** — not premature-eval; not single-mechanism (7); not early-frame-lock (kept going past the gateway reframe to the control/data-plane split + the staging lifecycle + the SPOF); not innovation-without-grounding (the API-gateway pattern + the repo's pure-API-client docstrings + the Stage-B config knob + the authed seam); not exhaustion; not survival-bias (the Mini App + the "design-from-scratch" inversions surfaced honestly and were positioned, not buried).
- **Overall: PROCEED** — the **"self-hosted Telegram gateway, control-plane/data-plane split, client-agnostic backend, confirm-and-3-step-activate"** architecture is the headline for Critique, with the gateway-as-SPOF as its one operational caveat.
