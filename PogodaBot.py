import asyncio
from aiogram import Bot, Dispatcher

from app.handlersPogodaBot import router
from app.database.modelsPogodaBot import async_main

API_KEY = ""
CITY = ""

async def main():
    await async_main()
    bot = Bot(token="")
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        print("Bot is on")
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot is off")