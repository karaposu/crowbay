# Crowdjump — Points Pilot Runbook (M1)

Bring up the whole loop on **points** (zero real money) and run a task end-to-end:
Launcher funds → Jumper records + submits → Operator rules → points settle.

The money math is already proven (`src/scripts/dogfood_money_loop.py`). This
runbook proves the **live human seams** — the bot file-flow, the operator console,
notifications — which unit tests can't.

---

## 0. One-time setup

1. **Get a bot token** from [@BotFather](https://t.me/BotFather), then in `.env` uncomment + set:
   ```
   BOT_TOKEN=123456789:AA-your-telegram-bot-token-here
   ```
2. **DB + admin:**
   ```bash
   make migrate        # alembic upgrade head
   make seed-admin     # creates admin@crowdjump.com (operator, user id 6)
   make seed           # optional — verification reference data (only if tasks use filters)
   ```

The money/upload flags are already set in `.env`:
`SETTLEMENT_BACKEND=points` · `OPERATOR_USER_IDS=[6]` · `PROOF_UPLOAD_ENABLED=True`
· `TG_FILE_LIMIT_MB=20` (native cap) · `COMMISSION_RATE=0`.

---

## 1. Bring it up — three processes (three terminals)

```bash
# 1) backend API  ->  http://localhost:8000
make run

# 2) the Telegram bot  (native mode: uses the cloud Bot API; NO gateway, NO bot-logout)
make bot

# 3) the operator dashboard  ->  http://localhost:5174   (CORS-allowed; talks to :8000)
cd fe-admin && python3 -m http.server 5174
```

Open **http://localhost:5174** and log in as `admin@crowdjump.com` (password = `ADMIN_PASSWORD` in `.env`).

---

## 2. Dogfood first (recommended — be all three roles yourself)

Catches the live seams before inviting anyone. One pass:

1. **Operator** (dashboard → **Money / Treasury**): grant yourself points — enter your own user id (find it in the **Users** pane) + an amount (e.g. 100).
2. **Launcher** (Telegram bot): `/start` → create a task (a small `you_earn`, 1 jumper).
3. **Jumper** (Telegram bot, same or second account): browse → **jump** → record a **short** screen-recording (≤20MB, ~30–60s, 720p) → **submit** it.
4. **Operator** (dashboard → **Inbox**): the verdict queue shows the jump → click it → watch the recording → **Approve** (pays the Jumper) or **Reject** (refunds the Launcher). Each ruling asks you to confirm (it settles immediately).
5. **Verify** the money moved: the Users pane (balances) or the member's `/balance` in the bot.

## 3. Invited pilot

Repeat with a few real invited people (distinct Launcher + Jumper), so you exercise
two real users, cross-notifications, and the operator as a genuine third party.
The demand signal here is preliminary (friendly users ≠ market) — but it proves the loop.

---

## Notes / gotchas

- **Recording size:** native mode is capped at **20MB** (Telegram's `getFile` limit). The
  bot rejects larger files up front with a friendly message. If your tasks need long
  or HD recordings, that's the trigger to boot the self-hosted gateway (a later graduation).
- **No gateway, no `bot-logout`:** native mode uses Telegram's cloud Bot API directly.
  Only run `make bot-logout` if you later switch to the self-hosted gateway.
- **Operator allow-list:** `OPERATOR_USER_IDS=[6]` is `admin@crowdjump.com`. If your
  operator is a different account, set its user id there and restart the backend.
- **No recording on a jump?** The verdict console still lets you rule it ("rule on the
  criterion") — handled, never a broken player.
- **Resetting:** to start clean, stop the processes and delete the dev DB
  (`src/db/data/crowdjump.db`), then re-run step 0.
