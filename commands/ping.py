import time
from telegram import Update
from telegram.ext import ContextTypes

async def ping(update: Update, context: ContextTypes.DEFAULT_TYPE):
    debut = time.perf_counter()
    msg = await update.message.reply_text("Pong!")
    ms = (time.perf_counter() - debut) * 1000
    await msg.edit_text(f"Pong! {ms:.0f} ms")