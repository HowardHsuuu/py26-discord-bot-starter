"""
cogs/ai.py — AI 指令
/ask：用 Gemini API 回答問題
"""
import os
import discord
from discord import app_commands
from discord.ext import commands
from google import genai


class AI(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.model = "gemini-2.5-flash-lite"

    @app_commands.command(name="ask", description="問 AI 問題")
    async def ask(
        self,
        interaction: discord.Interaction,
        question: str,
    ):
        await interaction.response.defer()

        try:
            response = await self.client.aio.models.generate_content(
                model=self.model,
                contents=question,
            )
            answer = response.text

            if len(answer) > 2000:
                answer = answer[:1950] + "\n\n... (內容太長，已截斷)"

            await interaction.followup.send(answer)

        except Exception as e:
            await interaction.followup.send(f"AI 出了點問題：{e}")


async def setup(bot: commands.Bot):
    await bot.add_cog(AI(bot))
