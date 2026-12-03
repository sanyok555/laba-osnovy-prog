# inventory.py - робота з інвентарем (словник {назва: кількість})

def slots_used(inv, stack):
    """Скільки слотів зайнято."""
    total = 0
    try:
        for count in inv.values():
            total += (count + stack - 1) // stack
    except Exception as error:
        print("Помилка підрахунку слотів:", error)
    return total


def add_item(inv, name, amount, stack, max_slots):
    """Додає предмети, повертає скільки реально додано."""
    added = 0
    try:
        for _ in range(amount):
            count = inv.get(name, 0)
            # потрібен новий слот, а вільних немає
            if count % stack == 0 and slots_used(inv, stack) >= max_slots:
                break
            inv[name] = count + 1
            added += 1
    except Exception as error:
        print("Помилка додавання:", error)
    return added


def remove_item(inv, name, amount):
    """Забирає предмети. True - вдалося."""
    try:
        if inv.get(name, 0) < amount:
            return False
        inv[name] -= amount
        if inv[name] == 0:
            del inv[name]
        return True
    except Exception as error:
        print("Помилка видалення:", error)
        return False


def count_plant(inv, plant):
    """Скільки інгредієнтів певної рослини (з будь-яких місць)."""
    total = 0
    try:
        for name, count in inv.items():
            if name.split()[0] == plant:
                total += count
    except Exception as error:
        print("Помилка:", error)
    return total


def remove_plant(inv, plant):
    """Забирає 1 інгредієнт цієї рослини."""
    try:
        for name in list(inv.keys()):
            if name.split()[0] == plant:
                return remove_item(inv, name, 1)
    except Exception as error:
        print("Помилка:", error)
    return False


def show_inventory(inv, stack, max_slots, title):
    try:
        print("\n=== " + title + " (" + str(slots_used(inv, stack)) +
              "/" + str(max_slots) + " слотів) ===")
        if len(inv) == 0:
            print("  порожньо")
        for name, count in inv.items():
            print("  " + name + " x" + str(count))
    except Exception as error:
        print("Помилка показу інвентаря:", error)
