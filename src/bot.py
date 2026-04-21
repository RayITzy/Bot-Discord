import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
import asyncio
from keep_alive import keep_alive

load_dotenv()

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

# Mantener vivo
keep_alive()

# Actividad fake para evitar sleep
async def keep_active():
    await bot.wait_until_ready()
    while not bot.is_closed():
        print("Sigo vivo")
        await asyncio.sleep(300)

@bot.event
async def setup_hook():
    bot.loop.create_task(keep_active())

# ****************************** Eventos del Bot ******************************
@bot.event
async def on_ready():
    print(f"Bot listo como {bot.user}")

# Bienvenida
@bot.event
async def on_member_join(member):
    channel = member.guild.system_channel
    if channel:
        await channel.send(f"Bienvenido {member.mention} 🎉")

# ****************************** Comandos *************************************
# ping
@bot.command()
async def ping(ctx):
    await ctx.send("pong 🏓")

# crear evento
@bot.command()
async def event(ctx, *, nombre):
    mensaje = await ctx.send(f"🗓️ **Evento:** {nombre}\n\nReacciona:\n👍 = Participo\n👎 = No participo")

    await mensaje.add_reaction("👍")
    await mensaje.add_reaction("👎")

# limpiar mensajes (admin)
@bot.command()
@commands.has_permissions(manage_messages=True)
async def clear(ctx, cantidad: int):
    await ctx.channel.purge(limit=cantidad + 1)
    await ctx.send(f"{cantidad} mensajes eliminados", delete_after=5)

# help
@bot.command()
async def help(ctx):
    message = (
            "Comandos:\n"
            "1. ping: Verificar actividad.\n"
            "2. event [Mensaje]: Programar evento.\n"
            "3. clear [Cantidad]: Limpiar mensajes (admin).\n"
            )
    await ctx.send(message)

# 7ds codes
@bot.command()
async def codes(ctx):
    message = (
            "Códigos del juegos:\n"
            "WELCOMEORIGIN\n"
            "ORIGINX\n"
            "ORIGINDISCORD\n"
            "ORIGINSTEAM\n"
            )
    await ctx.send(message)

bot.run(TOKEN)
