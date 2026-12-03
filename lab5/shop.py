# shop.py - продаж зілль
from data import POTIONS


def sell_potions(potions):
    """Продає всі зілля, повертає зароблені гроші."""
    earned = 0
    try:
        prices = {}
        for potion in POTIONS:
            prices[potion["name"]] = potion["price"]
        for name, count in potions.items():
            earned += prices[name] * count
        potions.clear()
    except KeyError:
        print("Невідоме зілля в інвентарі!")
    except Exception as error:
        print("Помилка продажу:", error)
    return earned
