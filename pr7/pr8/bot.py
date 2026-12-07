import asyncio
import os

import aiohttp
from aiogram import Bot, Dispatcher, Router
from aiogram.filters import Command, CommandObject, CommandStart
from aiogram.types import Message
from dotenv import load_dotenv

# Секрети читаємо з файлу .env
load_dotenv()
TOKEN = os.getenv("TELEGRAM_TOKEN")
HA_URL = os.getenv("HA_URL")
HA_TOKEN = os.getenv("HA_TOKEN")
PASSWORD = os.getenv("ADMIN_PASSWORD")
PLUG = "switch.girliandi_socket_1"

HEADERS = {"Authorization": f"Bearer {HA_TOKEN}"}
allowed = set()  # id чатів, які ввели пароль

# Два роутери: для входу і для керування розеткою
auth_router = Router()
plug_router = Router()


async def ha(method, path, **kwargs):
    async with aiohttp.ClientSession(headers=HEADERS) as s:
        async with s.request(method, HA_URL + path, **kwargs) as r:
            r.raise_for_status()
            return await r.json()


# ---------- роутер входу ----------
@auth_router.message(CommandStart())
async def start(m: Message):
    await m.answer("Привіт! Введи /login <пароль>\nКоманди: /status, /on, /off")


@auth_router.message(Command("login"))
async def login(m: Message, command: CommandObject):
    if command.args == PASSWORD:
        allowed.add(m.chat.id)
        await m.answer("✅ Ви авторизовані")
    else:
        await m.answer("⛔ Невірний пароль")


# ---------- роутер розетки ----------
@plug_router.message(Command("status", "on", "off"))
async def plug(m: Message, command: CommandObject):
    if m.chat.id not in allowed:
        await m.answer("⛔ Спершу /login <пароль>")
        return
    try:
        if command.command == "status":
            state = (await ha("GET", f"/api/states/{PLUG}"))["state"]
            await m.answer(f"Розетка: {state}")
        else:
            service = "turn_on" if command.command == "on" else "turn_off"
            await ha("POST", f"/api/services/switch/{service}", json={"entity_id": PLUG})
            await m.answer("🟢 Увімкнено" if command.command == "on" else "🔴 Вимкнено")
    except aiohttp.ClientError as e:
        await m.answer(f"❌ Помилка Home Assistant: {e}")


async def main():
    dp = Dispatcher()
    dp.include_routers(auth_router, plug_router)
    await dp.start_polling(Bot(TOKEN))


asyncio.run(main())
