# Secret Santa

A simple discord bot written in Python using the discord.py library meant for a silly little event.

You add people who want to participate to the Secret Santa list using the `/add_member @member` command, check whether the bot can send messages to the list members via the `/test_dms` command, and then send everyone a message via the `/start_secret_santa` command!

This was a toy project and it made me realize maybe Python (with the `typing` module of course, weakly typed languages are still not my favorite to work with AT ALL) isn't so bad, plus `discord.py` seems to simplify a lot of the scaffolding tasks I tended to do using Typescript and `discord.js`, so maybe I'll use it from now on to do this kind of thing.

Licensed under MIT, please use however you'd like!

## Self-hosting (as of 24 of November of 2025)

(This section is not exhaustive, please do look up information to help you in case this relatively abstract step-by-step isn't enough..!)

You'll need to create a new application in [Discord's Developer dashboard](https://discord.com/developers/applications) (name and customize it however you'd like), open it, and do the following:

- Go to the **Installation** tab and turn off "User Install", under **Installation Contexts**.
- Under the same tab, set "Install Link" to *None*.
- Go to the **Bot** tab, scroll down until you see "Token", reset it, and copy it down somewhere safe. ***DO NOT SHARE THIS TOKEN WITH ANYBODY, BECAUSE IF SOMEONE GETS ACCESS TO IT, THAT MEANS THEY CAN WRITE THEIR OWN CODE AND RUN IT ON YOUR BOT!!***
- Go to the **OAuth2** tab, scroll down, and under **OAuth2 URL Generator**, **Scopes**, pick "bot", and "applications.commands". Scroll down further, and under **Bot Permissions**, pick the following:
  - "View Channels", "Send Messages", "Send Messages in Threads", "Read Message History" and "Use Slash Commands".
  - I believe these are the minimum required permissions for the bot to work in a Discord server. In case you know more about this stuff than I do and I'm wrong, open an issue explaining why and I'll correct this!
- Scroll down a bit more and open the "Generated URL" in your browser. This is the link to add the bot to your server!

After that, you'll need to download and install the latest version of Python for your operating system from [the Python website](https://www.python.org/downloads/).

Then, clone this repository (see the [Git docs](https://git-scm.com/book/en/v2/Getting-Started-Installing-Git) on how to install and use Git if you don't already have it):

```bash
git clone https://github.com/valenthyne-ut/secretsanta
```

Create a virtual environment and install dependencies:

```bash
cd secretsanta
python -m venv .venv
pip install -r requirements.txt
```

Open the `_config.py` text file inside the `app` folder, and replace the values accordingly:

- `token`: The token you got from the Discord Developers Dashboard earlier;
- `working_guild`: The ID of the server you invited your bot to. You can get it by turning on [Developer Mode](https://discord.com/developers/docs/activities/building-an-activity#step-0-enable-developer-mode) (follow Step 0 of the provided link), right-clicking said server, and pressing `Copy Server ID`.

Rename the file to just `config.py`, and run the following command inside the secret santa folder:

```bash
python -m app
```

If you did everything right, the bot should light up and you should be able to use the commands mentioned at the start! Have fun gifting!
