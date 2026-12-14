# Декоратор: замість самого списку повертає його довжину

from functools import wraps


def return_length(func):
    @wraps(func)  # зберігає ім'я та опис функції, яку декоруємо
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)  # отримуємо список від функції
        return len(result)

    return wrapper
