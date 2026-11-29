class Player:
    def __init__(self, name="Алхімік"):
        self.name = name
        self.gold = 100
        self.day = 1
        self.max_days = 30
        self.legendary_created = False
        self.total_sold = 0

    def add_gold(self, amount):
        try:
            amount = int(amount)
            if amount < 0:
                raise ValueError("Сума не може бути від'ємною.")
            self.gold += amount
        except (ValueError, TypeError) as error:
            print(f"Не вдалося додати золото: {error}")

    def next_day(self):
        self.day += 1

    def is_victory(self):
        return self.gold >= 10000 and self.legendary_created

    def is_game_over(self):
        return self.day > self.max_days
