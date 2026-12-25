import asyncio
import os
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

API_TOKEN = os.environ.get("BOT_TOKEN")

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def send_welcome(message: Message):
    await message.answer(
        "Привет! Я бот-визитка.\n"
        "Команды:\n"
        "/about — обо мне\n"
        "/contacts — контакты"
    )

@dp.message(Command("about"))
async def send_about(message: Message):
    await message.answer(
        "Меня зовут Дмитрий. Учусь в ТИУ, группа РППб 24-1.\n"
        "Увлекаюсь программированием, базами данных и веб-разработкой."
    )

@dp.message(Command("contacts"))
async def send_contacts(message: Message):
    await message.answer("Мои контакты: 8(999)324-12-32\n")
    await message.answer("GitHub: https://github.com/username/NovikovDmitry\n")
    await message.answer("Email: primer_pochti@mail.ru")

@dp.message()
async def unknown(message: Message):
    await message.answer("Неизвестная команда. Воспользуйтесь: /start, /about, /contacts")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
