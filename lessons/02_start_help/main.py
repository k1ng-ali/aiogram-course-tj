from aiogram import Bot, Dispatcher, Router, types
from aiogram.filters import CommandStart, Command
import asyncio

bot_token = "ТОКЕНИ_ШУМО"
bot = Bot(token=bot_token)

dp = Dispatcher()
router = Router()

# Фармони /start
@router.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer("👋 Салом! Ман ботам. Барои кӯмак /help-ро фиристед.")

# Фармони /help
@router.message(Command("help"))
async def cmd_help(message: types.Message):
    help_text = """
🔧 Фармонҳои дастрас:

/start - Сар кардани бот
/help - Рӯйхати фармонҳо
    """
    await message.answer(help_text)

# Эхо-хендлер
@router.message()
async def echo_handler(message: types.Message):
    if message.text:
        await message.answer(message.text)
    else:
        await message.reply("Ман факат текст-ро бар гардонта метавонам 😅")

dp.include_router(router)

async def main():
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())