# Critique — Telegram Bot Application Architecture

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/_branch.md` (problem context = `sensemaking.md` SV6 + `decomposition.md` 6 pieces; candidates = `innovation.md` E1–E8 + the assembly "self-hosted Telegram gateway + control/data-plane split + client-agnostic backend + confirm-and-3-step-activate"). The pure-API-client invariant + the authed seam + the Stage-B config knob were verified in code during sensemaking.

---

## Phase 0 — Dimension Construction

**Extracted from sensemaking** (C1–C6, FP1–3, KI1–6, MN1–4) + the five `_branch` motivations: control / security / no-limitations / separation-of-concerns / future-proofing.

**Project-specific risk dimension check:** the candidate set touches project artifacts (the bot, the FastAPI backend, the `BOT_BRIDGE_SECRET` seam) + **new infra** (the self-hosted gateway) + **personal data** (recordings flowing through the gateway). → A mechanism-oriented risk axis is required: **D4 Operational-Robustness** (the gateway SPOF / ops) + the invariant-preservation sub-criterion.

**Frame-premise test — the candidate-space rests on the "confirm-not-design" reframe + the user's chosen transport. Four premises named + independently prosecuted:**

| Premise (claimed / inherited) | What-if-wrong | Independent evidence | Status |
|---|---|---|---|
| **FP-a** — the architecture is already correct (confirm, not design) | if a handler quietly violates the invariant (touches the DB / bytes inline), "confirm" is false and there IS design work | **codebase: the bot has NO DB session** (`main.py`); `api_client.py` is "the bot's ONLY way to do anything" — structurally enforced | **HOLDS — but add a verify-the-invariant audit step** |
| **FP-b** — the Local Bot API Server is the right transport (vs a Mini App) | a Mini App direct-upload avoids the gateway SPOF for files | the user chose the gateway; it keeps the bot UX + the existing `submit.py` flow | **HOLDS (user's choice); the Mini App is the named alternative** |
| **FP-c** — the gateway is the single Telegram integration point, in + out incl. "the rail's sends" | the rail's sends are **TON crypto transactions** (settlement refunds, withdrawals), NOT Telegram messages — the gateway has no role there | the rail finding: the sends are TON-chain, not Telegram I/O | **OVER-REACH — drop "the rail's sends" from the gateway's scope** |
| **FP-d** — the bot relays events, never bytes (control/data-plane split) | if not co-located, the bot streams bytes (the fallback) → the split isn't airtight in all deployments | the co-location requirement (sensemaking Ambiguity 5) | **HOLDS when co-located; the fallback relaxes it** |

FP-c (the gateway-serves-the-rail conflation) is the one **factual correction**; FP-a (verify the invariant) and FP-d (co-location-default) are the material sharpenings.

### Dimensions (weighted by purpose-fitness)

| # | Dimension | Weight | Critical? | Success criterion (substance/external-anchor where load-bearing) | Anchor |
|---|---|---|---|---|---|
| **D1** | **Invariant-Preservation** | 0.22 | ✅ CRITICAL | the bot stays a pure API client (no domain logic; never touches bytes in the primary path); the activation doesn't violate it. *Substance:* does any flow bypass the api_client / touch bytes? | C1/FP2/E2 |
| **D2** | **File-Path-Soundness** | 0.20 | ✅ CRITICAL | the recording reliably reaches the Proof store (gateway → shared dir → backend read → bytea); no-loss; co-location/fallback + staging-cleanup handled. | C4/C6/KI3/P4 |
| **D3** | **Reframe-Correctness / No-Overreach** | 0.16 | ✅ CRITICAL | the gateway reframe is accurate (the Telegram integration point) WITHOUT conflating non-Telegram things (the rail's TON sends). *Substance:* what exactly flows through it? | E1/FP-c |
| **D4** | **Operational-Robustness** | 0.14 | ✅ CRITICAL | the gateway SPOF/ops (stateful container; if down, no Telegram I/O); the api_id/hash credential; staging-dir cleanup. | E6/Risk perspective |
| **D5** | **Activation-Tractability / Confirm-Scoping** | 0.12 | HIGH | the "confirm + 3-step activation" is honestly low-risk (not a hidden redesign); the architecture really is done. *External anchor:* the code. | E3/FP-a |
| **D6** | **Future-Proofing-Honesty** | 0.08 | HIGH | the client-agnostic-backend / Mini-App-drop-in claim is real, not aspirational. | E4 |
| **D7** | **Feasibility** | 0.05 | MED | a known Docker image + one endpoint + config. | Resource perspective |
| **D8** | **Elegance** | 0.03 | LOW | the gateway + the control/data-plane split. | E1/E2 |

**Dimension validation (failure-mode #1/#4/#8 guard):** D1–D2 cover the invariant + the file path (the two CRITICAL build axes); D3 the reframe-correctness (the over-reach axis the default six omit); D4 the operational-robustness mechanism-risk (the gateway SPOF); D5 the confirm-scoping (external-anchor); D6 future-proofing-honesty; D7 feasibility; D8 elegance. The failure space (a violated invariant; a lost recording; an inflated/false gateway scope; the gateway down; a hidden redesign; an over-claimed drop-in) is spanned. No axis absent at the failure's actual plane.

---

## Phase 1 — Fitness Landscape

- **Viable region:** **confirm the (code-verified) pure-API-client architecture + activate the Local Bot API Server as the self-hosted Telegram gateway (Docker + base-URL switch + the file-path endpoint), the bot relaying events while the backend reads files from the shared dir → bytea-in-Postgres.** Grounded, low-risk, resolves proof-capture's R8.
- **Boundary region (viability depends on a contingency):** the **byte-free split** (depends on co-location — the bot-streams fallback relaxes it) and the **gateway-as-single-integration-point** (true for Telegram I/O; over-reaches if it claims the rail's TON sends). Strong cores, contingent/over-reaching → REFINE territory.
- **Dead region:** redesign-the-bot-from-scratch (it's already a pure API client); the bot owning domain logic; MTProto (loses the bot UX — sensemaking eliminated); keeping the 20MB cap.
- **Unexplored region:** the **gateway availability budget** (how much downtime of the whole Telegram surface is acceptable; whether HA is needed at launch) — no candidate quantifies it; adjacent to D4 → flagged, not fatal (single + auto-restart at launch).

---

## Phase 2 + 3 — Adversarial Evaluation + Verdicts

### E1 — The local server is our self-hosted Telegram gateway · **REFINE** (the scope over-reach — the load-bearing correction)
- **Prosecution (FP-c, substance):** the reframe claims the gateway is the integration point for "messages · file downloads · **the rail's sends**." But the rail's sends are **TON crypto transactions** (settlement refunds, withdrawals) — a *different rail*; the local Bot API server handles **Telegram I/O**, not TON-chain sends. Conflating them falsely inflates the gateway's scope.
- **Defense:** the gateway genuinely IS the single **Telegram** integration point (incoming messages/files + outgoing bot messages/notifications) — a real, useful consolidation.
- **Collision:** **REFINE** — the gateway is the single **Telegram** integration point (incoming messages + files + outgoing bot messages/notifications), which holds and is valuable. BUT **drop "the rail's sends" from its scope**: those are TON crypto (the rail's concern), not Telegram I/O. (Edge: pay-to-@username via the Telegram Wallet *might* touch Telegram, but the *crypto send* is TON.) **D3 catch — the one factual correction.**

### E2 — Control-plane / data-plane split · **SURVIVE** (co-location-default caveat)
- **Prosecution:** the split is clean only when co-located (the backend reads the shared dir). If not co-located, the bot streams bytes — violating "the bot never touches bytes." So the invariant is deployment-dependent, not airtight.
- **Defense:** the PRIMARY design (co-located) keeps the bot byte-free; the fallback (bot-streams) is an explicit, acknowledged degradation for the no-co-location case.
- **Collision:** **SURVIVE with a caveat** — the control/data-plane split is the right principle and airtight **when co-located** (make it the default deployment); the **bot-streams fallback (no co-location) is a known, documented invariant-relaxation** for big files. Default to co-location; flag the fallback. **D1/D2 ✓.**

### E3 — The architecture is DONE (confirm + 3-step activation) · **SURVIVE** (add a verify-step)
- **Prosecution (FP-a):** "confirm" assumes the existing bot *actually* upholds the invariant everywhere. "Documented as a pure API client" ≠ "every handler is byte-free + DB-free" — a flow could quietly violate it. Verified across all flows, or trusted from docstrings?
- **Defense:** the invariant is **structurally enforced** — `main.py` "opens no DB sessions," the `ApiClient` is "the bot's ONLY way to do anything," and the flows import the api_client, not the DB/services (verified). The bot *can't* reach the DB (it has no session).
- **Collision:** **SURVIVE with a verify-step** — the confirm is evidence-based (the bot has no DB session; the api_client is its only path), not assumed. Add a light **verify-the-invariant audit** (confirm no flow bypasses the api_client / handles bytes inline — the current `submit.py` has the cap logic inline, which is fine, but the audit makes "confirm" *validated*, not just trusted). **D5 ✓.**

### E4 — Client-agnostic backend / pluggable frontends · **SURVIVE** (auth-adapter caveat)
- **Prosecution:** "a Mini App is a drop-in, no backend rewrite" — but the auth is a `BOT_BRIDGE_SECRET` / telegram_id bridge; a Mini App needs a **different** auth (Telegram Mini App `initData` validation, not the bot bridge). So a new frontend isn't a pure drop-in — it needs its own auth adapter.
- **Defense:** the **domain** API (tasks, jumps, etc.) is client-agnostic (REST behind auth); only the **auth adapter** differs per frontend. The rules don't change; a Mini App adds an auth path, not a domain rewrite.
- **Collision:** **SURVIVE with a caveat** — the backend's **domain is client-agnostic** (the future-proofing is real: add a frontend without rewriting the rules), BUT **each frontend needs its own auth adapter** (the bot uses `BOT_BRIDGE_SECRET`; a Mini App uses `initData` validation). "Drop-in" = the domain API is reusable; the auth is a small new adapter — don't overclaim "zero new code." **D6 ✓.**

### E5 — The gateway's file dir is ephemeral staging · **SURVIVE** (cleanup-robustness caveat)
- **Prosecution:** two cleanup concerns now exist — the **staging** copy (gateway disk) AND the **durable** copy (bytea, proof-capture's retention). If staging cleanup fails, the gateway disk fills + crashes (the SPOF). Who deletes the staging file, and when?
- **Defense:** the backend deletes the staging file immediately after a successful ingest (read → store in bytea → delete the staging path) — simple + bounded.
- **Collision:** **SURVIVE** — the staging dir is ephemeral; the backend deletes the staging file right after ingest. *Caveat:* handle the ingest-failure case (don't delete on a failed ingest; retry) + a **periodic sweep for orphaned staging files** so the gateway disk can't fill (protecting the SPOF). **D2/D4 ✓.**

### E6 — The gateway is a SPOF + ops surface · **SURVIVE** (sharpened)
- **Prosecution:** the caveat undersells it — if the gateway is down, the bot can't receive OR send **anything** (the entire Telegram surface goes dark), not just proof uploads. That's a bigger availability risk than "one new container."
- **Defense:** true — but it's a well-trodden, stable Docker service (`tdlib/telegram-bot-api`); at launch (low volume) a single instance + auto-restart (Docker restart policy + a healthcheck) is proportionate; HA is the scaling graduation.
- **Collision:** **SURVIVE with a sharpened caveat** — the gateway is a **SPOF for the entire Telegram surface** (in + out), not just files; at launch, **a single instance + auto-restart + monitoring** is proportionate, with **HA as the scaling graduation**. Be honest it's a real availability dependency. **D4 ✓ sharpened.**

### E8 — Large-file ingest pattern · **SURVIVE** (folds into E2/P4)
- **Collision:** **SURVIVE folded** — the gateway-disk → backend-read IS the standard "upload-to-staging → app ingests (not through the request path)" pattern; fold into the file-path piece. **D2 ✓.**

### E7 — Mini App alternative data path · **DEFERRED** (note the de-risk value)
- **Prosecution:** deferring is fine, but the Mini App would **avoid the gateway SPOF for uploads entirely** (direct HTTP to the backend) — so it's not just an "alternative frontend," it's a way to de-risk the file path's gateway dependency.
- **Defense:** the user chose the bot+gateway; the gateway is acceptable at launch; the Mini App is a future option.
- **Collision:** **DEFERRED** — the Mini App is a future alternative *and* a way to remove the gateway from the upload path if the SPOF/ops cost bites (its **revival trigger**). At launch, the gateway is the chosen path. **D6 ✓.**

---

## Phase 3.5 — Assembly Check

The ACTIONABLE survivors compose into the **emergent architecture**. Evaluated as its own candidate:

- **Prosecution:** the headline rests on (a) the invariant being actually enforced (FP-a), (b) co-location for the byte-free split (FP-d), and (c) the gateway's availability (E6) — and E1's reframe **over-reached** on the rail's TON sends (FP-c). One factual correction + three caveats.
- **Defense:** **strip the over-reach + the caveats and the CORE stands** — confirm the (code-verified) pure-API-client architecture; activate the Local Bot API Server as the **Telegram** gateway (Docker + base-URL + the file-path endpoint); the bot relays events, the backend reads files from the shared dir → bytea-in-Postgres; resolves proof-capture's R8. Grounded (the code + the gateway pattern), a low-risk activation.
- **Collision:** **SURVIVE — the convergent finding.** The critique's net is one correction + five caveats, not a kill: **(1)** the gateway is the **Telegram** integration point (messages + files), **NOT the rail's TON sends** (correct the conflation); **(2)** **co-location is the default** for the byte-free split; the bot-streams fallback is a known invariant-relaxation; **(3)** add a **verify-the-invariant audit** step; **(4)** a Mini App needs its **own auth adapter** (the future-proofing is domain-level); **(5)** the gateway is a **SPOF for the whole Telegram surface** (single + auto-restart at launch, HA later); **(6)** **staging-cleanup robustness** (delete-after-ingest + a sweep). The **"confirm + activate the self-hosted Telegram gateway"** finding survives.

**Ranked survivors:**
1. **The grounded core** (confirm the pure-API-client architecture + activate the Telegram gateway + the co-located file path → bytea) — SURVIVE, **VALIDATED**, code-grounded, low-risk.
2. **E2 / E3 / E5** — SURVIVE (the control/data-plane split [co-located] · the confirm + verify · the ephemeral staging).
3. **E4 / E6 / E8** — SURVIVE (client-agnostic-domain [+auth adapter] · the SPOF [single+restart] · the ingest pattern).
4. **E1** — REFINE (drop the rail's TON sends from the gateway's scope — the one factual correction).
5. **E7** — DEFERRED (the Mini App — a future de-risk of the gateway dependency).

---

## Phase 4 — Coverage + Convergence

**Coverage map:** D1 (invariant) — E2/E3, substance-probed (the bot has no DB session) · D2 (file-path) — E2/E5/E8 · D3 (reframe-correctness) — **E1, the rail-sends over-reach caught** · D4 (ops-robustness) — E5/E6 · D5 (confirm-scoping) — E3, **external-anchor validated** (the code) · D6 (future-proofing) — E4/E7 · D7/D8 — feasibility/elegance. All eight dimensions discriminated (1 REFINE + 1 DEFER + 6 SURVIVE-with-caveats; no rubber-stamp — the E1 correction + the E4/E6 catches are real; no nitpick — the dead region was pre-eliminated upstream).

**Convergence:** a **clean SURVIVE with no critical-dimension caveat exists** — the grounded confirm + activate core (D1/D5 external-anchor validated, D2 the co-located path). The landscape is stable (re-ranked, no new region; the availability budget flagged unexplored). The material movements are the **E1 scope correction** + the **five caveats**. → **TERMINATE with ranked survivors.**

**Signal: TERMINATE.** The architecture survives; the critique's value-add is the corrections CONCLUDE must carry: **(1)** the gateway = Telegram I/O only, NOT the rail's TON sends; **(2)** co-location default + the bot-streams fallback as a known invariant-relaxation; **(3)** the verify-the-invariant audit step; **(4)** a Mini App needs its own auth adapter; **(5)** the gateway-SPOF (single + auto-restart at launch); **(6)** staging-cleanup robustness. Open flags: the **gateway availability budget** (HA timing); whether to keep a high `TG_FILE_LIMIT_MB` sanity ceiling.

---

## Convergence Telemetry

- **Dimension coverage:** 8 dimensions, all discriminating. Project-specific risk axis present (D4 operational-robustness). Frame-premise dimension present (D3 carries FP-c; D1/D5 carry FP-a). Substance + external-anchor criteria stated (D1/D5) and probed (E3 against the no-DB-session code; E1 against the rail being TON-not-Telegram).
- **Adversarial strength: STRONG.** Prosecution landed real hits — the **E1 gateway-serves-the-rail's-TON-sends conflation** (a factual over-reach corrected), the **E4 a-Mini-App-needs-its-own-auth-adapter** catch, and the **E6 SPOF-for-the-whole-Telegram-surface** sharpening are advocate-would-pause objections, not nitpicks. Defense saved the grounded core honestly.
- **Landscape stability: STABLE** (re-ranked, no new region).
- **Clean SURVIVE exists: YES** — the grounded confirm-and-activate core (code-validated).
- **Mechanism-independence:** the **core is VALIDATED** (cites the pure-API-client docstrings, the no-DB-session structure, the authed `BOT_BRIDGE_SECRET` seam, the Stage-B config knob, + the canonical API-gateway pattern); **no external-API quarantine** — the local Bot API server is a known stable component, and api_id/hash is a standard credential, not an unvalidated dependency.
- **Failure modes observed:** none uncaught. Actively guarded: #1 Wrong-Dimensions (validated D-set against the 9 sensemaking perspectives) · #2 Rubber-Stamping (1 REFINE + 1 DEFER + the E1/E4/E6 hits) · #3 Nitpicking (no purpose-fulfilling candidate killed; severity-weighted) · #4/#8 Dimension/Axis-Absence (D3 reframe-correctness + D4 ops-robustness added the over-reach + SPOF axes the default six omit) · #5 False-Convergence (a clean validated SURVIVE backs the terminate) · #9 External-Grounding-Absence (the code external-anchor fired — the no-DB-session invariant; the rail-is-TON correction).

**Output: PROCEED** — TERMINATE with the grounded confirm-and-activate-the-Telegram-gateway architecture as the ranked survivor; CONCLUDE carries the one correction (gateway = Telegram I/O, not the rail's TON sends) + the five caveats (co-location-default, verify-the-invariant, the Mini-App auth-adapter, the gateway-SPOF, staging-cleanup). Next: Routelister (the exhaust step).
