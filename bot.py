import discord
from discord.ext import commands

# ⚙️ Intents (important)
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# 🔒 Liste des utilisateurs protégés (mets leurs IDs ici)
PROTECTED_USERS = [
    1326627836844572703,  # remplace par un vrai ID
    1170331297000992801   # tu peux en ajouter autant que tu veux
]

@bot.event
async def on_ready():
    print(f"✅ Connecté en tant que {bot.user}")

@bot.event
async def on_message(message):
    # ignore les bots
    if message.author.bot:
        return

    # vérifie les mentions dans le message
    if message.mentions:
        for user in message.mentions:
            if user.id in PROTECTED_USERS:
                try:
                    await message.delete()
                    await message.channel.send(
                        f"❌ {message.author.mention}, tu n'as pas le droit de mentionner cette personne !",
                        delete_after=5
                    )
                except:
                    pass
                return

    await bot.process_commands(message)

# 🔑 Mets ton token ici
bot.run("MTQ5MzAyMjQ0Njc3NTk1OTYwMg.GIod3o.RodhomHsUTFm5kdKBhwpcFuNFPVBvAIV9iR24Y")