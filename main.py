import os
import requests
from flask import Flask, request, jsonify

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
BASE_URL = f"https://api.telegram.org/bot{TOKEN}"

app = Flask(__name__)

def send_message(chat_id, message):
    requests.post(
f"{BASE_URL}/sendMessage",
json={
"chat_id": chat_id,
"text": message
},
timeout=15
)

@app.route("/", methods=["GET"])
def home():
return "Table Tennis Bot is online!"

@app.route("/webhook", methods=["POST"])
def webhook():
data = request.get_json(silent=True) or {}
message = data.get("message", {})

chat = message.get("chat", {})
chat_id = chat.get("id")
text = message.get("text", "").strip().lower()

if not chat_id:
return jsonify({"ok": True})

if text == "/start":
send_message(
chat_id,
"🏓 Welcome to Table Tennis Analytics!\n\n"
"Available commands:\n"
"/start - Start bot\n"
"/status - Check bot status\n"
"/help - Show commands"
)

elif text == "/status":
send_message(chat_id, "🏓 Your Table Tennis Bot is online!")

elif text == "/help":
send_message(
chat_id,
"I provide table tennis information and statistics."
)

return jsonify({"ok": True})


def setup_webhook():
url = os.environ.get("RENDER_EXTERNAL_URL")

if url:
requests.post(
f"{BASE_URL}/setWebhook",
json={"url": f"{url}/webhook"},
timeout=15
)


setup_webhook()
