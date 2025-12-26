import telebot

token = '7934562590:AAHh-wDnpCenOAIsktU4cgSp7I2GgflrD1M'
bot = telebot.TeleBot(token)

user_data = 'user_data.txt'

@bot.message_handler(commands=['end'])
def end(message):
    bot.reply_to(message, "Пока! Было приятно пообщаться!!")

@bot.message_handler(commands=['start'])
def send_start(message):
    bot.reply_to(message, "Приветик. Введи дисциплину, которую пропустил(а): ")
    bot.register_next_step_handler(message, send_date)

def send_date(message):
    discipline = message.text
    bot.reply_to(message, "Введи дату, когда пропустил(а) пару в формате DD-MM-YYYY: ")
    bot.register_next_step_handler(message, save_data, discipline)

def save_data(message, discipline):
    date = message.text
    with open(user_data, 'a', encoding='utf-8') as file:
        file.write(f"{message.chat.id},{discipline},{date}\n")
    
    bot.reply_to(message, f"Пропуск по дисциплине '{discipline}' на дату '{date}' сохранён!")
    show_statistics(message)

def show_statistics(message):
    statistics = {}

    try:
        with open(user_data, 'r', encoding='utf-8') as file:
            for line in file:
                chat_id, discipline, date = line.strip().split(',')
                if chat_id == str(message.chat.id):
                    if discipline in statistics:
                        statistics[discipline] += 1
                    else:
                        statistics[discipline] = 1
    except FileNotFoundError:
        bot.send_message(message.chat.id, "Нет записей о пропусках.")
        return

    if statistics:
        all = sum(statistics.values())
        response = "Статистика пропусков:\n"
        for discipline, count in statistics.items():
            response += f"{discipline}: {count} раз(а)\n"
            all += count
        response += f"Суммарное количество часов пропусков: {all}"

    else:
        response = "Нет записей о пропусках."

    bot.send_message(message.chat.id, response)

bot.polling()