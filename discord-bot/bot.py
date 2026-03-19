import discord
import requests
import os

TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = int(os.getenv("DISCORD_CHANNEL_ID"))

client = discord.Client(intents=discord.Intents.default())

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")
    channel = client.get_channel(CHANNEL_ID)
    response = requests.get("http://localhost:8000/workflow/summarize").json()
    await channel.send(f"Good morning! Here are your tasks:\n{response['summary']}")

client.run(TOKEN)

