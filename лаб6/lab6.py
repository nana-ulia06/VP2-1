import telebot

token = '8192910167:AAFRQ471VOhBc9M52Q-xS0z8u8uShn8cgvE'
bot = telebot.TeleBot(token)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Приветик! Я бот. Используйте help для справки.")

@bot.message_handler(commands=['help'])
def start(message):
    bot.reply_to(message, "Выберите команду, отправьте стикер, фото или файл для ответа от бота")

@bot.message_handler(commands=['end'])
def end(message):
    bot.reply_to(message, "Пока! Было приятно пообщаться!!")

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    bot.send_message(message.chat.id, "Хорошее фото! Мне нравится!!!")

@bot.message_handler(content_types=['document'])
def handle_files(message):
    bot.send_message(message.chat.id, "Ооо, файл.")

@bot.message_handler(content_types=['sticker'])
def handle_sticker(message):
    bot.send_message(message.chat.id, "☺️")

@bot.message_handler(func=lambda message: True)
def fallback(message):
    bot.reply_to(message, "Я не понимаю(((")

bot.polling()