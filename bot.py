import telebot

TOKEN = "8398152709:AAGE8IwxgAcnQ3UxcACp6WF9Wdh0QynxR04"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! 🚗 Бот AvtoLine USA запущен и готов к работе.")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"Вы написали: {message.text}")

bot.polling(none_stop=True)