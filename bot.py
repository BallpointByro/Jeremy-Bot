import logging
import os

import discord
import random as ra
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

# Set from the start
jeremyCode = int(input("JEREMY CODE > "))

codeArray = []

@bot.event
async def on_ready() -> None:
    if bot.user is not None:
        logger.info("Logged in as %s (ID: %s)", bot.user, bot.user.id)


@bot.tree.command(name="proclaim-love", description="Get love from Jeremy!")
async def hello(interaction: discord.Interaction) -> None:
    await interaction.response.send_message(f"I :heart: You, {interaction.user.mention}!")



@bot.tree.command(name="get-jeremy-lobby", description="Get the code Jeremy is currently in!")
async def getJeremyLobby(interaction: discord.Interaction) -> None:
    await interaction.response.send_message(f"Jeremy is at the code: `{jeremyCode}`")


@bot.tree.command(name="add-random-lobby", description="Add your lobby code into a random pool!")
async def addRandomLobby(interaction: discord.Interaction, lobby: str) -> None:
    for entry in codeArray:
        if lobby == entry:
            await interaction.response.send_message("Code already exists")
        else:
            await interaction.response.send_message(f"Added code `{lobby}` to the list!")
            codeArray.append(lobby)


@bot.tree.command(name="get-random-lobby", description="Get a random lobby code. Submissions from /add-random-lobby")
async def getRandomLobby(interaction: discord.Interaction):
    await interaction.response.send_message(f"Your **new** lobby: {ra.choice(codeArray)}")


def main() -> None:
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise RuntimeError(
            "DISCORD_TOKEN is not set. Add your bot token to the environment before starting."
        )

    bot.run(token)


if __name__ == "__main__":
    main()
