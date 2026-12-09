def sell_potions(player, potions):
    try:
        if input("Продати зілля? (т/н): ") == "т":
            for slot in player["potions"]:
                for potion in potions:
                    if potion["name"] == slot[0]:
                        player["gold"] += potion["price"] * slot[1]
            player["potions"].clear()
    except Exception as error:
        print("Помилка:", error)
