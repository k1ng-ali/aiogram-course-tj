import asyncio
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from handlers import commands, messages


async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Пайвасти роутерҳо
    dp.include_router(commands.router)
    dp.include_router(messages.router)

    try:
        print("Бот сар шуд!")
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())