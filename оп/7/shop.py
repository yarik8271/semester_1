# Купівля інгредієнтів і продаж зілль

from config import INGREDIENT_SLOTS, INGREDIENT_STACK, INGREDIENT_PRICE, DAILY_BUY_LIMIT
from inventory import add_item
from input_utils import read_int


def show_ingredients(ingredients):
    try:
        print("\nІНГРЕДІЄНТИ (ціна " + str(INGREDIENT_PRICE) + "):")
        for i in range(len(ingredients)):
            print(str(i + 1) + ". " + ingredients[i])
    except Exception as error:
        print("Помилка показу інгредієнтів:", error)


def buy_ingredient(player, ingredients):
    try:
        if player["bought_today"] >= DAILY_BUY_LIMIT:
            print("Сьогодні більше не можна купувати.")
            return
        if player["gold"] < INGREDIENT_PRICE:
            print("Не вистачає золота.")
            return

        show_ingredients(ingredients)
        number = read_int("Номер інгредієнта (1-" + str(len(ingredients)) + "): ")
        if number < 1 or number > len(ingredients):
            print("Немає такого інгредієнта.")
            return

        name = ingredients[number - 1]
        if add_item(player["ingredients"], name, 1, INGREDIENT_SLOTS, INGREDIENT_STACK):
            player["gold"] -= INGREDIENT_PRICE
            player["bought_today"] += 1
            print("Куплено: " + name)
        else:
            print("Інвентар інгредієнтів заповнений!")
    except Exception as error:
        print("Помилка купівлі:", error)


def sell_potions(player, potions):
    try:
        if len(player["potions"]) == 0:
            print("Немає зілль для продажу.")
            return
        answer = input("Продати всі зілля? (т/н): ")
        if answer != "т":
            return

        earned = 0
        for slot in player["potions"]:
            for potion in potions:
                if potion["name"] == slot[0]:
                    earned += potion["price"] * slot[1]
        player["potions"].clear()
        player["gold"] += earned
        print("Отримано золота: " + str(earned))
    except Exception as error:
        print("Помилка продажу:", error)
