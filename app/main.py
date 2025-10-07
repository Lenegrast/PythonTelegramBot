from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

offset = -2
timeout = 60
updates: dict

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command(commands="start"))
async def process_start_command(message: Message):
    await message.answer('Привет! Это тестовый телеграм бот. ')

@dp.message(Command(commands="help"))
async def process_start_command(message: Message):
    await message.answer('Напиши мне что нибудь')

@dp.message()
async def process_start_command(message: Message):
    try:
        await message.send_copy(chat_id = message.chat.id)
        await message.answer(str(message.chat.last_name))
    except TypeError:
        await message.answer(text = "Данный формат не поддерживается")

if __name__ == '__main__':
    dp.run_polling(bot)