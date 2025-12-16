from aiogram import Bot, Dispatcher, Router, types
from aiogram.filters import CommandStart, Command
import asyncio

bot_token = "ТОКЕНИ_ШУМО"
bot = Bot(token=bot_token)

dp = Dispatcher()
router = Router()

@router.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer("👋 Салом! Ман ботам. Барои кӯмак /help-ро фиристед.")

@router.message(Command("help"))
async def cmd_help(message: types.Message):
    help_text = """
🔧 Фармонҳои дастрас:

/start - Сар кардани бот
/help - Рӯйхати фармонҳо
/about - Маълумот дар бораи бот
/info - Маълумоти иловагӣ
/contact - Алоқа
    """
    await message.answer(help_text)

@router.message(Command("about"))
async def cmd_about(message: types.Message):
    about_text = """
🤖 Дар бораи бот

Ин бот барои омӯзиши aiogram сохта шудааст.
Версия: 1.0
Созанда: Шумо 🚀
    """
    await message.answer(about_text)

@router.message(Command("info"))
async def cmd_info(message: types.Message):
    info_text = """
ℹ️ Маълумот

Имкониятҳои бот:
• Эхо-режим
• Кор бо фармонҳо
• Паёмҳои муфид
    """
    await message.answer(info_text)

@router.message(Command("contact"))
async def cmd_contact(message: types.Message):
    contact_text = """
📞 Алоқа

Барои саволҳо ё пешниҳодҳо:
• Telegram: @your_username
• Email: your_email@example.com
    """
    await message.answer(contact_text)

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