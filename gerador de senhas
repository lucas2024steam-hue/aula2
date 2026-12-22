intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(
    command_prefix='?',
    description='Meu bot do Discord',
    intents=intents
)

caracteres = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

@bot.event
async def on_ready():
    print(f'Logado como {bot.user}')
    print('------')

@bot.command()
async def add(ctx, left: int, right: int):
    await ctx.send(left + right)

@bot.command()
async def choose(ctx, *choices: str):
    await ctx.send(random.choice(choices))

@bot.command()
async def repeat(ctx, times: int, *, content='repeating...'):
    for i in range(times):
        await ctx.send(content)

@bot.command()
async def joined(ctx, member: discord.Member):
    await ctx.send(f'{member.name} entrou em {discord.utils.format_dt(member.joined_at)}')

@bot.group()
async def cool(ctx):
    if ctx.invoked_subcommand is None:
        await ctx.send(f'No, {ctx.subcommand_passed} is not cool')

@cool.command(name='bot')
async def _bot(ctx):
    await ctx.send('Yes, the bot is cool.')

@bot.command()
async def senha(ctx, comprimento: int = 10):
    if comprimento < 1 or comprimento > 100:
        await ctx.send('Escolha um tamanho entre 1 e 100.')
        return

    senha = ''.join(random.choice(caracteres) for i in range(comprimento))
    await ctx.send(f'Sua senha: `{senha}`')

@bot.command()
async def helpme(ctx):
    await ctx.send(
        '**Comandos disponíveis:**\n'
        '`?add 2 3` - Soma números.\n'
        '`?choose maçã banana` - Escolhe uma opção.\n'
        '`?repeat 3 oi` - Repete uma mensagem.\n'
        '`?joined @membro` - Mostra quando entrou.\n'
        '`?cool bot` - Verifica se o bot é legal.\n'
        '`?senha 10` - Gera uma senha.\n'
        '`?helpme` - Mostra esta ajuda.'
    )

bot.run(os.environ["DISCORD_TOKEN"])
