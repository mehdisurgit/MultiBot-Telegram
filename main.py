from telegram.ext import ApplicationBuilder, CommandHandler
from config import TOKEN
print("TOKEN loaded :", TOKEN is not None)
print("Lenght of token :", len(TOKEN) if TOKEN else 0)
from commands import register_commands

app = ApplicationBuilder().token(TOKEN).build()
register_commands(app)
app.run_polling()