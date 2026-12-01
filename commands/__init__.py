from telegram.ext import CommandHandler

from .start import start
from .help import help_command
from .ping import ping
from .about import about
from .magic_8ball import Magic_8ball

def register_commands(app):
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("ping", ping))
    app.add_handler(CommandHandler("about", about))
    app.add_handler(CommandHandler("8ball", Magic_8ball))