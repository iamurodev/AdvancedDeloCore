import asyncio
import logging
from loader import bot, dp
from utils.notify_admins import on_startup_notify
from utils.set_bot_commands import set_default_commands


async def on_startup():
    """Function to execute on bot startup"""
    await set_default_commands(bot)
    await on_startup_notify(bot)
    logging.info("Bot has started successfully.")


async def on_shutdown():
    """Function to execute on bot shutdown"""
    logging.info("Shutting down bot...")
    await bot.session.close()  # Properly close the bot session
    logging.info("Bot shutdown complete.")


async def start_bot():
    """Main function to start the bot with graceful shutdown handling"""
    try:
        await on_startup()
        await dp.start_polling(bot)
    except asyncio.CancelledError:
        logging.warning("Bot polling was cancelled.")
    finally:
        await on_shutdown()  # Ensure proper shutdown when interrupted
