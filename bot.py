import telebot
from config import token
from random import choice

bot = telebot.TeleBot(token)

class Car:
    def __init__(self, color, brand):
        self.color = color
        self.brand = brand
    def info(self):
        return self.color + " " + self.brand

jokes = ["Шутка 1", "Шутка 2", "Шутка 3"]

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! Я эхо-бот. Также есть команды: /joke, /coin, /car")

@bot.message_handler(commands=['joke'])
def joke(message):
    bot.reply_to(message, choice(jokes))

@bot.message_handler(commands=['coin'])
def coin(message):
    bot.reply_to(message, choice(["Орел", "Решка"]))

@bot.message_handler(commands=['car'])
def car(message):
    try:
        parts = message.text.split()
        color = parts[1]
        brand = parts[2]
        car = Car(color, brand)
        bot.reply_to(message, car.info())
    except:
        bot.reply_to(message, "Напиши: /car цвет марка")

# Эхо-функция для всех сообщений
@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.reply_to(message, "Эхо: " + message.text)

print("Бот запущен...")
bot.polling()