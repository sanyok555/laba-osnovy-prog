from decorator import list_length_decorator

@list_length_decorator
def get_fruits():
    """Функція повертає список фруктів."""
    return ["яблуко", "банан", "апельсин", "груша", "слива"]

def main():
    try:
        result = get_fruits()
        print("Результат роботи декорованої функції:", result)
    except TypeError as error:
        print("Помилка:", error)

if __name__ == "__main__":
    main()
