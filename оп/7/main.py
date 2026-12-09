# Головний файл гри "Алхімік"

from config import START_GOLD, GOAL_GOLD, MAX_DAYS, RENT, POTION_SLOTS, INGREDIENT_SLOTS
from data import create_ingredients, create_potions
from inventory import show_inventory
from brewing import show_recipes, brew
from shop import buy_ingredient
from day import start_day, end_day
from ending import check_ending
from input_utils import read_int


def show_menu(player):
    try:
        print("\nДень " + str(player["day"]) + "/" + str(MAX_DAYS) + " | Золото: " + str(player["gold"]))
        print("1. Інвентар")
        print("2. Рецепти")
        print("3. Зварити зілля")
        print("4. Купити інгредієнт")
        print("5. Закінчити день")
        print("0. Вийти")
    except Exception as error:
        print("Помилка меню:", error)


def main():
    try:
        ingredients = create_ingredients()
        potions = create_potions(ingredients)
        player = {
            "gold": START_GOLD,
            "day": 1,
            "ingredients": [],
            "potions": [],
            "bought_today": 0,
        }

        print("Ви - алхімік. Зберіть " + str(GOAL_GOLD) + " золота за " + str(MAX_DAYS) + " днів.")
        print("Щодня оренда " + str(RENT) + " золота.")
        start_day(player, ingredients)

        while True:
            show_menu(player)
            choice = read_int("Ваш вибір: ")
            if choice == 1:
                show_inventory("Зілля", player["potions"], POTION_SLOTS)
                show_inventory("Інгредієнти", player["ingredients"], INGREDIENT_SLOTS)
            elif choice == 2:
                show_recipes(player, potions)
            elif choice == 3:
                brew(player, potions)
            elif choice == 4:
                buy_ingredient(player, ingredients)
            elif choice == 5:
                end_day(player, potions)
                if check_ending(player):
                    break
                start_day(player, ingredients)
            elif choice == 0:
                print("До побачення!")
                break
            else:
                print("Немає такого пункту.")
    except KeyboardInterrupt:
        print("\nГру перервано.")
    except Exception as error:
        print("Помилка гри:", error)


main()
