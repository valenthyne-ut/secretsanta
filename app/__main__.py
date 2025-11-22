from discord import Intents, Interaction, Member, app_commands
from app.client import SantaClient
from random import choice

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

@client.tree.command(
    description="Command to send Secret Santa messages to List members"
)
@app_commands.default_permissions(
    manage_guild=True
)
async def start_secret_santa(interaction: Interaction):
    list_size = len(client.unpaired_members)
    
    if list_size == 0:
        return await interaction.response.send_message(
            f":red_square: The List is empty! Add atleast four people to it.",
            ephemeral=True
        )

    if list_size < 4:
        return await interaction.response.send_message(
            f""":red_square: The List has too little people! Add atleast four people to it.\nCurrent amount is **{list_size}**.""",
            ephemeral=True
        )

    if list_size % 2 != 0:
        return await interaction.response.send_message(
            f""":red_square: Amount of people in The List must be even!\nCurrent amount is **{list_size}**.""",
            ephemeral=True
        )

    gifters = client.unpaired_members
    giftees = client.unpaired_members

    gifting_pairs: dict[str, str] = {}

    while len(gifting_pairs) < list_size:
        gifter = choice(gifters)
        giftee = choice(giftees)
        
        if gifter.display_name in gifting_pairs.keys() or giftee.display_name in gifting_pairs.values() or gifter == giftee: continue
        gifting_pairs[gifter.display_name] = giftee.display_name        

    return await interaction.response.send_message("wip", ephemeral=True)

if __name__ == "__main__":
    main()

