from loader import dp
from .throttling import ThrottlingMiddleware

# Setup middleware
dp.update.middleware(ThrottlingMiddleware())
