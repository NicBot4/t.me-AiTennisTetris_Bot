import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
await update.message.reply_text(
"🏓 Table Tennis Analytics Bot is online!\n\n"
"Commands:\n"
"/start - Start bot\n"
"/status - Check bot status\n"
"/help - Show commands"
)

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
await update.message.reply_text(
"🏓 Bot is running and ready to monitor table tennis matches."
)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
await update.message.reply_text(
"I monitor table tennis analytics and send alerts when configured."
)

def main():
if not TOKEN:
raise ValueError("Missing TELEGRAM_BOT_TOKEN environment variable")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("status", status))
app.add_handler(CommandHandler("help", help_command))

print("Table Tennis Bot is running!")
app.run_polling()

if __name__ == "__main__":
main()
