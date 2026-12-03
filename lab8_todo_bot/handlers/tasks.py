"""Роутер для роботи із завданнями."""
import html

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from keyboards import BTN_ADD, BTN_CLEAR, BTN_LIST, TaskCB, main_menu, task_actions
from states import AddTask
from storage import Task, storage

router = Router(name="tasks")


def render(task: Task) -> str:
    text = html.escape(task.text)
    return f"✅ <s>{text}</s>" if task.done else f"📝 {text}"


# ---------- додавання ----------
@router.message(Command("add"))
@router.message(F.text == BTN_ADD)
async def start_add(message: Message, state: FSMContext) -> None:
    await state.set_state(AddTask.waiting_for_text)
    await message.answer("Введи текст завдання (або /cancel для скасування):")


@router.message(AddTask.waiting_for_text, F.text, ~F.text.startswith("/"))
async def process_add(message: Message, state: FSMContext) -> None:
    task = storage.add(message.from_user.id, message.text.strip())
    await state.clear()
    await message.answer(
        f"Додано: {html.escape(task.text)}", reply_markup=main_menu()
    )


@router.message(AddTask.waiting_for_text)
async def wrong_add_input(message: Message) -> None:
    await message.answer("Потрібен звичайний текст. Спробуй ще раз або /cancel.")


# ---------- перегляд ----------
@router.message(Command("list"))
@router.message(F.text == BTN_LIST)
async def show_tasks(message: Message) -> None:
    tasks = storage.get_all(message.from_user.id)
    if not tasks:
        await message.answer("Список порожній. Додай перше завдання! ➕")
        return
    for task in tasks:
        await message.answer(render(task), reply_markup=task_actions(task.id, task.done))


# ---------- кнопки під завданнями ----------
@router.callback_query(TaskCB.filter(F.action == "done"))
async def cb_done(callback: CallbackQuery, callback_data: TaskCB) -> None:
    task = storage.mark_done(callback.from_user.id, callback_data.task_id)
    if task is None:
        await callback.answer("Завдання не знайдено", show_alert=True)
        return
    await callback.message.edit_text(
        render(task), reply_markup=task_actions(task.id, task.done)
    )
    await callback.answer("Виконано!")


@router.callback_query(TaskCB.filter(F.action == "delete"))
async def cb_delete(callback: CallbackQuery, callback_data: TaskCB) -> None:
    storage.delete(callback.from_user.id, callback_data.task_id)
    await callback.message.edit_text("🗑 Завдання видалено")
    await callback.answer()


# ---------- очищення ----------
@router.message(F.text == BTN_CLEAR)
async def clear_tasks(message: Message) -> None:
    storage.clear(message.from_user.id)
    await message.answer("Список очищено 🧹")
