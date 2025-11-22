from discord import Client, Intents, Member, Object
from discord.app_commands import CommandTree

class SantaClient(Client):
    def __init__(self, *, intents: Intents, working_guild: str):
        super().__init__(intents=intents)
        self.tree = CommandTree(self)
        self.working_guild = Object(working_guild)

        self.unpaired_members: list[Member] = []

    async def setup_hook(self):
        self.tree.copy_global_to(guild=self.working_guild)
        await self.tree.sync(guild=self.working_guild)

    async def on_ready(self):
        if self.user:
            print(f"Logged in as {self.user.display_name}")