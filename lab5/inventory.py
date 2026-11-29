class Inventory:
    POTION_SLOTS = 10
    INGREDIENT_SLOTS = 25
    POTION_STACK = 10
    INGREDIENT_STACK = 25

    def __init__(self):
        self.ingredients = {}  # назва: кількість
        self.potions = {}      # назва: кількість

    def add_ingredient(self, name, quantity=1):
        try:
            quantity = int(quantity)
            if quantity <= 0:
                raise ValueError("Кількість має бути більшою за нуль.")
            if name not in self.ingredients and len(self.ingredients) >= self.INGREDIENT_SLOTS:
                print("Інвентар інгредієнтів заповнений! Новий вид не помістився.")
                return False
            current = self.ingredients.get(name, 0)
            accepted = min(quantity, self.INGREDIENT_STACK - current)
            if accepted <= 0:
                print(f"Стек інгредієнта «{name}» уже повний.")
                return False
            self.ingredients[name] = current + accepted
            if accepted < quantity:
                print(f"До інвентарю помістилося лише {accepted} од. «{name}».")
            return True
        except (ValueError, TypeError) as error:
            print(f"Помилка додавання інгредієнта: {error}")
            return False

    def add_potion(self, name, quantity=1):
        try:
            quantity = int(quantity)
            if quantity <= 0:
                raise ValueError("Кількість має бути більшою за нуль.")
            if name not in self.potions and len(self.potions) >= self.POTION_SLOTS:
                print("Інвентар зіль заповнений!")
                return False
            current = self.potions.get(name, 0)
            accepted = min(quantity, self.POTION_STACK - current)
            if accepted <= 0:
                print(f"Стек зілля «{name}» уже повний.")
                return False
            self.potions[name] = current + accepted
            if accepted < quantity:
                print(f"Помістилося лише {accepted} од. зілля.")
            return True
        except (ValueError, TypeError) as error:
            print(f"Помилка додавання зілля: {error}")
            return False

    def has_ingredients(self, recipe):
        try:
            return all(self.ingredients.get(name, 0) >= amount
                       for name, amount in recipe.items())
        except (AttributeError, TypeError):
            return False

    def remove_ingredients(self, recipe):
        try:
            if not self.has_ingredients(recipe):
                raise ValueError("Недостатньо інгредієнтів.")
            for name, amount in recipe.items():
                self.ingredients[name] -= amount
                if self.ingredients[name] <= 0:
                    del self.ingredients[name]
            return True
        except (ValueError, TypeError, AttributeError) as error:
            print(f"Не вдалося використати інгредієнти: {error}")
            return False

    def remove_potion(self, name, quantity=1):
        try:
            quantity = int(quantity)
            if quantity <= 0 or self.potions.get(name, 0) < quantity:
                raise ValueError("Недостатньо зіль для продажу.")
            self.potions[name] -= quantity
            if self.potions[name] == 0:
                del self.potions[name]
            return True
        except (ValueError, TypeError) as error:
            print(f"Помилка продажу: {error}")
            return False

    def show_ingredients(self):
        print("\n=== ІНГРЕДІЄНТИ ===")
        if not self.ingredients:
            print("Поки що порожньо.")
        for name, count in self.ingredients.items():
            print(f"- {name}: {count}/{self.INGREDIENT_STACK}")
        print(f"Зайнято слотів: {len(self.ingredients)}/{self.INGREDIENT_SLOTS}")

    def show_potions(self):
        print("\n=== ЗІЛЛЯ ===")
        if not self.potions:
            print("Готових зіль поки немає.")
        for name, count in self.potions.items():
            print(f"- {name}: {count}/{self.POTION_STACK}")
        print(f"Зайнято слотів: {len(self.potions)}/{self.POTION_SLOTS}")
