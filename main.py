import discord
from discord.ext import tasks, commands
import datetime
import os

intents = discord.Intents.default()
intents.message_content = True
intents.messages = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Replace with your actual channel ID
CHANNEL_ID = int(os.getenv("DISCORD_CHANNEL_ID", "123456789012345678"))
last_message_time = {}

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    check_inactivity.start()

@bot.event
async def on_message(message):
    if message.channel.id == CHANNEL_ID and not message.author.bot:
        last_message_time[CHANNEL_ID] = datetime.datetime.utcnow()
    await bot.process_commands(message)

@tasks.loop(minutes=1)
async def check_inactivity():
    now = datetime.datetime.utcnow()
    last_time = last_message_time.get(CHANNEL_ID, now)
    if (now - last_time).total_seconds() > 14400:  # 4 hours
        channel = bot.get_channel(CHANNEL_ID)
        await channel.send("It's been quiet for 4 hours. Anyone around?")
        last_message_time[CHANNEL_ID] = now

# Run the bot using the token from environment variable
bot.run(os.getenv("DISCORD_BOT_TOKEN"))
