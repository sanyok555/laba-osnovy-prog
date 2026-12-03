# crafting.py - варіння зілль
from data import POTIONS, POTION_SLOTS, POTION_STACK
from inventory import add_item, count_plant, remove_plant
from utils import ask_number


def get_craftable(ingredients):
    """Список зілль, які можна зварити з наявних інгредієнтів."""
    result = []
    try:
        for potion in POTIONS:
            first, second = potion["plants"]
            if count_plant(ingredients, first) >= 1 and count_plant(ingredients, second) >= 1:
                result.append(potion)
    except Exception as error:
        print("Помилка пошуку рецептів:", error)
    return result


def craft_potion(ingredients, potions):
    try:
        craftable = get_craftable(ingredients)
        if len(craftable) == 0:
            print("Не вистачає інгредієнтів ні на одне зілля!")
            return
        print("\nМожна зварити:")
        for i, potion in enumerate(craftable, 1):
            print(str(i) + ". " + potion["name"] + " (" + potion["plants"][0] +
                  " + " + potion["plants"][1] + ") ціна " + str(potion["price"]))
        choice = ask_number("Номер зілля (0 - назад): ", 0, len(craftable))
        if choice == 0:
            return
        potion = craftable[choice - 1]
        if add_item(potions, potion["name"], 1, POTION_STACK, POTION_SLOTS) == 0:
            print("Інвентар зілль повний!")
            return
        remove_plant(ingredients, potion["plants"][0])
        remove_plant(ingredients, potion["plants"][1])
        print("Ти зварив: " + potion["name"])
    except Exception as error:
        print("Помилка варіння:", error)
