# Налаштування: токен читається з файлу .env, тому в коді його немає

import os


def load_token():
    # Шлях до .env поруч із цим файлом
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")

    try:
        with open(path, "r", encoding="utf-8-sig") as file:
            for line in file:
                line = line.strip()
                if line.startswith("BOT_TOKEN="):
                    token = line.split("=", 1)[1].strip()
                    if token != "" and token != "встав_сюди_свій_токен":
                        return token
    except FileNotFoundError:
        print("Немає файлу .env. Створіть його за зразком .env.example")
        raise SystemExit

    print("У файлі .env не вказано BOT_TOKEN")
    raise SystemExit


BOT_TOKEN = load_token()
