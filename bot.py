import discord
from discord.ext import commands
import os
import asyncio

# ====== CONFIG ======
TOKEN = os.getenv("TOKEN")  # Railway env variable
PREFIX = "!"
SS_CHANNEL_ID = 1473050690359398460  # 👈 Apna Screenshot Channel ID dalo
ROLE_ID = 1377211761496948797  # 👈 Apna Role ID dalo
YOUTUBE_LINK = "https://youtube.com/@SaraikiPlays-s"
# ====================

intents = discord.Intents.all()
bot = commands.Bot(command_prefix=PREFIX, intents=intents)

# ================= BOT READY =================

@bot.event
async def on_ready():
    activity = discord.Streaming(
        name="SaraikiPlays-s",
        url="https://www.youtube.com/watch?v=2EPutYKTIB8&t=11s"
    )
    await bot.change_presence(status=discord.Status.streaming, activity=activity)
    print(f"Logged in as {bot.user}")

# ================= ERROR HANDLER =================

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        return
    embed = discord.Embed(
        title="⚠️ Error",
        description="Something went wrong!",
        color=discord.Color.red()
    )
    await ctx.send(embed=embed)

# ================= TEST COMMAND =================

@bot.command()
async def test(ctx):
    embed = discord.Embed(
        title="✅ SP SS Bot Working!",
        description="Bot is running perfectly.",
        color=discord.Color.green()
    )
    embed.set_footer(text="SP SS Bot")
    await ctx.send(embed=embed)

# ================= SCREENSHOT SYSTEM =================

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if message.channel.id == SS_CHANNEL_ID:

        # If message contains attachment (image)
        if message.attachments:
            role = message.guild.get_role(ROLE_ID)

            if role in message.author.roles:
                return

            try:
                await message.author.add_roles(role)

                embed = discord.Embed(
                    title="🎉 Thanks For Subscribe!",
                    description=f"You Got {role.mention} Role in Server.",
                    color=discord.Color.blue()
                )
                embed.set_thumbnail(url=message.guild.icon.url if message.guild.icon else None)
                embed.set_footer(text="Enjoy Your Special Role 💖")

                await message.channel.send(content=message.author.mention, embed=embed)

            except Exception as e:
                print(e)

        else:
            try:
                await message.delete()

                embed = discord.Embed(
                    title="📢 Subscribe Required!",
                    description=f"""
Subscribe My YouTube Channel and Send ScreenShot!

🔗 {YOUTUBE_LINK}

You Got Special Role After Verification.
""",
                    color=discord.Color.orange()
                )
                embed.set_footer(text="Only Screenshot Allowed In This Channel")

                warn_msg = await message.channel.send(content=message.author.mention, embed=embed)
                await asyncio.sleep(10)
                await warn_msg.delete()

            except:
                pass

    await bot.process_commands(message)

# ================= RUN BOT =================

bot.run(TOKEN)