# Роутер 2: каталог автомобілів

from aiogram import F, Router
from aiogram.types import Message

from data import CARS, user_data
from keyboards import catalog_menu

router = Router()


@router.message(F.text == "Каталог авто")
async def show_catalog(message: Message):
    user_data.pop(message.from_user.id, None)
    await message.answer("Оберіть тип кузова:", reply_markup=catalog_menu())


# Спрацьовує, якщо текст повідомлення є ключем словника CARS
@router.message(F.text.in_(CARS))
async def show_cars(message: Message):
    user_data.pop(message.from_user.id, None)
    text = message.text + ":\n"
    number = 1
    for car in CARS[message.text]:
        text += f"{number}. {car}\n"
        number += 1
    await message.answer(text)
