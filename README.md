# Jeremy-Bot

A small starter Discord bot written in Python with `discord.py`. It includes two slash commands: `/hello` and `/ping`.

## Setup

1. Create an application and bot in the [Discord Developer Portal](https://discord.com/developers/applications).
2. In **OAuth2 → URL Generator**, select the `bot` and `applications.commands` scopes, then invite the bot to your server. It only needs permission to view channels and send messages for this example.
3. Install Python 3.10 or newer, then install the dependency:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Set the bot token as the `DISCORD_TOKEN` environment variable. Do not commit your real token.

   macOS/Linux:

   ```bash
   export DISCORD_TOKEN="your-bot-token"
   python bot.py
   ```

   Windows PowerShell:

   ```powershell
   $env:DISCORD_TOKEN = "your-bot-token"
   python bot.py
   ```

After the bot starts, use `/hello` or `/ping` in a server where it has been invited. Global slash-command registration can take a little while to appear. If a token is ever exposed, reset it in the Developer Portal immediately.
