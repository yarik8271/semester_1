from config import POTION_SLOTS, POTION_STACK
from inventory import add_item, remove_item


def brew(player, ingredients, potions):
    try:
        number = int(input("Номер інгредієнта: ")) - 1
        name = player["ingredients"][number][0]
        potion = potions[ingredients.index(name) // 4]
        if add_item(player["potions"], potion["name"], POTION_SLOTS, POTION_STACK):
            remove_item(player["ingredients"], number)
            print("Зварено:", potion["name"])
    except Exception as error:
        print("Помилка:", error)
