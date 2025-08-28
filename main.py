import os
import discord
from discord.ext import commands, tasks
import aiohttp
from datetime import datetime
from typing import List, Dict, Any

TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = int(os.getenv("DISCORD_CHANNEL_ID", "11872103440918897140"))

URL = "https://raw.githubusercontent.com/agenda-tech-brasil/agenda-tech-brasil/main/src/db/database.json"

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

MESES = {
    "janeiro": 1, "fevereiro": 2, "março": 3, "abril": 4,
    "maio": 5, "junho": 6, "julho": 7, "agosto": 8,
    "setembro": 9, "outubro": 10, "novembro": 11, "dezembro": 12,
}

posted_events = set()
session: aiohttp.ClientSession = None

async def fetch_events() -> List[Dict[str, Any]]:
    global session
    if session is None or session.closed:
        session = aiohttp.ClientSession()

    try:
        async with session.get(URL) as resp:
            data = await resp.json(content_type=None)
    except Exception as e:
        print(f"❌ Erro ao buscar eventos: {e}")
        return []

    events = []
    today = datetime.today().date()

    for ano in data.get("eventos", []):
        for mes in ano.get("meses", []):
            mes_num = MESES.get(mes["mes"].lower())
            if not mes_num:
                continue

            for ev in mes.get("eventos", []):
                try:
                    dias = sorted(int(d) for d in ev["data"])
                    start_date = datetime(int(ano["ano"]), mes_num, dias[0]).date()
                    end_date = datetime(int(ano["ano"]), mes_num, dias[-1]).date()

                    if end_date >= today:
                        events.append({
                            "nome": ev["nome"],
                            "start": start_date,
                            "end": end_date,
                            "url": ev["url"],
                            "cidade": ev.get("cidade", ""),
                            "uf": ev.get("uf", ""),
                            "tipo": ev.get("tipo", "")
                        })
                except Exception as e:
                    print(f"⚠️ Erro processando evento {ev.get('nome', '?')}: {e}")

    return sorted(events, key=lambda e: e["start"])


def format_event_embed(ev: Dict[str, Any], highlight: bool = False) -> discord.Embed:
    local = f"{ev['cidade']}/{ev['uf']}" if ev["cidade"] else "Online"

    if ev["start"] == ev["end"]:
        data_str = ev["start"].strftime("%d/%m/%Y")
    else:
        data_str = f"{ev['start'].strftime('%d/%m/%Y')} – {ev['end'].strftime('%d/%m/%Y')}"

    embed = discord.Embed(
        title=ev["nome"],
        url=ev["url"],
        description=f"📅 **{data_str}**\n📍 {local}",
        color=discord.Color.green() if highlight else discord.Color.blue()
    )
    footer = "🚀 Evento começando hoje! | Agenda Tech Brasil 🇧🇷" if highlight else "Agenda Tech Brasil 🇧🇷"
    embed.set_footer(text=footer)
    return embed

@bot.command()
async def eventos(ctx, quantidade: int = 5):
    """Lista os próximos eventos."""
    events = await fetch_events()
    if not events:
        await ctx.send("⚠️ Nenhum evento futuro encontrado.")
        return

    for ev in events[:quantidade]:
        await ctx.send(embed=format_event_embed(ev))

@tasks.loop(minutes=60)
async def check_events():
    channel = bot.get_channel(CHANNEL_ID)
    if not channel:
        print(f"❌ Canal {CHANNEL_ID} não encontrado.")
        return

    events = await fetch_events()
    hoje = datetime.now().date()

    for ev in events:
        if ev["start"] == hoje and ev["nome"] not in posted_events:
            await channel.send(embed=format_event_embed(ev, highlight=True))
            posted_events.add(ev["nome"])

@bot.event
async def on_ready():
    print(f"🤖 Bot conectado como {bot.user}")
    check_events.start()


@bot.event
async def on_close():
    global session
    if session and not session.closed:
        await session.close()

if TOKEN:
    bot.run(TOKEN)
else:
    print("❌ Defina a variável de ambiente DISCORD_TOKEN.")
