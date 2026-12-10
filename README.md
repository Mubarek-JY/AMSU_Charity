# Contact Bot

People message the bot, you receive a copy, and you reply to that copy to answer them.

## Run locally
1. Create a bot with @BotFather and get your numeric ID from @userinfobot.
2. `pip install -r requirements.txt`
3. Copy `.env.example` to `.env`, then fill in `BOT_TOKEN` and `OWNER_ID`.
4. `python main.py`
5. Press Start from your own account, then test with a second account.

Running locally uses polling and removes any webhook, so don't use the token of a bot that is already live.

## Deploy on Render
- Build command: `pip install -r requirements.txt`
- Start command: `python main.py`
- Environment: `BOT_TOKEN`, `OWNER_ID`, `WEBHOOK_SECRET` (a long random string of letters and digits)

The webhook URL is picked up from Render automatically.
