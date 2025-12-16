from aiogram.filters import BaseFilter
from aiogram import types
from config import ADMIN_IDS


class IsAdmin(BaseFilter):
    """Филтр барои санҷиши корбари админ"""

    async def __call__(self, message: types.Message) -> bool:
        return message.from_user.id in ADMIN_IDS