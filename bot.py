import logging
import os

import discord
from discord import app_commands
from discord.ext import commands


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("jeremy_bot")


class JeremyBot(commands.Bot):
    def __init__(self) -> None:
        super().__init__(command_prefix="!", intents=discord.Intents.default())

    async def setup_hook(self) -> None:
        # Register application (slash) commands with Discord.
        synced = await self.tree.sync()
        logger.info("Synced %d application command(s)", len(synced))


bot = JeremyBot()


@bot.event
async def on_ready() -> None:
    if bot.user is not None:
        logger.info("Logged in as %s (ID: %s)", bot.user, bot.user.id)


@bot.tree.command(name="hello", description="Say hello to Jeremy-Bot.")
async def hello(interaction: discord.Interaction) -> None:
    await interaction.response.send_message(f"Hello, {interaction.user.mention}!")


@bot.tree.command(name="ping", description="Check whether Jeremy-Bot is responding.")
async def ping(interaction: discord.Interaction) -> None:
    latency_ms = round(bot.latency * 1000)
    await interaction.response.send_message(f"Pong! Latency: {latency_ms} ms")


def main() -> None:
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise RuntimeError(
            "DISCORD_TOKEN is not set. Add your bot token to the environment before starting."
        )

    bot.run(token)


if __name__ == "__main__":
    main()
