from aiogram import Router, html
from aiogram.filters import CommandStart
from aiogram.types import Message

from utils.db.database import User, session

start_router = Router()

@start_router.message(CommandStart())
async def command_start_handler(message: Message):
    chat_id = message.from_user.id
    if User.check_register(session, chat_id):
        await message.answer("Botdan foydalanishga xush kelibsiz!!!")
    else:
        await message.answer(f"Hello, {html.bold(message.from_user.full_name)}!\n"
                        f"Ro'yxatdan o'tish uchun 👉 /register tugmasini bosing!")







