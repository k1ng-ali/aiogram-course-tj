from aiogram import Router, types, F
from keyboards.reply import get_main_keyboard

router = Router()

@router.message(F.text == "📋 Маълумот")
async def button_info(message: types.Message):
    info_text = """
📋 Маълумот дар бораи бот

Ин бот барои омӯзиши aiogram сохта шудааст.
Версия: 1.0
    """
    await message.answer(info_text)

@router.message(F.text == "❓ Кӯмак")
async def button_help(message: types.Message):
    help_text = """
❓ Кӯмак

Шумо метавонед:
• Тугмаҳоро дар меню пахш кунед
• Фармонҳоро ворид кунед
    """
    await message.answer(help_text)

@router.message(F.text == "🔙 Ба меню")
async def button_back(message: types.Message):
    await message.answer(
        "Менюи асосӣ:",
        reply_markup=get_main_keyboard()
    )

@router.message()
async def echo_handler(message: types.Message):
    await message.answer(f"Шумо навистед: {message.text}")