"""
starter bot — 基礎架構
把指令分到不同 cog 檔案，以後加新功能只要開新 cog 就好，不用動到這份
"""
import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))

# ===== bot 設定 =====
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)
MY_GUILD = discord.Object(id=GUILD_ID)


# ===== 要載入哪些 cog =====
INITIAL_EXTENSIONS = [
    "cogs.general",
    "cogs.fun",
    "cogs.ai",
    "cogs.events",
]


# ===== setup_hook：bot 啟動前的準備工作 =====
@bot.event
async def setup_hook():
    for ext in INITIAL_EXTENSIONS:
        try:
            await bot.load_extension(ext)
            print(f"Loaded {ext}")
        except Exception as e:
            print(f"Failed to load {ext}: {e}")

    bot.tree.copy_global_to(guild=MY_GUILD)
    # 把全域 tree 的指令複製一份到指定 guild 的 tree。
    # 因為 cog 裡用的是 @app_commands.command()（沒指定 guild），
    # 預設只會註冊到全域 tree；下面的 sync(guild=...) 才會有東西同步。
    # 開發階段用 guild sync 才能秒生效（global sync 要等一段時間）。
    
    synced = await bot.tree.sync(guild=MY_GUILD) # 把所有 cog 裡的 slash commands 同步到測試伺服器
    print(f"Synced {len(synced)} commands to guild {MY_GUILD.id}")


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    print(f"   Serving {len(bot.guilds)} server(s)")


if __name__ == "__main__":
    bot.run(TOKEN)
