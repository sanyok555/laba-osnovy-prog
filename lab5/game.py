# game.py - правила гри: щоденні інгредієнти та кінцівка
import random
from data import INGREDIENTS, ING_SLOTS, ING_STACK, DAILY_INGREDIENTS, GOAL_GOLD, MAX_DAYS
from inventory import add_item


def give_daily_ingredients(ingredients):
    try:
        print("\nТи знайшов нові інгредієнти:")
        for _ in range(DAILY_INGREDIENTS):
            name = random.choice(INGREDIENTS)
            if add_item(ingredients, name, 1, ING_STACK, ING_SLOTS) == 1:
                print("  + " + name)
            else:
                print("  (немає місця) " + name + " загубився")
    except Exception as error:
        print("Помилка видачі інгредієнтів:", error)


def check_end(day, gold):
    """Повертає 'win', 'lose' або None (гра триває)."""
    try:
        if gold >= GOAL_GOLD:
            return "win"
        if day >= MAX_DAYS:
            return "lose"
    except TypeError:
        print("Помилка даних!")
    return None


def show_ending(result, gold):
    if result == "win":
        print("\nПЕРЕМОГА! Ти назбирав " + str(gold) + " золота.")
        print("Король призначив тебе головним алхіміком королівства!")
    else:
        print("\nПОРАЗКА. За " + str(MAX_DAYS) + " днів ти заробив лише " + str(gold) + " золота.")
        print("Лавку алхіміка довелось закрити за борги...")
