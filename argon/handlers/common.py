from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton

common_router = Router()

start_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="▶️ Почати гру", callback_data="start_game")]
])


@common_router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "Привіт! Це гра <b>21 (Очко)</b>.\n"
        "Мета: набрати до 21 очка. Якщо більше — перебір.\n\n"
        "Натискай кнопку нижче, щоб грати:",
        reply_markup=start_kb
    )