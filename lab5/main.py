from game import Game

def main():
    try:
        game = Game()
        game.run()
    except KeyboardInterrupt:
        print("\nГру перервано. До нових зустрічей!")
    except Exception as error:
        print(f"Критична помилка запуску: {error}")

if __name__ == "__main__":
    main()
