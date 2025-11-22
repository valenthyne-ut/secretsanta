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
    description="Command to test DM capabilities with List members"
)
@app_commands.default_permissions(
    manage_guild=True
)
async def test_dms(interaction: Interaction):
    await interaction.response.defer(ephemeral=True)

    list_size = len(client.unpaired_members)

    if list_size == 0:
        return await interaction.followup.send(
            content=f":red_square: The List is empty! Add atleast one person to it.",
            ephemeral=True
        )

    member_errors: list[str] = []

    for member in client.unpaired_members:
        try: await member.create_dm()
        except: member_errors.append(member.mention)

    member_errors_count = len(member_errors)

    if member_errors_count == 0:
        return await interaction.followup.send(
            content=f":green_square: Successfully opened a DM with everyone on The List! You should have no issues.",
            ephemeral=True
        )
    else:
        return await interaction.followup.send(
            content="\n".join([
                f":red_square: Couldn't open a DM with the following people:",
                ", ".join(member_errors)
            ]),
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
            content=f":red_square: The List is empty! Add atleast four people to it.",
            ephemeral=True
        )

    if list_size < 4:
        return await interaction.response.send_message(
            content=f""":red_square: The List has too little people! Add atleast four people to it.\nCurrent amount is **{list_size}**."""
        )

    if list_size % 2 != 0:
        return await interaction.response.send_message(
            content=f""":red_square: Amount of people in The List must be even!\nCurrent amount is **{list_size}**.""",
        )

    gifters = client.unpaired_members
    giftees = client.unpaired_members

    gifting_pairs: dict[Member, Member] = {}

    while len(gifting_pairs) < list_size:
        gifter = choice(gifters)
        giftee = choice(giftees)
        
        if gifter in gifting_pairs.keys() or giftee in gifting_pairs.values() or gifter == giftee: continue
        gifting_pairs[gifter] = giftee        

    await interaction.response.defer(ephemeral=True)

    for gifter in gifting_pairs.keys():
        try: await gifter.create_dm()
        except:
            return await interaction.followup.send(
                content=":red_square: Messages will not be sent. Failed to open a DM with atleast one gifter.",
                ephemeral=True
            )

    for gifter, giftee in gifting_pairs.items():
        await gifter.send("\n".join([
            "Hello! You're receiving this message because you voted **yes** on the Secret Santa poll.",
            "(Thank you for your generosity this holiday season!!)",
            "** **",
            "Now, you might be asking, what the hell is a Santa, and why is he Secret?",
            "Secret Santa is a Western Christmas tradition where people in a group are randomly assigned someone to give a gift to.",
            "(Each gifter should try their best to conceal who they'll be giving a gift to, as to not spoil the surprise.)",
            "** **",
            f"In this case, every person out of a total of **{len(giftees)}** will have somebody to give a gift to.",
            "(No one person will ever have more than one person giving them a gift!!)",
            "** **",
            f"This bot picked one individual out of **{len(giftees) - 1}** for you to send a gift to, and that individual is..",
            f"|| {giftee.mention} ||",
            "** **",
            "The limit is <t:1766620800:R>! Think of something and get it for them! Have a great time!!"
        ]))

    return await interaction.followup.send(
        content=":green_square: Messages have been sent!", 
        ephemeral=True
    )

if __name__ == "__main__":
    main()

