import random
from config import DAILY_INGREDIENTS, INGREDIENT_SLOTS, INGREDIENT_STACK
from inventory import add_item
from shop import sell_potions


def start_day(player, ingredients):
    try:
        for i in range(DAILY_INGREDIENTS):
            add_item(player["ingredients"], random.choice(ingredients), INGREDIENT_SLOTS, INGREDIENT_STACK)
    except Exception as error:
        print("Помилка:", error)


def end_day(player, potions):
    try:
        sell_potions(player, potions)
        player["day"] += 1
    except Exception as error:
        print("Помилка:", error)
