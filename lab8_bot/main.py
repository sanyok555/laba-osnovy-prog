# Лабораторна робота 8. Телеграм-бот "Автомобілі" (aiogram 3)
# Головний файл: створює бота, підключає роутери та запускає його

import asyncio

from aiogram import Bot, Dispatcher

from config import BOT_TOKEN
from handlers import start, catalog, calculator, other


async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Порядок важливий: other ловить усе інше, тому він останній
    dp.include_router(start.router)
    dp.include_router(catalog.router)
    dp.include_router(calculator.router)
    dp.include_router(other.router)

    print("Бот запущений. Щоб зупинити, натисніть Ctrl+C")
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот зупинений")
