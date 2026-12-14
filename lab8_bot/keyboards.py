# Клавіатури (кнопки) бота

from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

from data import CARS


def main_menu():
    buttons = [
        [KeyboardButton(text="Каталог авто"), KeyboardButton(text="Калькулятор пального")],
        [KeyboardButton(text="Допомога")],
    ]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)


def catalog_menu():
    buttons = []
    for body_type in CARS:
        buttons.append([KeyboardButton(text=body_type)])
    buttons.append([KeyboardButton(text="Назад")])
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)
