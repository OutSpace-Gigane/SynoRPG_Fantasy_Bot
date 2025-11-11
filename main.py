import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='Sy!', intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user.name} hi i'm not cinema o3o")

# Sy!HeySyno
@bot.command()
async def hey(ctx):
    await ctx.send("Hello i'm a Jester like lady or what every we call hehe.")

bot.run(token, log_handler=handler, log_level=logging.DEBUG)