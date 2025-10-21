from aiogram import types
from aiogram.filters import Command
from loader import dp


@dp.message(Command("start"))
async def bot_start(message: types.Message):
    text = "Hello! Welcome to the bot. Use /help to see available commands."

    await message.answer(text)
