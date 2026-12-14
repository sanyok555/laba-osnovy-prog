# Роутер 4: усі повідомлення, які не обробили інші роутери

from aiogram import Router
from aiogram.types import Message

from keyboards import main_menu

router = Router()


@router.message()
async def unknown(message: Message):
    await message.answer(
        "Я не розумію. Скористайтеся кнопками або командою /help.",
        reply_markup=main_menu(),
    )
