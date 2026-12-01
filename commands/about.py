from telegram import Update
from telegram.ext import ContextTypes

from config import VERSIONS, BOT_NAME, AUTHOR

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"{BOT_NAME}, un bot Telegram multifonction.\n"
        "Tape la commande /help pour avoir la liste des commandes du bot.\n"
        f"Version {VERSIONS}\n"
        f"Développé par {AUTHOR} sur Github."
    )