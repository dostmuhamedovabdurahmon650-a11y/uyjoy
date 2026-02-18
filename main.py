import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession

from handlers import start, i_beraman, uy_hovli, dacha, ofis

PROXY_URL = "http://proxy.server:3128"
session = AiohttpSession(proxy=PROXY_URL)

TOKEN = "8360302591:AAEA6h5JLc7e9lGEOi0PK-dxBLnbsol564Y"


async def main() -> None:
    bot = Bot(token=TOKEN, session=session)
    dp = Dispatcher()

    dp.include_router(start.router)
    dp.include_router(i_beraman.router)
    dp.include_router(uy_hovli.router)
    dp.include_router(dacha.router)
    dp.include_router(ofis.router)

    await dp.start_polling(bot)




if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())