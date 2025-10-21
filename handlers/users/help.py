from aiogram import types
from aiogram.filters import Command
from loader import dp


@dp.message(Command("help"))
async def bot_help(message: types.Message):
    text = ("Commands:",
            "/start - Start the bot",
            "/help - Get help")

    await message.answer("\n".join(text))
