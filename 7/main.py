from data import create_ingredients, create_potions
from inventory import show_inventory
from brewing import brew
from day import start_day, end_day
from ending import check_ending


def main():
    try:
        ingredients = create_ingredients()
        potions = create_potions()
        player = {"gold": 0, "day": 1, "ingredients": [], "potions": []}
        start_day(player, ingredients)

        while True:
            print("\nДень", player["day"], "Золото", player["gold"])
            print("Зілля:")
            show_inventory(player["potions"])
            print("Інгредієнти:")
            show_inventory(player["ingredients"])
            choice = input("1-Зварити 2-Кінець дня: ")
            if choice == "1":
                brew(player, ingredients, potions)
            elif choice == "2":
                end_day(player, potions)
                if check_ending(player):
                    break
                start_day(player, ingredients)
    except Exception as error:
        print("Помилка:", error)


main()
