from flask import Flask, request, jsonify
import telebot
import os

# توکن رباتت رو از متغیر محیطی بخون
TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

app = Flask(__name__)

@app.route('/' + TOKEN, methods=['POST'])
def webhook():
    json_str = request.get_data().decode('UTF-8')
    update = telebot.types.Update.de_json(json_str)
    bot.process_new_updates([update])
    return jsonify({'status': 'ok'})

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "سلام! من روی Render فعال شدم 🎉")

# هنگام استارت، webhook رو تنظیم کن
@app.route('/')
def set_webhook():
    bot.remove_webhook()
    # آدرس سرویس توی Render اینجاست (بعداً پر میشه)
    bot.set_webhook(url=f"https://{os.environ.get('RENDER_EXTERNAL_URL')}/{TOKEN}")
    return "Webhook set!"

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)