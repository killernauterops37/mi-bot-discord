#Imports
#=======================================================================================================================
#=======================================================================================================================
import asyncio
import json
import os
import random

import discord
from discord import app_commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

#Variables
#=======================================================================================================================
#=======================================================================================================================
intents = discord.Intents.default()
intents.message_content = True
ROL_JUGADOR_ID = 1577415392085811321
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)
emojis_numeros = ["0️⃣", "1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣", "6️⃣", "7️⃣", "8️⃣", "9️⃣"]
#=======================================================================================================================
#=======================================================================================================================
try:
    with open("datos.json", "r") as archivo:
        contador = json.load(archivo)
except FileNotFoundError:
    contador = {}
#Def
#=======================================================================================================================
#=======================================================================================================================
def guardar_datos():
    with open("datos.json", "w") as archivo:
        json.dump(contador, archivo)
#=======================================================================================================================
#=======================================================================================================================
# Rama de @client.event
@client.event
async def on_ready():
    print("Bot conectado como", client.user)
    await tree.sync()
    print("Comandos / sincronizados")

@client.event
async def on_voice_state_update(member, before, after):
    rol = member.guild.get_role(ROL_JUGADOR_ID)
    if before.channel is None and after.channel is not None:
        nombre = member.name
        contador[nombre] = contador.get(nombre, 0) + 1
        await asyncio.to_thread(guardar_datos)
        await member.add_roles(rol)  
        canal = discord.utils.get(member.guild.text_channels, name="‼️-funas-‼️")
        await canal.send(nombre + " Entró a jugar 🎮( Van " + str(contador[nombre]) + " veces Ojito)")
    elif before.channel is not None and after.channel is None:
        await member.remove_roles(rol)  
        canal = discord.utils.get(member.guild.text_channels, name="‼️-funas-‼️")
        await canal.send(member.name + " 🏃 Salio del Canal el rata 💩🏃")
        print(member.name, "Salió del canal")

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if "gg" in message.content.lower():
        await message.add_reaction("🏆")
    if "jajaja" in message.content.lower() or "lol" in message.content.lower():
        await message.add_reaction("😂")
    if "buenos dias" in message.content.lower():
        await message.add_reaction("🌞")
    if "basura" in message.content.lower():
        await message.add_reaction("🗑️")
    if "mierda" in message.content.lower():
        await message.add_reaction("💩")
    if "solu" in message.content.lower() or "laucha" in message.content.lower():
        await message.add_reaction("🐭")
    if "cata" in message.content.lower():
        await message.add_reaction("🐱")
    if "kiltro" in message.content.lower():
        await message.add_reaction("🐶")
    if "kael" in message.content.lower():
        await message.add_reaction("☢️")
    if "chupame" in message.content.lower() or "cocos" in message.content.lower():
        await message.add_reaction("🍆")
        await message.add_reaction("💦")
        await message.add_reaction("😏")
        await message.add_reaction("🍌")
    cantidad = message.content.count("!")
    if cantidad > 0:
        await message.add_reaction(emojis_numeros[min(cantidad,9)])
    
#=======================================================================================================================
#=======================================================================================================================
# Rama de @tree.command
@tree.command(name="saludo", description="El bot saluda")
async def saludo(interaction: discord.Interaction):
    embed = discord.Embed(title="🤖🎉 Saludo 🎉🤖", description=f"🎉¡Hola {interaction.user.name}!🎉", color=discord.Color.blue())
    await interaction.response.send_message(embed=embed)
#=======================================================================================================================
#=======================================================================================================================
@tree.command(name="suma", description="Suma dos números 1️⃣➕1️⃣")
async def suma(interaction: discord.Interaction, numero1: int, numero2: int):
    embed = discord.Embed(title="‼️ Suma de números ‼️", description=f"Has solicitado sumar {numero1} y {numero2}.", color=discord.Color.blue())
    await interaction.response.send_message(embed=embed)

    resultado = numero1 + numero2
    embed2 = discord.Embed(title="‼️ Resultado ‼️", description=f"El resultado es: {resultado}", color=discord.Color.green())
    await interaction.followup.send(embed=embed2)
#=======================================================================================================================
#=======================================================================================================================
@tree.command(name="dado", description="🎲Juego Del dado🎲")
async def dado(interaction: discord.Interaction):
    embed = discord.Embed(title="🎲 Juego del Dado 🎲", description="¡Tira el dado y ve qué número sale!", color=discord.Color.blue())
    embed.set_footer(text="¡Buena suerte!")
    numero = random.randint(1,6)
    embed.add_field(name="Número obtenido", value=f"🎲 {numero} 🎲", inline=False)
    await interaction.response.send_message(embed=embed)
#=======================================================================================================================
#=======================================================================================================================
@tree.command(name="ranking", description="🏆Muestra quíen ha entrado más veces a jugar🏆")
async def ranking(interaction: discord.Interaction):
    embed = discord.Embed(title="🏆 Ranking de jugadores 🏆", description="¡Ve quién ha entrado más veces a jugar!", color=discord.Color.gold())
    embed.set_footer(text="¡Sigue jugando!")
    if not contador:
        embed.add_field(name="No hay datos", value=" 🤬 No hay datos de jugadores aún. 🥱💔", inline=False)
        await interaction.response.send_message(embed=embed)
        return
    ordenado = sorted(contador.items(), key=lambda x: x[1], reverse=True)
    texto = ""
    for posicion, (nombre, cantidad) in enumerate(ordenado[:3], start=1):
        texto = texto + str(posicion) + ".🏆 " + nombre + " - " + str(cantidad) + "veces\n"
    embed.add_field(name="Ranking", value=texto, inline=False)
    await interaction.response.send_message(embed=embed)
#=======================================================================================================================
#=======================================================================================================================
@tree.command(name="perfil", description="Muestra cuántas veces ha entrado a jugar 🏆")
async def perfil(interaction: discord.Interaction, miembro: discord.Member = None):
    if miembro is None:
        miembro = interaction.user
    nombre = miembro.name
    veces = contador.get(nombre, 0)
    embed = discord.Embed(title="👤 Perfil del jugador 👤", description=f" {nombre} ha entrado a jugar {veces} veces 🏆.", color=discord.Color.green())
    embed.set_thumbnail(url=miembro.display_avatar.url)
    embed.add_field(name="Número de veces", value=f"🏆 {veces} veces 🏆", inline=False)
    embed.set_footer(text="¡Sigue jugando!")
    await interaction.response.send_message(embed=embed)
#=======================================================================================================================
#=======================================================================================================================
if not TOKEN:
    raise RuntimeError("Configura DISCORD_TOKEN en el archivo .env")

client.run(TOKEN)
#=======================================================================================================================
#======================================================================================================================
