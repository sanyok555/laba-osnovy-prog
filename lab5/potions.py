import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "potions.json")

def load_potions():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list) or len(data) < 50:
            raise ValueError("У базі має бути щонайменше 50 зіль.")
        return data
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Помилка завантаження зіль: {error}")
        return []

def show_potion_catalog():
    try:
        for index, potion in enumerate(load_potions(), start=1):
            print(f"{index}. {potion['name']} — {potion['price']} золота")
            print(f"   {potion['description']}")
            print(f"   Рецепт: {', '.join(potion['ingredients'].keys())}")
    except (KeyError, TypeError) as error:
        print(f"Помилка каталогу: {error}")
