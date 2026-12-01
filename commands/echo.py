from telegram import Update
from telegram.ext import ContextTypes
from config import *

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_mess = " ".join(context.args)

    if not user_mess:
        await update.message.reply_text("Put some text after the command")
        return

    await update.message.reply_text(user_mess)