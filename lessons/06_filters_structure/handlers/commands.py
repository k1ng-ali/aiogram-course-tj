from aiogram import Router, types
from aiogram.filters import CommandStart, Command
from keyboards.reply import get_main_keyboard, get_admin_keyboard
from filters.admin import IsAdmin

router = Router()

@router.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(
        "👋 Салом! Менюро интихоб кунед:",
        reply_markup=get_main_keyboard()
    )

@router.message(Command("help"))
async def cmd_help(message: types.Message):
    help_text = """
🔧 Фармонҳои дастрас:

/start - Сар кардани бот
/help - Рӯйхати фармонҳо
/admin - Панели админ (танҳо барои админҳо)
    """
    await message.answer(help_text)

@router.message(Command("admin"), IsAdmin())
async def cmd_admin(message: types.Message):
    await message.answer(
        "🔐 Панели админ",
        reply_markup=get_admin_keyboard()
    )

@router.message(Command("admin"))
async def cmd_admin_denied(message: types.Message):
    await message.answer("❌ Шумо дастрасии админ надоред!")