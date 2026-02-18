from aiogram import Router, types, F
from aiogram.filters import CommandStart
from buttons.default import main_menu

router = Router()


@router.message(CommandStart())
async def start_handler(message: types.Message):
        await message.answer("""
Ijara botga xush kelibsiz!

erakli bo'limni tanlang. 👇
""", reply_markup=main_menu)
