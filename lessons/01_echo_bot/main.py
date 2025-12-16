from aiogram import Bot, Dispatcher, Router, types
import asyncio

bot_token = "ТОКЕНИ_ШУМО"
bot = Bot(token=bot_token)

dp = Dispatcher()
router = Router()

@router.message()
async def echo_handler(message: types.Message):
    # Агар истифода баранда текст рои кунад, худи текст ро бар мегардонем
    if message.text:
        await message.answer(message.text)
    else:
        # Агар хабар текст набошад ин хабарро равон мекнем
        await message.reply("Ман факат текст-ро бар гардонта метавонам 😅")

dp.include_router(router)

async def main():
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())