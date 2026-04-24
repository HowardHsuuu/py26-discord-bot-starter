"""
cogs/general.py — 基本指令
/ping、/hello、/userinfo
"""
import discord
from discord import app_commands
from discord.ext import commands


class General(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="ping", description="測試 bot 還活著")
    async def ping(self, interaction: discord.Interaction):
        latency_ms = round(self.bot.latency * 1000)
        await interaction.response.send_message(f"Pong！延遲 {latency_ms}ms")

    @app_commands.command(name="hello", description="跟你打招呼")
    async def hello(
        self,
        interaction: discord.Interaction,
        name: str = None,
    ):
        name = name or interaction.user.display_name
        await interaction.response.send_message(f"Hi, {name}!")

    @app_commands.command(name="userinfo", description="查看使用者資訊")
    async def userinfo(
        self,
        interaction: discord.Interaction,
        user: discord.Member = None,
    ):
        user = user or interaction.user

        embed = discord.Embed(
            title=f"{user.display_name} 的資訊",
            color=discord.Color.blurple(),
        )
        embed.set_thumbnail(url=user.display_avatar.url)
        embed.add_field(name="帳號", value=f"{user.name}", inline=True)
        embed.add_field(name="ID", value=f"`{user.id}`", inline=True)
        embed.add_field(
            name="加入伺服器",
            value=user.joined_at.strftime("%Y-%m-%d") if user.joined_at else "不明",
            inline=False,
        )

        await interaction.response.send_message(embed=embed)


# 每個 cog 檔案都要有 setup() 讓 bot.load_extension() 呼叫
async def setup(bot: commands.Bot):
    await bot.add_cog(General(bot))
