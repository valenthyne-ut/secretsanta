from discord import Intents, Interaction
from app.client import SantaClient

from app.config import token, working_guild

client = SantaClient(
    intents=Intents.default(), 
    working_guild=working_guild
)

def main() -> None:
    client.run(token)

@client.tree.command()
async def echo(interaction: Interaction):
    await interaction.response.send_message("Echo!")

if __name__ == "__main__":
    main()
