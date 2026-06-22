# Capability-rendered gating model (R3)

> The durable form of route **R3** (teleological / DEVELOP) from `routelister.md`. It develops the frontend consumption of the **/me capability shim** (R1, built in `src/services/capabilities.py` + `GET /auth/me`): the dashboard renders sections and action buttons from **capabilities**, never from role-strings. The shared action→capability contract is encoded in `services.capabilities.ACTION_CAPABILITY` and guarded by `src/tests/test_capability_gating.py`.

## The model in one sentence

The UI gates every section and every button on **one predicate** — *is the required capability present in the session's capability set?* — where the set comes from `GET /auth/me` (`me.capabilities`). The UI never reads a role; it reads capabilities. So the UI and the backend gate name the **same** capability, and they cannot drift.

## Why capabilities, not role-strings (the failure it avoids)

A plain build hardcodes role checks in the UI: `if role === "operator" show Release`. Those scattered string checks inevitably fall out of sync with the backend's real gate (which authority can actually do what), producing the worst bug class for a money tool — **a button that shows but the API 403s**, or worse, an action the UI hides but the API allows. Gating on capabilities — resolved from the same source the gate reads — removes the drift surface entirely.

## The gating predicate

```
visible(section)  ==  required_capability(section) ∈ me.capabilities
enabled(button)   ==  required_capability(action)  ∈ me.capabilities
```

- **Two layers.** *Section-gating* hides whole sidebar items; *action-gating* disables individual buttons inside a visible section (a moderator may see a task but not the faucet button).
- **Default-deny.** If a capability is absent, the element is hidden/disabled. There is no "show by default."
- **Today, founder = all.** Every capability resolves true for an operator (R1's shim returns the full set), so the solo founder sees everything now. When the role model lands (R4), `capabilities_for` re-sources and the *same* predicates start hiding elements — **zero UI change** (the predicate and the capability names are unchanged).

## Action-gating — the shared contract (`ACTION_CAPABILITY`)

This is the single source both sides name. The button is enabled iff the capability is present; the backend endpoint guards on the same capability.

| Action (button) | Built endpoint | Required capability | `ACTION_CAPABILITY` key |
|---|---|---|---|
| Verify / Reject proof | `POST /tasks/{id}/jumps/{jid}/verdict` | `verify_proof` | `verdict.rule_jump` |
| Extract attributes | `POST /verification/{user_id}/verify\|reject` | `extract_attribute` | `verification.verify_user` |
| Release payment | `POST /tasks/{id}/jumps/{jid}/release` | `release_payment` | `verdict.release_jump` |
| Resolve clarifier draft | `POST` (clarifier resolution) | `resolve_clarifier_draft` | `clarifier_drafts.resolve` |
| Add funds (faucet) | `POST /wallet/faucet` | `add_funds` | `wallet.faucet` |

*(Forward — slot in as one row each when their action is built, no model change: Resolve dispute → `resolve_dispute`; Invite staff → `invite_staff`. These are not in the capability vocabulary yet because their action is not built — keeping the vocabulary honest, see `finding.md` Reasoning.)*

## Section-gating — the sidebar map

The sidebar is grouped by the roles diamond (R9); each section gates on a capability. (Section→capability lives in the frontend, since sections are a UI concept; the capability *names* are R1's vocabulary.)

| Sidebar section | Required capability (today) |
|---|---|
| Board (Home) | `view_dashboard` |
| Inbox (the shell) | `view_dashboard` |
| → Verdicts lane | `verify_proof` |
| → Extractions lane | `extract_attribute` |
| → Releases lane | `release_payment` |
| Users · Tasks | `view_dashboard` |
| Money / Treasury | `add_funds` |
| Staff & Roles | `invite_staff` *(forward)* |

`view_dashboard` is the baseline staff capability — holding it means "may open the console and see the read-only surfaces." The lanes inside the Inbox gate on their action capability, so a moderator's Inbox shows only the lanes they can act on.

## The anti-drift guarantee, made executable

`ACTION_CAPABILITY` (in `services.capabilities`) + the `Capability` vocabulary are pinned by `test_capability_gating.py`:

- every value in `ACTION_CAPABILITY` is a real `Capability` (no typo / orphan name);
- `ACTION_CAPABILITY`'s capabilities **plus** the baseline `view_dashboard` **exhaust** the vocabulary — so no capability exists that nothing gates on (a dangling capability the UI would never render);
- the gating predicate holds against the real shim: an operator's set satisfies every action's capability (founder-all); a non-operator's set satisfies none (default-deny).

So if someone adds a `Capability` but forgets to gate any element on it — or renames an action's capability — CI fails. The contract the frontend builds against cannot silently rot.

## Scope — what this is and isn't

- **Is (R3):** the gating *model* — how the UI renders from capabilities + the shared action→capability contract both sides name.
- **Is not (R4, deferred):** the backend *enforcement* moving from the flat `OPERATOR_USER_IDS` inline gates to `require(<capability>)`, and `capabilities_for` re-sourcing from `User.role` + a registry. The model is built so that R4 is a source-swap, not a rewrite — the capability names here are exactly what R4 will enforce.
