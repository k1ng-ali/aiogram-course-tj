from aiogram import Bot, Dispatcher, Router, types
from aiogram.filters import CommandStart, Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
import asyncio

bot_token = "ТОКЕНИ_ШУМО"
bot = Bot(token=bot_token)

dp = Dispatcher()
router = Router()


@router.message(CommandStart())
async def cmd_start(message: types.Message):
    # Сохтани клавиатураи асосӣ
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📋 Маълумот"), KeyboardButton(text="❓ Кӯмак")],
            [KeyboardButton(text="⚙️ Танзимот")],
            [KeyboardButton(text="📞 Алоқа")]
        ],
        resize_keyboard=True,
        input_field_placeholder="Тугмаро интихоб кунед..."
    )

    await message.answer(
        "👋 Салом! Менюро интихоб кунед:",
        reply_markup=keyboard
    )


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
    await message.answer(f"Шумо навистед: {message.text}")


dp.include_router(router)


async def main():
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())