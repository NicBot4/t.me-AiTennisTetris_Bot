import os
import requests
from flask import Flask, request, jsonify
TOKEN = os.environ[&quot;TELEGRAM_BOT_TOKEN&quot;]
BASE_URL = f&quot;https://api.telegram.org/bot{TOKEN}&quot;
app = Flask(__name__)

def send_message(chat_id, message):
requests.post(
f&quot;{BASE_URL}/sendMessage&quot;,
json={&quot;chat_id&quot;: chat_id, &quot;text&quot;: message},
timeout=15
)

@app.route(&quot;/&quot;, methods=[&quot;GET&quot;])
def home():
return &quot;Table Tennis Bot is online!&quot;

@app.route(&quot;/webhook&quot;, methods=[&quot;POST&quot;])
def webhook():
data = request.get_json(silent=True) or {}
message = data.get(&quot;message&quot;, {})
chat = message.get(&quot;chat&quot;, {})
chat_id = chat.get(&quot;id&quot;)
text = message.get(&quot;text&quot;, &quot;&quot;).strip().lower()
if not chat_id:
return jsonify({&quot;ok&quot;: True})
if text == &quot;/start&quot;:
send_message(
chat_id,
&quot;Welcome to Table Tennis Analytics!\n\n&quot;
&quot;Commands:\n&quot;
&quot;/start - Start bot\n&quot;
&quot;/status - Check bot status\n&quot;
&quot;/help - Show commands&quot;
)
elif text == &quot;/status&quot;:
send_message(chat_id, &quot;Your Table Tennis Bot is online!&quot;)
elif text == &quot;/help&quot;:
send_message(
chat_id,
&quot;I provide table tennis information and statistics.&quot;
)
return jsonify({&quot;ok&quot;: True})

def setup_webhook():
url = os.environ.get(&quot;RENDER_EXTERNAL_URL&quot;)

if url:
requests.post(
f&quot;{BASE_URL}/setWebhook&quot;,
json={&quot;url&quot;: f&quot;{url}/webhook&quot;},
timeout=15
)

setup_webhook()
