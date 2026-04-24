"""
cogs/events.py — 事件處理
歡迎新成員、訊息關鍵字反應
"""
import discord
from discord.ext import commands


class Events(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member):
        channel = member.guild.system_channel
        if channel:
            await channel.send(
                f"歡迎 {member.mention} 加入 **{member.guild.name}**！🎉"
            )

    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):
        if message.author.bot:
            return

        if "早安" in message.content:
            await message.add_reaction("☀️")


async def setup(bot: commands.Bot):
    await bot.add_cog(Events(bot))
