from discord import Intents
from app.client import SantaClient

from app.config import token

def main() -> None:
    client = SantaClient(intents=Intents.default())
    client.run(token)

if __name__ == "__main__":
    main()