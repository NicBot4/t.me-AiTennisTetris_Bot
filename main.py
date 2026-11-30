import os
from flask import Flask, request
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
WEBHOOK_URL = os.environ["RENDER_EXTERNAL_URL"]

app = Flask(__name__)

bot = ApplicationBuilder().token(TOKEN).updater(None).build()

async def start(update, context):
await update.message.reply_text(
"🏓 Welcome to Table Tennis Analytics Bot!\n\n"
"Commands:\n"
"/start - Start bot\n"
"/status - Check bot status\n"
"/help - Show commands"
)

async def status(update, context):
await update.message.reply_text("🏓 Your bot is online!")

async def help_command(update, context):
await update.message.reply_text(
"Table Tennis Analytics Bot is ready."
)

bot.add_handler(CommandHandler("start", start))
bot.add_handler(CommandHandler("status", status))
bot.add_handler(CommandHandler("help", help_command))

@app.route("/", methods=["GET"])
def home():
return "Table Tennis Bot is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
import asyncio
update = Update.de_json(request.get_json(), bot.bot)
asyncio.run(bot.process_update(update))
return "OK"

if __name__ == "__main__":
import asyncio
import threading
from flask import Flask

async def initialize():
await bot.initialize()
await bot.bot.set_webhook(WEBHOOK_URL + "/webhook")

asyncio.run(initialize())

app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
