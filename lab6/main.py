# main.py - запуск: python main.py
from functions import get_even_numbers, get_long_words, get_squares, get_sum


def main():
    try:
        numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        words = ["сонце", "ліс", "алхімік", "зілля", "гра", "інгредієнт"]

        print("Кількість парних чисел:", get_even_numbers(numbers))
        print("Кількість довгих слів:", get_long_words(words, 4))
        print("Кількість квадратів:", get_squares(5))
        print("Сума (не список):", get_sum(numbers))

        print("Перевірка помилки:", get_squares("abc"))
    except Exception as error:
        print("Критична помилка:", error)


main()
