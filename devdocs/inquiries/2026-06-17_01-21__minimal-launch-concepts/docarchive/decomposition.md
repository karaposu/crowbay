# Decomposition — Minimal Launch Concepts

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/_branch.md` (decomposing the SV6 model from `sensemaking.md`: the thinnest end-to-end real-money loop — fund → store-proof → manually-review → settle — plus the ops/trust/legal minimum, custodial / TON-first / controlled-launch).

---

## Step 1–3 — Coupling Map (with top-down + bottom-up validation)

**Atoms (bottom-up, irreducible):** a stored payout address · a deposit transaction · a held escrow balance · an uploaded recording · the task's expected-outcome snapshot · a human approve/reject verdict · a payout/refund transaction · a lifecycle state · an operator identity.

**Coupling clusters (top-down) and where they cut:**

```
   RAIL+CUSTODY (10) ──underlies──┐
                                  ▼
   MONEY half:  [wallet-link (1)] → [funding+escrow-in (2)] ──held balance──► [settlement: payout+fee | refund (3)]
                                                                                      ▲
   SPINE:       [lifecycle state machine + money-notifs (6)] ◄─transitions─ all      │ verdict
                                                                                      │
   PROOF half:  [proof capture+store (4)] ──► [manual review console (5)] ───────────┘
                                  ▲
   OPS shell:   [operator role + admin surface (7)] ─hosts→ fund-confirm(2) · review(5) · payout/refund(3)
   GUARDS:      [identity floor + payout-approval (8)]  gates 2/3   ·   [platform ToS (9)] gates signup/transact
