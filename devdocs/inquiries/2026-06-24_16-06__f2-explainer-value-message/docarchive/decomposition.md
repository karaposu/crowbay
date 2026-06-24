# Decomposition — F2 explainer write+build plan

## User Input

> Decompose the stabilized F2 explainer (M1) into dependency-ordered WRITE/BUILD pieces. Dependency order = build sequence; question-tree = per-piece what+done. Coupling map + question tree + interface map + dependency order + self-eval. SETTLED (frame/structure/stance) vs OPEN (residual ToS/FTC risk = founder; final polish). Design plan, not execution. [Seeds P1–P6 + the hidden gate coupling + interfaces in the branch/grounding.]

**Prerequisite check:** the whole is understood (sensemaking M1, one paragraph). Proceed.

---

## 1. Coupling Map

**Clusters / pieces:**
- **[SPEC] P1 · the positioning frame** — settled by sensemaking (the deliverable↔outcome architecture + legitimacy reframe + per-claim stance). The constraint the copy expresses; not itself a build.
- **[CONTENT] P2 · the EN copy + P3 · the TR/RU copy** — the writing cluster. P2 expresses P1; P3 adapts P2. Content, not code.
- **[CONTAINER] P4 · the catalog keys** — holds the copy (P2+P3) as `src/i18n/` keys; mechanical, mirrors the F1 pattern.
- **[BOT] P5 · the F2 screen handler + P6 · the onboarding-vs-change gate** — the code cluster; renders the keys at the right moment.
- **[DEFERRED] the ToS disclaimer + compliance review** — named, not built (the residual A-8, founder's risk).

**Boundaries (low-coupling cuts):** spec ↔ copy (P1 is fixed; writing is separate work); copy ↔ container (the words vs where they live); content ↔ code (P2/P3 are writing; P5/P6 are bot code); EN ↔ TR/RU (translation is parallel, founder-owned).

**Hidden Coupling (HC) — the onboarding-vs-change gate (the load-bearing decision).** The shipped F1 `cb_set_language` is reached from **two** entry points — the **first onboarding pick** (`cmd_start` shows the picker because `User.language` is null) AND a later **`/lang` change** (`cmd_lang`/`cb_language`). The explainer must show **only on the first pick**, not on a change or a returning `/start`. So P6 must distinguish them. **Resolution (the boundary decision):** in `cb_set_language`, check whether the account had a language **before** this set — `null → set` = onboarding (show explainer → welcome); `had-one → set` = change (just confirm). This needs **no schema change** (the picker was only shown at onboarding *because* language was null). A dedicated `User.onboarded` flag is the more robust graduation (decouples "saw explainer" from "has language") **if** onboarding grows (F3–F6) — but the had-prior-language check is sufficient for the pilot.

---

## 2. Question Tree (pieces as questions + done-criteria)

**P1 · "What positioning does the copy express?"** *(settled — sensemaking M1)*
- [ ] frame = deliverable↔outcome (bold input / possibility outcome) + legitimacy reframe + per-claim stance (bold: algorithm/targeted/engagement · hedge: Discover/outcome · careful: reviews). *(already fixed; the spec, not a build)*

**P2 · "What does the English explainer say?"** *(the core write)*
- [ ] hook (1 bold line — the verified, targeted, real human workforce).
- [ ] compact legitimacy mechanism (real verified people; proven by recording — NOT the ID/diploma list); leans real/verified/genuine over "organic".
- [ ] 4 ordered use-case bullets: **targeted engagement (hero)** → **app-testing (safe-strong)** → reach (LinkedIn/Reddit) → **reviews (careful — real users, honest feedback)** → "and a lot more".
- [ ] the algo/Discover **outcome possibility-framed** ("you can get past the feed… you may even feature in Discover"); **no "trick"; no guarantees.**
- [ ] a "Got it / Let's go 🚀" button label.
- [ ] tight (not a wall); Launcher/buyer voice; consistent with the shipped WELCOME tone.

**P3 · "What do the TR + RU explainers say?"** *(parallel; founder-owned TR)*
- [ ] EN adapted (not literal) to TR (the founder owns the marketing tone) + RU (drafted + reviewed), same stance.
- [ ] persuasion quality (harder bar than UI strings); brand terms kept English; informal address.

**P4 · "Where does the copy live?"** *(container)*
- [ ] `EXPLAINER_INTRO` + `EXPLAINER_USES` (+ `BTN_GOT_IT`) added to `en.py`/`tr.py`/`ru.py`.
- [ ] `i18n.missing_keys()` stays empty (the completeness guard green).

**P5 · "How does the bot show the explainer?"** *(bot code; gated by P4)*
- [ ] after the first language pick, render `EXPLAINER_INTRO` + `EXPLAINER_USES` + a "Got it" inline button.
- [ ] the button advances to the welcome+menu.

**P6 · "When does the explainer show (and not)?"** *(the HC determination)*
- [ ] shows **only** on the first language pick (onboarding) — via the **had-prior-language check** in `cb_set_language`.
- [ ] does **not** show on a `/lang` change or a returning `/start`.

**Deferred (named, NOT built):** a ToS/legal disclaimer line + a pre-public compliance review (residual A-8 — the founder's risk call; not a pilot blocker).

---

## 3. Interface Map

| Source | → Target | What flows | Direction |
|---|---|---|---|
| P1 frame | → P2 EN copy | the positioning the copy must express | one-way |
| P2 EN copy | → P3 TR/RU | the source to adapt (stance + structure) | one-way |
| P2 EN copy | → P4 keys | the EN key values | one-way |
| P3 TR/RU | → P4 keys | the TR/RU key values | one-way |
| P4 keys | → P5 handler | the strings the handler renders via `t()` | one-way |
| F1 picker state (**had-prior-language?**) | → P6 gate | the onboarding-vs-change signal | one-way |
| P6 gate | → P5 handler | run-the-explainer-iff-onboarding | one-way (control) |
| P5 button | → welcome | advance to the menu | one-way |

**Assumptions-not-data check (caught):** P5 assumes it runs only at onboarding — but `cb_set_language` is shared with `/lang` (HC). The gate (P6) makes that assumption explicit + true; without it, P5 would wrongly re-show the explainer on every language change.

---

## 4. Dependency Order (the build sequence)

```
P1 frame (settled)
   └─→ P2 EN copy ──┬─→ P4 catalog keys ─→ P5 handler + P6 gate ─→ F2 SHIPS
                    └─→ P3 TR/RU copy ── parallel; fills the TR/RU key values ──┘
                                                                  ▼
                                          [deferred] ToS disclaimer + compliance review
```

- **Critical path:** P2 (write EN) → P4 (keys) → P5 + P6 (handler + gate).
- **Parallel:** P3 (TR/RU) — the EN keys can land first; TR/RU fill in (EN fallback covers the gap meanwhile).
- **Deferred:** the disclaimer + compliance review (founder's risk; not a pilot blocker).
- **Cross-feature:** P5/P6 plug into the *already-shipped* F1 picker flow (`start.py`) — F2 is a small insertion, not new infrastructure.

---

## 5. Self-Evaluation

| Dimension | Verdict | Note |
|---|---|---|
| **Independence** | PASS | each piece answerable alone via the interfaces; P3 fully parallel; P1 is fixed input. |
| **Completeness** | PASS | covers M1 — copy (P2) + 3-lang (P3) + container (P4) + screen (P5) + gate (P6) + the deferred risk named. |
| **Reassembly** | PASS | P2–P6 + interfaces = a working, shown-once F2 explainer. Determination-mechanism check: the runtime "is this onboarding?" determination **is** owned by a piece (P6, the had-prior-language gate) — not presupposed. |
| **Interface clarity** | PASS | all flows explicit; the HC (shared `cb_set_language`) surfaced + converted to the P6 gate. |
| **Balance** | NOTE | the **writing** (P2/P3) is the heaviest + where risk concentrates (the bold↔defensible execution); P4 mechanical; P5/P6 small code. Expected for a copy deliverable. |
| **Confidence** | HIGH | top-down clusters and bottom-up atoms agree; cuts at low-coupling valleys. |

---

## 6. SETTLED vs OPEN

**SETTLED (the spine):** the positioning frame (P1); the copy structure (hook→mechanism→4 ordered bullets→button); the per-claim stance + lead ladder; compact mechanism depth; shown-once; Launcher-facing; 3-language; 2–3 catalog keys; the **gate via the had-prior-language check** (no schema change).

**OPEN (founder / polish):** the **residual ToS/FTC risk** (the founder's call — framing ≠ immunity); the **final word-polish** of the copy (→ Innovation/finding writes the actual words); whether a **disclaimer line** is wanted; the minor impl choice **onboarded-flag vs prior-language-check** (the latter recommended for the pilot).
