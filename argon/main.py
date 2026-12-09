import os
import asyncio
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from handlers.common import common_router
from handlers.game import game_router

load_dotenv()


async def main():
    bot = Bot(token=os.getenv("BOT_TOKEN"), default=DefaultBotProperties(parse_mode="HTML"))
    dp = Dispatcher()
    dp.include_routers(common_router, game_router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())