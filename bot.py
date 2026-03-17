import asyncio
import logging

from aiogram import Bot, Dispatcher
from handlers import start, echo
from config import BOT_TOKEN


async def main() -> None:
    logging.basicConfig(level=logging.INFO)

    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN не найдено. Проверь .env файл(BOT_TOKEN+...)")

    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(start.router)
    dp.include_router(echo.router)
    await dp.start_polling(bot)

if __name__ == "__main__":

        asyncio.run(main())