```

- **Strong coupling kept inside a piece:** escrow-in ↔ deposit-reconciliation (knowing a task is funded = matching its deposit) → one piece (2). Review-view ↔ approve/reject verdict (the tap IS the outcome) → one piece (5). Payout ↔ fee ↔ refund (the two release directions on one held balance, one operator action) → one piece (3).
- **Boundaries cut at low coupling:** wallet-address capture (1) vs release logic (3) [one-way: address flows in]; proof storage (4) vs review UI (5) [one-way: stored proof flows to the viewer]; the **verdict→settlement seam** (5→3) is the cleanest cut in the whole system — a single typed verdict crosses it.
- **The spine (6)** is cross-cutting by nature — fund/submit/review/settle each advance one shared state machine; defined once, consumed by all. Money-notifs fold into it (every transition notifies).
- **Bottom-up check:** the atoms group into exactly these clusters; no atom is split across a boundary; no atom-pair grouped that's actually independent. Top-down ↔ bottom-up **agree → HIGH confidence** on all boundaries except (1↔3) and (2↔3) which share the address/escrow state at MODERATE coupling (separable, interface-defined below).

---

## Step 4 — Question Tree (the ~10 concepts)

Each concept carries **{launch form · even-leaner alternative · graduation trigger}** per the SV6 model (the user's explicit "smaller simpler scope alternative" ask).

### Money half

**C1 — Wallet linkage.** *How does a Jumper (and a Launcher, for refunds) tell the platform where to receive crypto?*
- Verify: [ ] a payout address is captured + validated per user · [ ] address is editable before any payout · [ ] the rail (C10) is recorded with it.
- **Launch:** TON Connect / @wallet in-Telegram link (TON-native). **Leaner alt:** the Jumper pastes an address at payout time (no stored wallet). **Graduates:** when re-paste friction or wrong-address sends recur → persistent verified wallet.

**C2 — Task funding (escrow-in + reconciliation).** *How does a Launcher's money get held against a specific task?*
- Verify: [ ] Launcher is shown an amount + a deposit target · [ ] an inbound deposit is matched to the right task · [ ] the task moves to `funded` only when the held amount covers budget · [ ] held funds are recorded on the `Payment` ledger.
- **Launch:** platform hot-wallet + **TON transfer comment = task id** for reconciliation; a watcher (or operator) confirms. **Leaner alt:** operator manually confirms each deposit (no watcher). **Graduates:** when deposit volume exceeds manual/comment matching → per-task deposit addresses + auto-watcher.

**C3 — Settlement (payout + fee, or refund).** *How do held funds leave — to the Jumper on success, or back to the Launcher on failure?*
- Verify: [ ] on a `verified` verdict, the Jumper is paid `budget − commission` to their C1 address · [ ] commission is recorded · [ ] on `rejected`/expiry, the Launcher is refunded · [ ] every release is operator-triggered + audit-logged · [ ] double-release is impossible (idempotent on the held balance).
- **Launch:** operator clicks "pay"/"refund" in the admin shell (C7); platform signs the on-chain send (C10). **Leaner alt:** operator sends manually from the wallet app + marks settled. **Graduates:** when payout volume is high / trust matures → automatic release on verdict (and eventually contract escrow).

### Proof + verification half

**C4 — Proof capture + storage.** *How is the Jumper's recording (and the task's expected outcome) kept so a human can later check it?*
- Verify: [ ] the uploaded recording is persisted (not dropped, as today) · [ ] a snapshot of the task's expected outcome (the clarifier's normalized slots) is stored with it · [ ] both are retrievable by task/jump id · [ ] a retention/TTL knob exists.
- **Launch:** store the file (object storage / disk) + the slot snapshot; link to the jump. **Leaner alt:** store a link/forward to the recording in a private Telegram channel (no object store). **Graduates:** when volume/compliance needs it → managed object storage + lifecycle policies.

**C5 — Manual review console (verification).** *How does a human decide a task was completed, and emit a verdict?*
- Verify: [ ] an operator can view the recording + the expected outcome + task data for a submitted jump · [ ] approve/reject with a reason · [ ] the verdict is recorded and emits the settlement trigger (→ C3 via C6) · [ ] a queue of pending reviews exists.
- **Launch:** an admin view (C7) listing submitted jumps with proof + expected-outcome + approve/reject. **Leaner alt:** operator reviews in a Telegram channel and runs a `verify`/`reject` command. **Graduates:** when review volume exceeds human throughput → AI pre-screen, then the deferred AI verification pipeline.

### Spine

**C6 — Task lifecycle state machine + money-event notifications.** *What states does a task/jump move through from funded to paid, and who is told at each step?*
- Verify: [ ] states defined: `funded → submitted → under_review → verified|rejected → paid|refunded` (+ expiry) · [ ] transitions are server-enforced (no skips) · [ ] each transition fires the right notification (funded / submitted / paid / rejected / refunded) on the existing notifier · [ ] the existing Jump status machine is extended, not duplicated.
- **Launch:** extend the Jump status enum + transition guards; reuse the notification ledger. **Leaner alt:** a minimal status field + a few hardcoded notifications. **Graduates:** when states multiply (disputes, partial payouts) → a formal state-machine service.

### Ops · trust · legal (the launch-safety minimum that real money forces)

**C7 — Operator role + admin surface.** *Where and by whom are the manual actions (fund-confirm, review, payout, refund) performed?*
- Verify: [ ] an operator auth gate (generalize the clarifier's `OPERATOR_USER_IDS`) · [ ] a surface listing tasks/jumps/proofs with their state · [ ] it hosts the domain actions from C2/C3/C5 · [ ] every operator action is audit-logged.
- **Launch:** a thin admin API + minimal web view (or Telegram operator commands) gated by the operator list. **Leaner alt:** operator-only Telegram commands, no separate UI. **Graduates:** when operators > a handful / actions need separation-of-duty → a real roles/admin component.

**C8 — Identity floor + payout-approval.** *Who is allowed to move money, and what stops a bad payout?*
- Verify: [ ] a user must be phone-verified (built) + have accepted ToS (C9) to fund or be paid · [ ] payouts above a threshold require explicit operator approval · [ ] the custodial hot-wallet's key-custody is documented (where the key lives, who can sign) · [ ] basic anti-self-dealing check (Launcher ≠ Jumper on the same task).
- **Launch:** phone+ToS gate + operator approval on all payouts + a single documented signing key. **Leaner alt:** operator approves 100% of payouts manually (no threshold logic). **Graduates:** when fraud/volume appears → KYC tiers, multisig, automated risk scoring.

**C9 — Platform ToS / legal acceptance.** *What terms govern money handling, refunds, and custody — and how are they accepted?*
- Verify: [ ] a platform ToS covering custodial funds, refund policy, payout timing, prohibited tasks (links the existing task-policy ToS matrix) · [ ] acceptance recorded at signup/first-transaction · [ ] a custodial-funds + "not financial advice / crypto-risk" disclosure shown before funding.
- **Launch:** a ToS doc + an acceptance checkbox/flag recorded on the user. **Leaner alt:** a ToS link + implicit acceptance at first deposit. **Graduates:** when jurisdiction/regulatory exposure grows → counsel-reviewed terms, per-jurisdiction gating.

**C10 — Rail + custody decision (TON-first).** *Which chain(s), and how are platform funds custodied, sent, and confirmed?*
- Verify: [ ] rail chosen (TON-first; USDT — ideally USDT-on-TON — as named fast-follow) · [ ] custodial hot-wallet model documented (custodial + operator-release, per sensemaking Ambiguity 2) · [ ] send + confirm primitives exist (sign a transfer; confirm an inbound deposit) · [ ] a deposit-address/memo scheme (C2) and key-security note (C8) are decided.
- **Launch:** TON native (Telegram-native wallet UX + transfer comments); one custodial hot-wallet; library-based send/confirm. **Leaner alt:** TON only, fully manual sends by the operator from a wallet app. **Graduates:** when stable-value demand → add USDT-on-TON; when liability/volume → non-custodial contract escrow.

---

## Step 5 — Interface Map

| Source → Target | What flows | Direction |
|---|---|---|
| C10 rail+custody → C1, C2, C3 | wallet/send/confirm primitives + address+memo scheme | one-way (foundation) |
| C1 wallet-link → C3 settlement | the Jumper's (Launcher's) payout/refund address | one-way |
| C2 funding → C3 settlement | the held escrow balance per task (shared `Payment` ledger state) | one-way (in → out); **shared-state coupling — the assumption: C3 reads the exact held amount C2 wrote** |
| C5 review → C3 settlement | the `verified | rejected` verdict (the clean seam) | one-way |
| C6 lifecycle → C2/C4/C5/C3 | the allowed-transition gate (what each domain may do next) | bidirectional (domains advance state; state gates domains) |
| C6 lifecycle → notifier (built) | transition events → user notifications | one-way |
| C7 operator+admin → C2/C3/C5 | operator auth + the shell hosting fund-confirm/payout/refund/review | one-way (host); **assumption: the domain actions render into the shell's surface** |
| C8 guards → C2/C3 | "this user may transact" + "this payout is approved" gate | one-way (precondition) |
| C9 ToS → C8 / signup | the accepted-terms flag | one-way (precondition) |
| C4 proof-store → C5 review | the stored recording + expected-outcome snapshot | one-way |
| clarifier (built) → C4 | the normalized-slots expected-outcome snapshot at approval | one-way |
| C2/C3 → escrow `Payment` table (built backbone) | ledger rows | one-way |

**Hidden-coupling (assumptions) check:** (a) C2↔C3 share the escrow balance — the assumption "the held amount is authoritative and decremented exactly once" must live in C3's idempotency (flagged in C3 verify). (b) C7 hosts C2/C3/C5 actions — the assumption "the admin shell is the single place these fire" prevents duplicate ad-hoc paths. (c) C5→C3 assumes the verdict is final before settlement — the lifecycle (C6) enforces `under_review → verified` before `paid`. All three are named, not hidden.

---

## Step 6 — Dependency Order

- **Tier 0 (foundation, parallel):** **C10** (rail+custody decision) · **C6** (lifecycle spine) · **C7** (operator+admin shell). Everything hangs off these; they share little with each other.
- **Tier 1 (money-in + proof, parallel):** **C1** (wallet-link) ← C10 · **C2** (funding) ← C10, C6, C7 · **C4** (proof-store) ← C6, C7, clarifier.
- **Tier 2 (verification):** **C5** (review console) ← C4, C7, C6.
- **Tier 3 (the closing convergence):** **C3** (settlement) ← C1, C2, C5(verdict), C10, C6, C7 — the loop's closing piece, most dependencies.
- **Cross-cutting guards (must exist before real money moves; buildable alongside Tier 1–2):** **C9** (ToS) → **C8** (identity+payout-approval) → gate C2/C3.

No circular dependencies (the C6↔domains bidirectional is a shared-contract relationship resolved by defining C6's states first). Critical path: **C10 → C2 → C5 → C3** (fund the task → review the proof → settle).

---

## Step 7 — Self-Evaluation

**Minimum (3):**
- **Independence — PASS.** Each concept is answerable alone through its interfaces; the one genuine shared state (escrow balance, C2↔C3) and shared shell (C7↔C2/3/5) are interface-defined, not hidden.
- **Completeness — PASS.** The four unbuilt loop stages (fund/store/review/settle) + the spine + the ops/trust/legal minimum + the rail decision are all covered. Already-built components (auth, tasks, jumps, matching, clarifier, notifications, phone-verify) are the named substrate the concepts attach to — deliberately not re-listed (they aren't "to implement").
- **Reassembly — PASS.** Launcher funds (C2/C10) → task `funded` (C6) → Jumper performs + uploads (C4) → operator reviews (C5 in C7) → verdict → settlement pays/refunds (C3 to C1 via C10), gated by C8/C9, notified by C6. The whole loop reconstructs.

**Determination-mechanism check:** the two runtime determinations — "which task does this deposit fund?" (C2 reconciliation) and "may this user transact / is this payout approved?" (C8) — each have an explicit mechanism piece (C2's memo/address scheme; C8's phone+ToS+approval). Not missing.

**Full (4 more):**
- **Tractability — PASS (with notes):** C1/C9 are small; C2/C4/C5/C6/C7/C8 are single-focus buildable; **C3 and C10 are the heaviest** (C3 = the convergence; C10 = a decision + infra). Both are coherent single concepts but will likely recursively decompose at build time.
- **Interface clarity — PASS.** All cross-piece flows + the three assumption-couplings are explicit.
- **Balance — FLAG (mild):** complexity is not uniform — **C3 (settlement)** and **C10 (rail+custody)** carry more than C1/C9. This is honest, not an artifact: settlement is genuinely where the loop closes and the irreversibility/idempotency risk concentrates. Noted for innovation/critique to pressure-test, not a reason to re-cut.
- **Confidence — PASS.** Top-down clusters and bottom-up atoms agree on all boundaries; the two MODERATE-coupling seams (C1↔C3, C2↔C3) are interface-resolved.

**Verdict: PROCEED to Innovation.** The 10 concepts are a coherent, loop-closing partition. Innovation should focus on (a) the heaviest pieces C3 + C10 (the simplest safe settlement + rail), and (b) emergent simplifications across pieces (e.g., does USDT-on-TON collapse C10's fast-follow; can C5+C7 merge into one operator surface; can the whole money half start as a "manual-settlement-only" pilot that defers C2's watcher entirely).
