import discord
from discord.ext import commands
import random
import os

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(
    command_prefix='?',
    description='Meu bot Eggmano',
    intents=intents
)

caracteres = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"


@bot.event
async def on_ready():
    print(f'Eggmano está online! Logado como {bot.user}')
    print('------')


@bot.command()
async def add(ctx, left: int, right: int):
    await ctx.send(left + right)


@bot.command()
async def choose(ctx, *choices: str):
    if not choices:
        await ctx.send('Dê algumas opções para eu escolher!')
        return
    await ctx.send(random.choice(choices))


@bot.command()
async def repeat(ctx, times: int, *, content='repetindo...'):
    if times < 1 or times > 5:
        await ctx.send('Escolha entre 1 e 5 repetições.')
        return

    for i in range(times):
        await ctx.send(content)


@bot.command()
async def joined(ctx, member: discord.Member):
    if member.joined_at:
        await ctx.send(
            f'{member.name} entrou em {discord.utils.format_dt(member.joined_at)}'
        )
    else:
        await ctx.send('Não consegui encontrar essa data.')


@bot.group()
async def cool(ctx):
    if ctx.invoked_subcommand is None:
        await ctx.send('Não sei se isso é legal!')


@cool.command(name='bot')
async def _bot(ctx):
    await ctx.send('Yes, the bot is cool!')


@bot.command()
async def senha(ctx, comprimento: int = 10):
    if comprimento < 1 or comprimento > 100:
        await ctx.send('Escolha um tamanho entre 1 e 100.')
        return

    senha = ''.join(
        random.choice(caracteres) for i in range(comprimento)
    )

    try:
        await ctx.author.send(f'Sua senha: `{senha}`')
        await ctx.send('Enviei sua senha por mensagem privada!')
    except discord.Forbidden:
        await ctx.send('Não consegui enviar mensagem privada. Verifique suas configurações.')


bot.run(os.environ["DISCORD_TOKEN"])



