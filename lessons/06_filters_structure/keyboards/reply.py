from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def get_main_keyboard() -> ReplyKeyboardMarkup:
    """Клавиатураи асосӣ"""
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📋 Маълумот"), KeyboardButton(text="❓ Кӯмак")],
            [KeyboardButton(text="⚙️ Танзимот"), KeyboardButton(text="📞 Алоқа")]
        ],
        resize_keyboard=True,
        input_field_placeholder="Менюро интихоб кунед..."
    )
    return keyboard

def get_admin_keyboard() -> ReplyKeyboardMarkup:
    """Клавиатураи админ"""
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📊 Статистика")],
            [KeyboardButton(text="👥 Корбарон")],
            [KeyboardButton(text="🔙 Ба меню")]
        ],
        resize_keyboard=True
    )
    return keyboard