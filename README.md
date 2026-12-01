# MultiBot (Telegram)

A multipurpose Telegram bot written in Python with [python-telegram-bot](https://python-telegram-bot.org/).

## Commands

| Command  | Description |
|----------|-------------|
| `/start` | Welcome message |
| `/help`  | List of commands |
| `/ping`  | Shows the bot's latency |
| `/about` | Info about the bot (name, version, author) |

## Installation

```bash
git clone https://github.com/sayohelloworld/MultiBot-Telegram
cd MultiBot-Telegram
pip install python-telegram-bot
```

## Configuration

1. Create a bot with [@BotFather](https://t.me/BotFather) on Telegram and get the token.
2. Put the token in `config.py` (or in an environment variable, depending on your setup).

⚠️ Never publish your token on GitHub.

## Running

```bash
python main.py
```

## Project structure

```
MultiBot-Telegram/
├── main.py
├── config.py
└── commands/
    ├── __init__.py   # register_commands()
    ├── start.py
    ├── help.py
    ├── ping.py
    └── about.py
```

## Adding a command

1. Create `commands/my_command.py` with an `async def my_command(update, context)` function.
2. In `commands/__init__.py`: `from .my_command import my_command`
3. Add `app.add_handler(CommandHandler("my_command", my_command))` inside `register_commands`.

## Author

Developed by @sayohelloworld.