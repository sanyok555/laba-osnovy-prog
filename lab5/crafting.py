from recipes import get_recipes

def craft_potion(inventory, player):
    try:
        recipes = get_recipes()
        if not recipes:
            print("Рецепти недоступні.")
            return
        print("\n=== АЛХІМІЧНА КНИГА ===")
        for index, potion in enumerate(recipes, start=1):
            ingredients = ", ".join(
                f"{name} x{amount}" for name, amount in potion["ingredients"].items()
            )
            print(f"{index}. {potion['name']} | {ingredients}")
        choice = input("Номер рецепта (0 — назад): ").strip()
        if choice == "0":
            return
        index = int(choice) - 1
        if index < 0 or index >= len(recipes):
            raise IndexError("Такого рецепта немає.")
        potion = recipes[index]
        if not inventory.has_ingredients(potion["ingredients"]):
            print("Не вистачає потрібних інгредієнтів.")
            return
        if potion["name"] not in inventory.potions and len(inventory.potions) >= inventory.POTION_SLOTS:
            print("Немає вільного слота для нового виду зілля.")
            return
        if inventory.potions.get(potion["name"], 0) >= inventory.POTION_STACK:
            print("Стек цього зілля вже повний.")
            return
        if inventory.remove_ingredients(potion["ingredients"]):
            if inventory.add_potion(potion["name"], 1):
                print(f"Успіх! Ви створили: {potion['name']}.")
                if potion["name"] == "Зілля безсмертя":
                    player.legendary_created = True
                    print("Ви створили легендарне зілля безсмертя!")
    except ValueError:
        print("Введіть ціле число.")
    except IndexError as error:
        print(error)
    except (KeyError, TypeError) as error:
        print(f"Помилка рецепта: {error}")
