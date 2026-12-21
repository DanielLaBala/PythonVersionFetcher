import os
import discord
from dotenv import load_dotenv
from datetime import date
from models.date import Date

import repository as repository 

load_dotenv()
repository.load()

token = os.getenv("DISCORD_TOKEN")
debug_guilds = os.getenv("DEBUG_GUILD")

bot = discord.Bot()
# debug_guilds=[int(debug_guilds)] if debug_guilds else None

@bot.slash_command(
        description="Devuelve la información relacionada con la versión seleccionada de Genshin Impact.",
        integration_types={
            discord.IntegrationType.user_install
        }
    ) 
async def version(ctx: discord.ApplicationContext, numero: discord.Option(str, "Versión a la que consultar.")):  # type: ignore
    version_data = repository.get(numero)

    if version_data != None:
        hoy: Date = Date()
        hoy.from_date(date.today())

        fecha_lanzamiento: Date = version_data.fecha_lanzamiento
        dias_restantes_lanzamiento: int = hoy.dif(version_data.fecha_lanzamiento)
        fecha_directo: Date = version_data.fecha_directo
        dias_restantes_directo: int = hoy.dif(version_data.fecha_directo)

        mensaje_cambiante = "por lo que faltan"
        mensaje_cambiante2 = "por lo que faltan"

        if dias_restantes_lanzamiento < 0:
            mensaje_cambiante = "por lo que salió hace"
        if dias_restantes_directo < 0:
            mensaje_cambiante2 = "por lo que salió hace"

        await ctx.respond(f"# VERSIÓN {numero} \n- _Fecha de salida:_ **{fecha_lanzamiento}** {mensaje_cambiante} **{abs(dias_restantes_lanzamiento)}** dia/s. \n- _Fecha del directo:_ **{fecha_directo}** {mensaje_cambiante2} **{abs(dias_restantes_directo)}** dia/s.")
    else:
        await ctx.respond(f"No se han encontrado datos para la version {numero}", ephemeral=True)


@bot.event
async def on_ready():
    print("Bot encendido.")


bot.run(token)
