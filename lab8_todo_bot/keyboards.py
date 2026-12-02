from aiogram.filters.callback_data import CallbackData
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)
from aiogram.utils.keyboard import InlineKeyboardBuilder

BTN_ADD = "➕ Додати завдання"
BTN_LIST = "📋 Мої завдання"
BTN_CLEAR = "🗑 Очистити все"


class TaskCB(CallbackData, prefix="task"):
    action: str  # "done" або "delete"
    task_id: int


def main_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=BTN_ADD), KeyboardButton(text=BTN_LIST)],
            [KeyboardButton(text=BTN_CLEAR)],
        ],
        resize_keyboard=True,
    )


def task_actions(task_id: int, done: bool) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    if not done:
        builder.button(text="✅ Виконано", callback_data=TaskCB(action="done", task_id=task_id))
    builder.button(text="❌ Видалити", callback_data=TaskCB(action="delete", task_id=task_id))
    builder.adjust(2)
    return builder.as_markup()
