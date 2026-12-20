import os
import telebot
from telebot import types
from flask import Flask
from threading import Thread
app = Flask('')
@app.route('/')
def home():
    return "Bot is alive"
def run():
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 10000)))
Thread(target=run, daemon=True).start()
TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.InlineKeyboardMarkup(row_width=2)
    b1 = types.InlineKeyboardButton("💰 Цены на замену", callback_data="price")
    b2 = types.InlineKeyboardButton("🔧 Ремонт", callback_data="remont")
    b3 = types.InlineKeyboardButton("📍 Адрес", callback_data="adres")
    b4 = types.InlineKeyboardButton("📞 Записаться", callback_data="zapis")
    markup.add(b1, b2, b3, b4)
    bot.send_message(message.chat.id, "Привет! Это F-1 Шиномонтаж в Бишкеке 🏁\nРаботаем 24/7\nВыбери, что нужно:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    bot.answer_callback_query(call.id)
    if call.data == "price":
        text = "💰 ЗАМЕНА ШИН - КОМПЛЕКТ:\n\nЛегковые:\nR13-R14 - 1300 с\nR15-R16 - 1500 с\nR17 - 1600/1800 с\nR18 - 1800/2000 с\nR19 - 2000/2200 с\nR20 - 2200/2400 с\n\nКроссоверы / Минивэн:\nR15/R16 - 1600 с\nR17 - 1700 с\nR18 - 1900 с\nR19 - 2100 с\nR20 - 2300 с\nR21 - 2600 с\n\nДжипы:\nR15/R16 - 2000 с\nR17 - 2100 с\nR18 - 2300 с\nR19 - 2500 с\nR20 - 2700/2900 с\nR21 - 2900/3100 с\nR22 - 3200/3400 с\nR23 - 3500/3800 с\n\n⚠️ На RunFlat +50%\n⚠️ Низкий профиль +50 сом за колесо"
        bot.send_message(call.message.chat.id, text)
    elif call.data == "remont":
        text = "🔧 РЕМОНТ:\n\nПрокол / Вент / Смазка:\nR13-R15 - 300 / 300 / 250 с\nR16 - 350 / 350 / 300 с\nR17/R18 - 400 / 400 / 350 с\nR19/R20 - 500 / 500 / 450 с\nR21 - 700 / 500 / 500 с\n\nКроссовер / Джипы:\nR15/R16 - 400 / 400 / 350 с\nR17 - 450 / 400 / 400 с\nR18 - 500 / 450 / 400 с\nR19/R20 - 600 / 500 / 450 с\nR21/R22 - 700 / 600 / 500 с\n\nРемонт кордовые латки: 800 / 2000 с\nРемонт боковых на печке: 1500 / 2500 с\nСнятие секреток: от 500 с за 1 болт\nЗамена колодок: 1000-2000 с\nПрокат дисков: от 1000 с\nСезонное хранение: от 2000 с\nАргонная сварка: от 1000 с\nПродажа шин: от 500 с\nВыезд в любую точку города: от 500 с"
        bot.send_message(call.message.chat.id, text)
    elif call.data == "adres":
        bot.send_message(call.message.chat.id, "📍 F-1 Шиномонтаж\n\nАнкара 28 1/3, Бишкек\nРаботаем 24/7 - круглосуточно!")
    elif call.data == "zapis":
        bot.send_message(call.message.chat.id, "📞 Записаться:\n\nПозвонить / WhatsApp: 0557670967\n\nНапиши сюда: Марка машины + Размер шин, например: Camry R16")

@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.send_message(message.chat.id, "Напиши /start чтобы открыть меню с кнопками 👆")

print("Бот запущен...")
bot.polling(none_stop=True)
