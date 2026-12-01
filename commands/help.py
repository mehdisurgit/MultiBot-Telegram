
import os
import importlib.util
from telegram import Update
from telegram.ext import ContextTypes

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMMANDS_DIR = os.path.join(PROJECT_DIR, "commands")


def get_commands():
    commands = {}

    for filename in os.listdir(COMMANDS_DIR):
        if not filename.endswith(".py") or filename.startswith("__"):
            continue

        module_name = filename[:-3]
        command = module_name.split("_", 1)[-1]

        module_path = os.path.join(COMMANDS_DIR, filename)
        spec = importlib.util.spec_from_file_location(module_name, module_path)

        if spec is None or spec.loader is None:
            continue

        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        functions = [
            name for name, obj in vars(module).items()
            if callable(obj)
            and getattr(obj, "__module__", None) == module.__name__
            and not name.startswith("_")
        ]

        description = f"Commande {command}"

        if functions:
            description = f"Commande {command}"

        commands[command] = description

    return commands


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    commands = get_commands()

    message = "MultiBot - Commands\n\n"

    for command, description in sorted(commands.items()):
        message += f"/{command} - {description}\n"

    await update.message.reply_text(message)
