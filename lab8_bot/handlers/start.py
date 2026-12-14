# Роутер 1: команди /start, /help та повернення в меню

from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

from data import user_data
from keyboards import main_menu

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    user_data.pop(message.from_user.id, None)  # скидаємо калькулятор
    name = message.from_user.first_name
    await message.answer(
        f"Привіт, {name}! Я бот про автомобілі. Оберіть дію:",
        reply_markup=main_menu(),
    )


@router.message(Command("help"))
@router.message(F.text == "Допомога")
async def cmd_help(message: Message):
    user_data.pop(message.from_user.id, None)
    text = (
        "Що я вмію:\n"
        "/start - головне меню\n"
        "/help - допомога\n"
        "/cancel - скасувати розрахунок\n"
        "Каталог авто - список машин за типом кузова\n"
        "Калькулятор пального - вартість поїздки"
    )
    await message.answer(text, reply_markup=main_menu())


@router.message(Command("cancel"))
@router.message(F.text == "Назад")
async def cmd_cancel(message: Message):
    user_data.pop(message.from_user.id, None)
    await message.answer("Ви в головному меню.", reply_markup=main_menu())
