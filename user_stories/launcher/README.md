# Launcher user stories

Compact scenarios for a task poster ("Launcher"), each showing one operation.
They reflect the real flow: the launch wizard → the clarifier reviews the task
→ a **card** comes back (one of six shapes) → the Launcher approves/edits/cancels.

| # | Operation | Card shape |
|---|---|---|
| [1](1.md) | Launch a clean task | 🟢 green (one tap) |
| [2](2.md) | Launch a vague task | 🧠 clarify (proposals + questions) |
| [3](3.md) | Launch two jobs at once | ✂️ transform (split, pick one) |
| [4](4.md) | Login/credential task | 🚫 decline + repair |
| [5](5.md) | Impossible-to-verify task | 🚫 decline (alone) |
| [6](6.md) | Fake review | 🚫 policy decline |
| [7](7.md) | Paid public review | 🚫 gate + private-feedback repair |
| [8](8.md) | Mass-DM strangers (spam) | 🚫 policy decline |
| [9](9.md) | Political engagement | 🕓 held for human review |
| [10](10.md) | Real engagement (likes/follows) | 🟢 green + ⚠️ ToS disclosure |
| [11](11.md) | Target only Turkey | 🟢 (location filter) |
| [12](12.md) | Need English/German speakers | 🧠 clarify (suggests a filter) |
| [13](13.md) | Edit the task on the card | revise → re-render |
| [14](14.md) | Discard a draft | cancel / abandon |
| [15](15.md) | Double-tap safe | idempotency |
| [16](16.md) | Manage Jumpers after launch | approve / reject |

Behind the shapes: the **20 detections** (catalog) decide what fired; the
**ToS matrix v1** decides allow/gate/hold for platform-sensitive tasks. All
demoable today on the deterministic mock — no API key needed.
