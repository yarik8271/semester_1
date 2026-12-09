import random
from aiogram import Router, F
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton

game_router = Router()
games = {}

# Кнопки під час гри
game_kb = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="➕ Взяти карту", callback_data="hit"),
        InlineKeyboardButton(text="🛑 Зупинитися", callback_data="stand")
    ],
    [
        InlineKeyboardButton(text="🔄 Почати заново", callback_data="start_game")
    ]
])

# Кнопка після завершення гри
restart_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🔄 Почати заново", callback_data="start_game")]
])


@game_router.callback_query(F.data == "start_game")
async def start_game(cb: CallbackQuery):
    uid = cb.from_user.id
    games[uid] = 0  # Починаємо з 0 очок

    # Надсилаємо нове повідомлення з новою грою
    await cb.message.answer(
        f"🎲 <b>Гру розпочато!</b>\n"
        f"Твої очки: <b>0</b>\n\n"
        f"Обери дію:",
        reply_markup=game_kb
    )
    await cb.answer()


@game_router.callback_query(F.data == "hit")
async def take_card(cb: CallbackQuery):
    uid = cb.from_user.id
    # Якщо гри немає в пам'яті — автоматично починаємо нову новим повідомленням
    if uid not in games:
        return await start_game(cb)

    card = random.randint(2, 11)
    games[uid] += card
    score = games[uid]

    if score > 21:
        del games[uid]
        await cb.message.edit_text(
            f"Випало <b>{card}</b>. Всього: <b>{score}</b>.\n"
            f"❌ <b>Перебір! Ти програв.</b>",
            reply_markup=restart_kb
        )
    elif score == 21:
        del games[uid]
        await cb.message.edit_text(
            f"Випало <b>{card}</b>. Всього: <b>21</b>!\n"
            f"🏆 <b>Очко! Ти переміг!</b>",
            reply_markup=restart_kb
        )
    else:
        await cb.message.edit_text(
            f"Випало <b>{card}</b>.\n"
            f"Твої очки: <b>{score}</b>\n\n"
            f"Обери дію:",
            reply_markup=game_kb
        )
    await cb.answer()


@game_router.callback_query(F.data == "stand")
async def stop_game(cb: CallbackQuery):
    uid = cb.from_user.id
    # Якщо гри немає в пам'яті — автоматично починаємо нову новим повідомленням
    if uid not in games:
        return await start_game(cb)

    player = games.pop(uid)
    dealer = random.randint(16, 23)

    if dealer > 21 or player > dealer:
        res = "🏆 <b>Ти переміг!</b>"
    elif player < dealer:
        res = "❌ <b>Переміг дилер!</b>"
    else:
        res = "🤝 <b>Нічия!</b>"

    await cb.message.edit_text(
        f"🏁 <b>Підсумок:</b>\n"
        f"Твої очки: <b>{player}</b>\n"
        f"Очки дилера: <b>{dealer}</b>\n\n"
        f"{res}",
        reply_markup=restart_kb
    )
    await cb.answer()