import telebot
from telebot import types

token = '7882569787:AAE6jKKFO39qPqZi1HnrX4Ca7vNYODXoD9k'
bot = telebot.TeleBot(token)

current_action = {}

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Приветик! Давай поработаем со строками! Напиши /inline для вывода кнопок")

@bot.message_handler(commands=['end'])
def end(message):
    bot.reply_to(message, "Пока! Было приятно пообщаться!!")

@bot.message_handler(commands=['inline'])
def send_work(message):
    markup = types.InlineKeyboardMarkup()
    button1 = types.InlineKeyboardButton(text="Количество символов в строке", callback_data='count')
    button2 = types.InlineKeyboardButton(text="Верхний регистр", callback_data='upper')
    button3 = types.InlineKeyboardButton(text="Убрать пробелы", callback_data='shift')
    markup.add(button1, button2, button3)
    bot.send_message(message.chat.id, "Выберите действие: ", reply_markup=markup)

@bot.callback_query_handler(func=lambda call:True)
def callback_query(call):
    action = call.data
    current_action[call.message.chat.id] = action

    if call.data == "count":
        bot.send_message(call.message.chat.id, "Введите строку для подсчета символов:")

    elif call.data == "upper":
        bot.send_message(call.message.chat.id, "Введите строку для преобразования в верхний регистр:")

    elif call.data == "shift":
        bot.send_message(call.message.chat.id, "Введите строку для удаления пробелов:")

@bot.message_handler(func=lambda message:True)
def edit_text(message):
    action = current_action[message.chat.id]
    text = message.text

    if action == "count":
        length = len(text)
        bot.send_message(message.chat.id, f"Количество символов: {length}")

    elif action == "upper":
        upper = text.upper()
        bot.send_message(message.chat.id, f"Текст в верхнем регистре: {upper}")

    elif action == "shift":
        shift = text.replace(" ", "")
        bot.send_message(message.chat.id, f"Текст без пробелов: {shift}")

bot.polling()