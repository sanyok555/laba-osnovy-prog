from potions import load_potions

def sell_potions(inventory, player):
    try:
        catalog = {item["name"]: item for item in load_potions()}
        if not inventory.potions:
            print("Немає зіль для продажу.")
            return
        print("\n=== КРАМНИЦЯ ===")
        items = list(inventory.potions.items())
        for index, (name, quantity) in enumerate(items, start=1):
            price = catalog.get(name, {}).get("price", 1)
            print(f"{index}. {name} x{quantity} — {price} золота за од.")
        print("0. Продати всі зілля")
        choice = input("Ваш вибір: ").strip()
        if choice == "0":
            total = 0
            for name, quantity in list(inventory.potions.items()):
                price = catalog.get(name, {}).get("price", 1)
                total += price * quantity
                inventory.remove_potion(name, quantity)
            player.add_gold(total)
            player.total_sold += total
            print(f"Усе продано за {total} золота.")
            return
        index = int(choice) - 1
        if index < 0 or index >= len(items):
            raise IndexError("Неправильний номер.")
        name, quantity = items[index]
        amount_text = input(f"Скільки продати? (1-{quantity}): ").strip()
        amount = int(amount_text)
        if amount < 1 or amount > quantity:
            raise ValueError("Некоректна кількість.")
        price = catalog.get(name, {}).get("price", 1)
        if inventory.remove_potion(name, amount):
            earned = price * amount
            player.add_gold(earned)
            player.total_sold += earned
            print(f"Продано {amount} од. за {earned} золота.")
    except ValueError as error:
        print(f"Невірне введення: {error}")
    except IndexError as error:
        print(error)
    except (KeyError, TypeError) as error:
        print(f"Помилка крамниці: {error}")
