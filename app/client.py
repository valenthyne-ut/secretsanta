from discord import Client

class SantaClient(Client):
    async def on_ready(self):
        if self.user:
            print(f"Logged in as {self.user.display_name}")