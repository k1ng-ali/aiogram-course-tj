from aiogram import Bot, Dispatcher, Router, types, F
from aiogram.filters import CommandStart, Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
import asyncio

bot_token = "ТОКЕНИ_ШУМО"
bot = Bot(token=bot_token)

dp = Dispatcher()
router = Router()

def get_main_keyboard():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📋 Маълумот"), KeyboardButton(text="❓ Кӯмак")],
            [KeyboardButton(text="⚙️ Танзимот"), KeyboardButton(text="📞 Алоқа")]
        ],
        resize_keyboard=True,
        input_field_placeholder="Менюро интихоб кунед..."
    )
    return keyboard

@router.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(
        "👋 Салом! Менюро интихоб кунед:",
        reply_markup=get_main_keyboard()
    )

@router.message(F.text == "📋 Маълумот")
async def button_info(message: types.Message):
    info_text = """
📋 Маълумот дар бораи бот

Ин бот барои омӯзиши aiogram сохта шудааст.
Версия: 1.0
Созанда: Шумо 🚀
    """
    await message.answer(info_text)

@router.message(F.text == "❓ Кӯмак")
async def button_help(message: types.Message):
    help_text = """
❓ Кӯмак

Шумо метавонед:
• Тугмаҳоро дар меню пахш кунед
• Фармонҳоро ворид кунед (/start, /help)
• Матн фиристед ва бот ҷавоб медиҳад
    """
    await message.answer(help_text)

@router.message(F.text == "⚙️ Танзимот")
async def button_settings(message: types.Message):
    await message.answer("⚙️ Танзимоти бот (дар дарсҳои оянда илова мешавад)")

@router.message(F.text == "📞 Алоқа")
async def button_contact(message: types.Message):
    contact_text = """
📞 Алоқа

Барои саволҳо ё пешниҳодҳо:
• Telegram: @your_username
• Email: your_email@example.com
    """
    await message.answer(contact_text)

@router.message(Command("help"))
async def cmd_help(message: types.Message):
    help_text = """
🔧 Фармонҳои дастрас:

/start - Намоиши меню
/help - Рӯйхати фармонҳо
/hide - Пинҳон кардани клавиатура
    """
    await message.answer(help_text)

@router.message(Command("hide"))
async def cmd_hide(message: types.Message):
    await message.answer(
        "Клавиатура пинҳон шуд. Барои бозгардонӣ /start-ро фиристед.",
        reply_markup=ReplyKeyboardRemove()
    )

@router.message()
async def echo_handler(message: types.Message):
    await message.answer(
        f"Шумо навистед: {message.text}\n\nБарои бозгашт ба меню /start-ро пахш кунед."
    )

dp.include_router(router)

async def main():
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())