import json
import os
import random

DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "ingredients.json")

def load_ingredients():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list) or len(data) < 200:
            raise ValueError("У базі має бути щонайменше 200 інгредієнтів.")
        return data
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Помилка завантаження інгредієнтів: {error}")
        return []

def get_daily_ingredients(inventory, amount=5):
    try:
        pool = load_ingredients()
        if not pool:
            return
        # П'ять різних видів компонентів на початку кожного дня.
        picks = random.sample(pool, min(amount, len(pool)))
        print("\nСьогодні ви знайшли:")
        for item in picks:
            quantity = random.randint(1, 3)
            print(f"- {item['name']} x{quantity} ({item['rarity']})")
            inventory.add_ingredient(item["name"], quantity)
    except (ValueError, KeyError, TypeError) as error:
        print(f"Помилка отримання інгредієнтів: {error}")
