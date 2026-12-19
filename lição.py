
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print("Bot conectado!")

@bot.command()
async def ajuda(ctx):
    embed = discord.Embed(
        title="📚 Ajuda do Bot",
        description="Confira os comandos disponíveis:",
        color=discord.Color.blue()
    )

    embed.add_field(
        name="!ajuda",
        value="Mostra todos os comandos do bot.",
        inline=False
    )

    embed.add_field(
        name="!ping",
        value="Mostra a velocidade de resposta do bot.",
        inline=False
    )

    embed.add_field(
        name="!blog",
        value="Mostra uma mensagem sobre o blog.",
        inline=False
    )

    embed.set_footer(text="Obrigado por usar meu bot!")

    await ctx.send(embed=embed)

@bot.command()
async def ping(ctx):
    await ctx.send("🏓 Pong!")

@bot.command()
async def blog(ctx):
    await ctx.send("Bem-vindo ao meu blog!")

bot.run("seu_token_aqui")
