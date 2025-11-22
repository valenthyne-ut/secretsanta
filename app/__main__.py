from discord import Intents, Interaction, Member, app_commands
from app.client import SantaClient

from app.config import token, working_guild

client = SantaClient(
    intents=Intents.default(), 
    working_guild=working_guild
)

def main() -> None:
    client.run(token)
    
@client.tree.command(
    description="Command to add members to The List."
)
@app_commands.describe(
    member="The member you want to add to The List."
)
@app_commands.default_permissions(
    manage_guild=True
)
async def add_member(interaction: Interaction, member: Member):
    if member not in client.unpaired_members:
        client.unpaired_members.append(member)
        await interaction.response.send_message(
            f":green_circle: Added *{member.display_name}* to The List!", 
            ephemeral=True
        )
    else:
        await interaction.response.send_message(
            f":red_square: *{member.display_name}* is already on The List!", 
            ephemeral=True
        )

    # print(f"Secret santa unpaired list size: {len(client.unpaired_members)}")

if __name__ == "__main__":
    main()
