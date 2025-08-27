import logging
from aiogram import Bot, Dispatcher, executor, types
import os

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = os.getenv("BOT_TOKEN", "changeme")
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=["start"])
async def start(msg: types.Message):
    await msg.answer("Welcome to Posbot Loyalty! 🎉\nShare your phone number to start.")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
