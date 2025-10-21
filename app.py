import asyncio
import logging
import middlewares, filters, handlers
from utils.bot_lifecycle import start_bot

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)  # Enable logging
    try:
        asyncio.run(start_bot())  # Start the bot using loader.py
    except KeyboardInterrupt:
        logging.info("Bot stopped manually.")
