import logging
from aiogram import types
from aiogram.exceptions import (TelegramUnauthorizedError, TelegramAPIError,
                                TelegramBadRequest, TelegramForbiddenError,
                                TelegramRetryAfter, TelegramNotFound, TelegramConflictError)
from loader import dp


@dp.errors()
async def errors_handler(event: types.Update, exception: Exception):  # Fix function signature
    """
    Exception handler for handling errors in the bot.
    :param event: The event that triggered the exception
    :param exception: The exception raised
    """

    if isinstance(exception, TelegramUnauthorizedError):
        logging.exception(f'Unauthorized: {exception}')
        return

    if isinstance(exception, TelegramBadRequest):
        logging.exception(f'Bad Request: {exception}')
        return

    if isinstance(exception, TelegramForbiddenError):
        logging.exception(f'Forbidden Error: {exception}')
        return

    if isinstance(exception, TelegramNotFound):
        logging.exception(f'Not Found Error: {exception}')
        return

    if isinstance(exception, TelegramConflictError):
        logging.exception(f'Conflict Error: {exception}')
        return

    if isinstance(exception, TelegramRetryAfter):
        logging.exception(f'Retry After: {exception}. Event: {event}')
        return

    if isinstance(exception, TelegramAPIError):
        logging.exception(f'Telegram API Error: {exception}. Event: {event}')
        return

    logging.exception(f'Unhandled exception: {exception} \nEvent: {event}')
