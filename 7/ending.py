from config import GOAL_GOLD, MAX_DAYS


def check_ending(player):
    try:
        if player["gold"] >= GOAL_GOLD:
            print("ПЕРЕМОГА! Ви заробили", GOAL_GOLD, "золота")
            return True
        if player["day"] > MAX_DAYS:
            print("ПРОГРАШ! За", MAX_DAYS, "днів не зібрано", GOAL_GOLD, "золота")
            return True
        return False
    except Exception as error:
        print("Помилка:", error)
        return True
