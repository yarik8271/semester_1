import os
from pathlib import Path

import telebot
from dotenv import load_dotenv

load_dotenv(Path(__file__).with_name(".env"))
TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)



@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, "Привіт! Напиши мені повідомлення а я його продублюю.")


@bot.message_handler(content_types=["text"])
def echo(message):
    bot.send_message(message.chat.id, message.text)


def main():
    print("Бот запущений...")
    bot.infinity_polling()


if __name__ == "__main__":
    main()