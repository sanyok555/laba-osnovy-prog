# decorators.py - тут лежить декоратор

def return_length(func):
    """Якщо функція повертає список - повертаємо його довжину."""
    def wrapper(*args, **kwargs):
        try:
            result = func(*args, **kwargs)
            if type(result) == list:
                return len(result)
            return result
        except Exception as error:
            print("Помилка у функції " + func.__name__ + ":", error)
            return None
    return wrapper
