import asyncio
from aiogram import types
from aiogram.dispatcher.middlewares.base import BaseMiddleware
from typing import Dict, Any


class ThrottlingMiddleware(BaseMiddleware):
    """
    Middleware to prevent command spamming
    """

    def __init__(self, rate_limit: float = 1.0, key_prefix: str = "antiflood_"):
        super().__init__()
        self.rate_limit = rate_limit
        self.prefix = key_prefix
        self.user_timestamps = {}

    async def __call__(self, handler, event: types.TelegramObject, data: Dict[str, Any]):
        # Ensure the event has a from_user attribute
        if not hasattr(event, "from_user") or event.from_user is None:
            return await handler(event, data)  # Skip middleware if from_user is missing

        user_id = event.from_user.id
        key = f"{self.prefix}_{user_id}"

        current_time = asyncio.get_event_loop().time()
        last_time = self.user_timestamps.get(key, 0)

        if current_time - last_time < self.rate_limit:
            return await event.answer("Too many requests! Please slow down.")

        # Update timestamp and proceed with the handler
        self.user_timestamps[key] = current_time
        return await handler(event, data)
