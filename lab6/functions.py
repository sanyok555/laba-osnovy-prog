# Функція, яку декоруємо

from decorator import return_length


@return_length
def get_numbers(text):
    """Перетворює рядок із числами через пробіл на список."""
    numbers = []
    for item in text.split():
        numbers.append(item)
    return numbers
