# Початок і кінець ігрового дня

import random
from config import DAILY_INGREDIENTS, INGREDIENT_SLOTS, INGREDIENT_STACK, RENT
from inventory import add_item
from shop import sell_potions


def start_day(player, ingredients):
    try:
        print("\n===== ДЕНЬ " + str(player["day"]) + " =====")
        player["bought_today"] = 0
        print("Ви отримали інгредієнти:")
        for i in range(DAILY_INGREDIENTS):
            name = random.choice(ingredients)
            if add_item(player["ingredients"], name, 1, INGREDIENT_SLOTS, INGREDIENT_STACK):
                print("  + " + name)
            else:
                print("  немає місця для: " + name)
    except Exception as error:
        print("Помилка початку дня:", error)


def end_day(player, potions):
    try:
        print("\n--- Кінець дня ---")
        sell_potions(player, potions)
        player["gold"] -= RENT
        print("Сплачено оренду: " + str(RENT) + ". Золото: " + str(player["gold"]))
        player["day"] += 1
    except Exception as error:
        print("Помилка кінця дня:", error)
