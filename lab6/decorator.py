from functools import wraps

def list_length_decorator(func):
    """Замість списку повертає його довжину."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if not isinstance(result, list):
            raise TypeError("Декорована функція повинна повертати список.")
        return len(result)
    return wrapper
