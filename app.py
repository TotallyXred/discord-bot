import discord
from discord.ext import commands
import os, random
import requests

intents = discord.Intents.default()
intents.message_content = True


bot = commands.Bot(command_prefix=".", intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')
    
def get_duck_img():
    url = "https://random-d.uk/api/random"
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.command('dog')
async def duck(ctx):
    '''duck komutunu cagirinca programdaki url fonksiyonunu çağırır'''''
    image_url = get_duck_img()
    await ctx.send(image_url)
    
bot.run('Your token')
