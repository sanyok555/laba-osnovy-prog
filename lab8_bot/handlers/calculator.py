# Роутер 3: калькулятор вартості поїздки

from aiogram import F, Router
from aiogram.types import Message

from data import user_data
from keyboards import main_menu

router = Router()


# Переводить текст у додатне число, інакше повертає None
def to_number(text):
    try:
        number = float(text.replace(",", "."))
    except ValueError:
        return None

    if 0 < number <= 100000:
        return number
    return None


# Повертає літри пального та вартість поїздки
def calculate(distance, consumption, price):
    liters = distance * consumption / 100
    cost = liters * price
    return liters, cost


# Чи користувач зараз користується калькулятором
def is_calculating(message: Message):
    return message.from_user.id in user_data


@router.message(F.text == "Калькулятор пального")
async def start_calculator(message: Message):
    user_data[message.from_user.id] = []
    await message.answer("Введіть відстань у км (або /cancel для виходу):")


@router.message(is_calculating)
async def get_numbers(message: Message):
    user_id = message.from_user.id
    number = None
    if message.text:  # фото чи стікер не мають тексту
        number = to_number(message.text)

    if number is None:
        await message.answer("Потрібне число від 0 до 100000. Спробуйте ще раз:")
        return

    values = user_data[user_id]
    values.append(number)

    if len(values) == 1:
        await message.answer("Введіть витрату пального (л на 100 км):")
    elif len(values) == 2:
        await message.answer("Введіть ціну одного літра (грн):")
    else:
        liters, cost = calculate(values[0], values[1], values[2])
        user_data.pop(user_id)
        await message.answer(
            f"Потрібно пального: {liters:.2f} л\n"
            f"Вартість поїздки: {cost:.2f} грн",
            reply_markup=main_menu(),
        )
