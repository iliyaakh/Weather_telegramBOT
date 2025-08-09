import base
import telebot
import api as a
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

bot = telebot.TeleBot(base.TOKEN)

def create_main_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard = True)
    markup.add(KeyboardButton('/weather'), KeyboardButton('/us'), KeyboardButton('/help'))
    return markup


@bot.message_handler(commands = ['start'])
def send_messade(message):
    bot.send_message(message.chat.id,'welcom to our bot \n for help choose /help from menu', reply_markup = create_main_menu())

@bot.message_handler(commands = ['help'])
def send_ma(mssage):
    bot.reply_to(mssage,"Hi! This app shows the current weather for any city.\n Select /weather to get temp, ... of your city\n"
                 "Select /us for contact details or about us.\n"
                 "Use the menu to navigate.")

@bot.message_handler(commands = ['us'])
def menu(message):
    key_markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1 = telebot.types.KeyboardButton('back')
    item2 = telebot.types.KeyboardButton('contact us')
    item3 = telebot.types.KeyboardButton('about us')
    key_markup.add(item1, item2, item3)
    bot.send_message(message.chat.id,'choose item', reply_markup = key_markup)


@bot.message_handler(commands = ['weather'])
def get_town(message):
    msg = bot.send_message(message.chat.id,"Please enter city (ENG):")
    bot.register_next_step_handler(msg, get_weather)

def get_weather(message):
    
   
    global city
    city = message.text
    result = a.get_city(city)
    if result == None:
        bot.send_message(message.chat.id,'Error : requests conection\nplease select /weather again')
    elif result == 'page not finde':
        bot.send_message(message.chat.id,'Invalid city! Please enter a valid city.\n select /weather again')
    else:
        result2 = a.get_temp_c(city)
        result3 = a.get_temp_f(city)
        result4 = f'{a.get_humidity(city)}%' 
        result5 = a.get_condition(city)
    
        bot.send_message(message.chat.id,f"City : {result}\nTemp °C of {result} : {result2} °C\n"
                             f"Temp °F of {result} : {result3} °F\n"
                             f"Humidity of {result} : {result4}\n"
                             f"Weather condition of {result} : {result5}")


@bot.message_handler(func = lambda message : True)
def handel_message(message):

    if message.text == 'about us':
        bot.reply_to(message, "You are using one of Iliya's bots. We aim to provide helpful tools for everyday use!")
        
    elif message.text == 'contact us':
        key_markup = telebot.types.InlineKeyboardMarkup(row_width = 1)
        botton1 = telebot.types.InlineKeyboardButton('Telegram', url = 'https://t.me/iliya_12344')
        botton2 = telebot.types.InlineKeyboardButton('Instagram', url = 'https://instagram.com/iliyakh177')
        key_markup.add(botton1, botton2)
        bot.send_message(message.chat.id,'Telegram : @iliya_12344 \n Instagram : @iliyakh177 \n Email : iliyakh660@gmail.com', reply_markup = key_markup)

    elif message.text == 'back':
        key_markup = telebot.types.ReplyKeyboardMarkup()
        bot.send_message(message.chat.id, ' back to menu', reply_markup = create_main_menu())

    else:
        bot.send_message(message.chat.id,"I didn't understand that. Please use the menu or type /help.")


if __name__ == '__main__':
    print('bot created')
    bot.infinity_polling()
