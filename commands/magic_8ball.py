import random
import time
from telegram import Update
from telegram.ext import ContextTypes
from config import AUTHOR, VERSIONS, BOT_NAME

answer = ["Yes", "No", "Probably", "Probably not", "I don't know", "Pay me to find out", "Absolutely", "No Never!!!", "I don't want to answer"]

async def Magic_8ball(update: Update, context: ContextTypes.DEFAULT_TYPE):
    question = context.args
    if not question:
        await update.message.reply_text("Ask a question after the command")
        return
    await update.message.reply_text(random.choice(answer))