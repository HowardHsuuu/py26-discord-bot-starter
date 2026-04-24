"""
cogs/fun.py
/roll、/flip、/choose
"""
import random
import discord
from discord import app_commands
from discord.ext import commands


class Fun(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="roll", description="擲骰子")
    async def roll(
        self,
        interaction: discord.Interaction,
        sides: int = 6,
    ):
        if sides < 1:
            await interaction.response.send_message(
                "骰子至少要有 1 面", ephemeral=True
            )
            return
        result = random.randint(1, sides)
        await interaction.response.send_message(
            f"你擲出了 **{result}**（1~{sides}）"
        )

    @app_commands.command(name="flip", description="擲硬幣")
    async def flip(self, interaction: discord.Interaction):
        result = random.choice(["正面", "反面"])
        await interaction.response.send_message(f"結果：**{result}**")

    @app_commands.command(name="choose", description="幫你在選項中隨機挑一個")
    async def choose(
        self,
        interaction: discord.Interaction,
        options: str,
    ):
        choices = [x.strip() for x in options.split(",") if x.strip()]
        if len(choices) < 2:
            await interaction.response.send_message(
                "至少要給兩個選項，用逗號分隔喔", ephemeral=True
            )
            return

        pick = random.choice(choices)
        await interaction.response.send_message(
            f"我選：**{pick}**\n（從 {len(choices)} 個選項中）"
        )


async def setup(bot: commands.Bot):
    await bot.add_cog(Fun(bot))
