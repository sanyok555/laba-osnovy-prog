from player import Player
from inventory import Inventory
from ingredients import get_daily_ingredients
from crafting import craft_potion
from shop import sell_potions
from potions import show_potion_catalog

class Game:
    def __init__(self):
        self.player = Player()
        self.inventory = Inventory()

    def show_status(self):
        print("\n" + "=" * 48)
        print(f"ДЕНЬ {self.player.day}/{self.player.max_days} | Золото: {self.player.gold}")
        print(f"Продажі за гру: {self.player.total_sold}")
        print(f"Легендарне зілля: {'створено' if self.player.legendary_created else 'ще ні'}")
        print("=" * 48)

    def daily_menu(self):
        while True:
            self.show_status()
            print("1. Переглянути інгредієнти")
            print("2. Переглянути зілля")
            print("3. Створити зілля")
            print("4. Продати зілля")
            print("5. Переглянути всі рецепти")
            print("6. Завершити день")
            print("0. Вийти з гри")
            try:
                choice = input("Оберіть дію: ").strip()
                if choice == "1":
                    self.inventory.show_ingredients()
                elif choice == "2":
                    self.inventory.show_potions()
                elif choice == "3":
                    craft_potion(self.inventory, self.player)
                elif choice == "4":
                    sell_potions(self.inventory, self.player)
                elif choice == "5":
                    show_potion_catalog()
                elif choice == "6":
                    return True
                elif choice == "0":
                    return False
                else:
                    print("Такої команди немає. Спробуйте ще раз.")
            except (EOFError, KeyboardInterrupt):
                print("\nВихід із гри.")
                return False
            except Exception as error:
                print(f"Неочікувана помилка меню: {error}")

    def run(self):
        print("=" * 48)
        print(" ALchemist: THE LAST POTION ")
        print("Ви — алхімік. Відновіть крамницю за 30 днів!")
        print("Мета: 10 000 золота та створення Зілля безсмертя.")
        print("=" * 48)
        while not self.player.is_game_over():
            get_daily_ingredients(self.inventory, 5)
            should_continue = self.daily_menu()
            if not should_continue:
                print("Дякуємо за гру!")
                return
            if self.player.is_victory():
                print("\nВИ ПЕРЕМОГЛИ! Ви стали легендарним алхіміком королівства!")
                return
            self.player.next_day()

        if self.player.is_victory():
            print("\nВИ ПЕРЕМОГЛИ! Ваша алхімічна крамниця стала найвідомішою!")
        else:
            print("\nГРУ ЗАВЕРШЕНО — ПОРАЗКА.")
            print("Минуло 30 днів, але ви не виконали обидві умови:")
            print("- накопичити 10 000 золота;")
            print("- створити Зілля безсмертя.")
            print(f"Ваш результат: {self.player.gold} золота.")
