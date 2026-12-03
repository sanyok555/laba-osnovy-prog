"""Роутер із загальними командами: /start, /help, /cancel."""
from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from keyboards import main_menu

router = Router(name="common")


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    await state.clear()
    name = message.from_user.first_name if message.from_user else "друже"
    await message.answer(
        f"Привіт, <b>{name}</b>! 👋\n"
        "Я бот-планувальник завдань. Додавай справи, відмічай виконані та видаляй зайве.",
        reply_markup=main_menu(),
    )


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    await message.answer(
        "<b>Команди:</b>\n"
        "/start — почати спочатку\n"
        "/add — додати завдання\n"
        "/list — показати завдання\n"
        "/cancel — скасувати поточну дію\n"
        "/help — ця довідка"
    )


@router.message(Command("cancel"))
async def cmd_cancel(message: Message, state: FSMContext) -> None:
    if await state.get_state() is None:
        await message.answer("Нічого скасовувати 🙂", reply_markup=main_menu())
        return
    await state.clear()
    await message.answer("Дію скасовано.", reply_markup=main_menu())
