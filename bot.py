import asyncio
import discord
from discord.ext import commands
import os
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

GUIAS_ITENS = {
    "papel": {
        "reciclar": (
            "Mantenha as folhas secas, limpas e sem restos de comida ou"
            " gordura. Não amasse demais se puder apenas dobrar ou empilhar."
        ),
        "descartar": (
            "Papéis engordurados (como caixa de pizza suja), guardanapos"
            " usados ou papel higiênico não são recicláveis — descarte no lixo"
            " comum."
        ),
    },
    "papelão": {
        "reciclar": (
            "Desmonte e dobre as caixas para ocupar menos espaço, retire fitas"
            " adesivas grandes e mantenha o material seco."
        ),
        "descartar": (
            "Leve até a coleta seletiva ou ecoponto. Se estiver molhado ou"
            " sujo de gordura/óleo, coloque no lixo comum."
        ),
    },
    "papelao": {
        "reciclar": (
            "Desmonte e dobre as caixas para ocupar menos espaço, retire fitas"
            " adesivas grandes e mantenha o material seco."
        ),
        "descartar": (
            "Leve até a coleta seletiva ou ecoponto. Se estiver molhado ou"
            " sujo de gordura/óleo, coloque no lixo comum."
        ),
    },
    "vidro": {
        "reciclar": (
            "Lave potes e garrafas por dentro para tirar resíduos e retire"
            " tampas de metal ou plástico."
        ),
        "descartar": (
            "Se o vidro estiver quebrado, embrulhe os cacos em jornal grosso ou"
            " coloque dentro de uma caixa de papelão/garrafa PET cortada e"
            " escreva 'CUIDADO: VIDRO' por fora."
        ),
    },
    "orgânico": {
        "reciclar": (
            "Restos de frutas, verduras, cascas de ovo e borra de café podem"
            " virar adubo por meio de compostagem doméstica ou comunitária."
        ),
        "descartar": (
            "Coloque em sacos bem fechados para a coleta comum da prefeitura,"
            " separado dos recicláveis secos (papel, plástico, vidro e metal)."
        ),
    },
    "organico": {
        "reciclar": (
            "Restos de frutas, verduras, cascas de ovo e borra de café podem"
            " virar adubo por meio de compostagem doméstica ou comunitária."
        ),
        "descartar": (
            "Coloque em sacos bem fechados para a coleta comum da prefeitura,"
            " separado dos recicláveis secos (papel, plástico, vidro e metal)."
        ),
    },
    "radioativo": {
        "reciclar": (
            "⚠️ Lixo radioativo NÃO pode ser reciclado de forma comum nem"
            " misturado a outros resíduos."
        ),
        "descartar": (
            "🚨 Nunca jogue no lixo comum ou na pia! Materiais radioativos"
            " têm coleta controlada por órgãos nucleares responsáveis"
            " (como a CNEN no Brasil). Mantenha distância e acione o órgão"
            " responsável ou a Defesa Civil."
        ),
    },
}

GUIA_PADRAO = {
    "reciclar": (
        "Separe o material limpo e seco do lixo orgânico para enviar à coleta"
        " seletiva ou cooperativa."
    ),
    "descartar": (
        "Verifique se é lixo comum ou resíduo especial antes de jogar fora."
    ),
}

@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Olá! eu sou um bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def add(ctx, left: int, right: int):
    """Adds two numbers together."""
    await ctx.send(left + right)

img_name = random.choice(os.listdir('images'))

@bot.command()
async def meme(ctx):
    img_name = random.choice(os.listdir('images'))
    with open(f'images/{img_name}', 'rb') as f:
        #Vamos armazenar o arquivo convertido da biblioteca do Discord nesta variável!
        picture = discord.File(f)
    # Podemos então enviar esse arquivo como um parâmetro
    await ctx.send(file=picture)

@bot.command()
async def animal(ctx):
    # Sorteia uma imagem da nova pasta 'animais'
    img_name = random.choice(os.listdir('animais'))
    with open(f'animais/{img_name}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def coleta(ctx):
  """Pergunta se quer descartar/reciclar, o que a pessoa tem e dá dicas."""

  def mesma_pessoa(msg):
    return msg.author == ctx.author and msg.channel == ctx.channel

  try:
    # 1. Pergunta se quer descartar ou reciclar
    await ctx.send("♻️ Você quer **descartar** ou **reciclar**?")
    msg_acao = await bot.wait_for("message", check=mesma_pessoa, timeout=120.0)
    acao = msg_acao.content.strip().lower()

    # 2. Pergunta o que a pessoa tem
    await ctx.send(
        "📦 **O que você tem?** (Ex: papel, papelão, vidro, orgânico,"
        " radioativo)"
    )
    msg_item = await bot.wait_for("message", check=mesma_pessoa, timeout=120.0)
    item = msg_item.content.strip()
    item_busca = item.lower()

    # 3. Busca as dicas correspondentes ('papelão' antes de 'papel')
    guia = GUIA_PADRAO
    for chave in [
        "papelão",
        "papelao",
        "papel",
        "vidro",
        "orgânico",
        "organico",
        "radioativo",
    ]:
      if chave in item_busca:
        guia = GUIAS_ITENS[chave]
        break

    if "reciclar" in acao:
      dica_escolhida = f"♻️ **Dica para reciclar {item}:** {guia['reciclar']}"
    elif "descartar" in acao:
      dica_escolhida = (
          f"🗑️ **Dica para descartar {item}:** {guia['descartar']}"
      )
    else:
      dica_escolhida = (
          f"♻️ **Como reciclar:** {guia['reciclar']}\n"
          f"🗑️ **Como descartar:** {guia['descartar']}"
      )

    await ctx.send(dica_escolhida)

  except (TimeoutError, asyncio.TimeoutError):
    await ctx.send("⏳ Tempo esgotado! Digite `$coleta` novamente quando quiser.")
  except Exception as e:
    await ctx.send(f"❌ Ocorreu um erro: `{e}`")

bot.run("MTU3MjM5NjYwNzcwNDQwODE1NA.GFv8oB.k87jGiiID7JpTf9KMKsa-aBpnrJCl3FvqEftbQ")