import discord
import L3_module
from discord.ext import commands
import random
import asyncio
# Zmienna intents przechowuje uprawnienia bota
intents = discord.Intents.default()
# Włączanie uprawnienia do czytania wiadomości
intents.message_content = True
# Tworzenie bota w zmiennej client i przekazanie mu uprawnień
bot = commands.Bot(command_prefix='$', intents=intents)


@bot.event
async def on_ready():
    print(f'Zalogowaliśmy się jako {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send("Hello")

@bot.command()
async def bye(ctx):
    await ctx.send("\U0001f642")

@bot.command()
async def spamx(ctx):
    for i in range(10):
        await ctx.send('Xavieeeeeer')

@bot.command()
async def coin(ctx):
    await ctx.send(L3_module.flip_coin())

@bot.command()
async def pas(ctx,length):
    await ctx.send(L3_module.gen_pass(length))

@bot.command()
async def guess(ctx):
    await ctx.send('Guess a number between 1 and 10.')

    def is_correct(m):
        return m.author == ctx.author and m.content.isdigit()

    answer = random.randint(1, 10)

    try:
        guess = await bot.wait_for('message', check=is_correct, timeout=5.0)
    except asyncio.TimeoutError:
        return await ctx.send(f'Sorry, you took too long it was {answer}.')

    if int(guess.content) == answer:
        await ctx.send('You are right!')
    else:
        await ctx.send(f'Oops. It is actually {answer}.')


bot.run("TOKEN TWOJEGO BOTA POWINIEN BYĆ TUTAJ!")
