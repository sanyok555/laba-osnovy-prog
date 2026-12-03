# utils.py - допоміжні функції введення

def ask_number(text, low, high):
    """Питає число від low до high, поки не введуть правильно."""
    while True:
        try:
            number = int(input(text))
            if number < low or number > high:
                raise ValueError
            return number
        except ValueError:
            print("Помилка! Введи ціле число від", low, "до", high)
