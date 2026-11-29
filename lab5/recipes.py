from potions import load_potions

def get_recipes():
    try:
        return load_potions()
    except Exception as error:
        print(f"Не вдалося отримати рецепти: {error}")
        return []
