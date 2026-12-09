# Рецепти і варіння зілль

from config import POTION_SLOTS, POTION_STACK
from inventory import add_item, count_item, remove_item, free_space
from input_utils import read_int


def show_recipes(player, potions):
    try:
        print("\nРЕЦЕПТИ:")
        for i in range(len(potions)):
            potion = potions[i]
            print(str(i + 1) + ". " + potion["name"] + " (ціна " + str(potion["price"]) + ")")
            for ingredient in potion["recipe"]:
                have = count_item(player["ingredients"], ingredient)
                print("     - " + ingredient + " [є: " + str(have) + "]")
    except Exception as error:
        print("Помилка показу рецептів:", error)


def brew(player, potions):
    try:
        number = read_int("Номер зілля (1-" + str(len(potions)) + "): ")
        if number < 1 or number > len(potions):
            print("Немає такого зілля.")
            return
        potion = potions[number - 1]

        # перевірка інгредієнтів
        for ingredient in potion["recipe"]:
            if count_item(player["ingredients"], ingredient) < 1:
                print("Не вистачає: " + ingredient)
                return

        # перевірка місця для зілля
        if free_space(player["potions"], potion["name"], POTION_SLOTS, POTION_STACK) < 1:
            print("Інвентар зілль заповнений!")
            return

        for ingredient in potion["recipe"]:
            remove_item(player["ingredients"], ingredient, 1)
        add_item(player["potions"], potion["name"], 1, POTION_SLOTS, POTION_STACK)
        print("Зварено: " + potion["name"])
    except Exception as error:
        print("Помилка варіння:", error)
