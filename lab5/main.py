# main.py - головний файл, запускати його: python main.py
from data import (POTION_SLOTS, POTION_STACK, ING_SLOTS, ING_STACK,
                  GOAL_GOLD, MAX_DAYS)
from inventory import show_inventory
from crafting import craft_potion
from shop import sell_potions
from game import give_daily_ingredients, check_end, show_ending
from utils import ask_number


def play_day(day, gold, ingredients, potions):
    """Один ігровий день. Повертає золото (або -1, якщо вихід)."""
    print("\n########## ДЕНЬ " + str(day) + "/" + str(MAX_DAYS) + " | Золото: " +
          str(gold) + "/" + str(GOAL_GOLD) + " ##########")
    give_daily_ingredients(ingredients)
    while True:
        print("\n1 - Інгредієнти  2 - Зілля  3 - Варити  4 - Закінчити день  0 - Вийти")
        choice = ask_number("Твій вибір: ", 0, 4)
        if choice == 1:
            show_inventory(ingredients, ING_STACK, ING_SLOTS, "ІНГРЕДІЄНТИ")
        elif choice == 2:
            show_inventory(potions, POTION_STACK, POTION_SLOTS, "ЗІЛЛЯ")
        elif choice == 3:
            craft_potion(ingredients, potions)
        elif choice == 4:
            answer = input("Продати всі зілля? (т/н): ").lower()
            if answer == "т":
                earned = sell_potions(potions)
                gold += earned
                print("Продано! Зароблено: " + str(earned))
            return gold
        else:
            return -1


def main():
    try:
        gold = 0
        day = 1
        ingredients = {}
        potions = {}
        print("Ти - алхімік. Заробі " + str(GOAL_GOLD) + " золота за " +
              str(MAX_DAYS) + " днів!")
        while True:
            gold = play_day(day, gold, ingredients, potions)
            if gold == -1:
                print("Гру завершено.")
                break
            result = check_end(day, gold)
            if result is not None:
                show_ending(result, gold)
                break
            day += 1
    except KeyboardInterrupt:
        print("\nГру перервано.")
    except Exception as error:
        print("Критична помилка:", error)


main()
