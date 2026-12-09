# Кінцівка гри
# Мета: за 30 днів зібрати 500 золота, щоб викупити лабораторію у гільдії.

from config import GOAL_GOLD, MAX_DAYS


def check_ending(player):
    # повертає True, якщо гра закінчилась
    try:
        if player["gold"] >= GOAL_GOLD:
            print("\nПЕРЕМОГА! Ви зібрали " + str(player["gold"]) + " золота і викупили лабораторію.")
            print("Тепер ви - Магістр алхімії!")
            return True
        if player["gold"] < 0:
            print("\nПРОГРАШ! Ви не змогли сплатити оренду. Вас вигнали з лабораторії.")
            return True
        if player["day"] > MAX_DAYS:
            print("\nПРОГРАШ! " + str(MAX_DAYS) + " днів минуло, а золота замало. Гільдія забрала лабораторію.")
            return True
        return False
    except Exception as error:
        print("Помилка перевірки кінцівки:", error)
        return True
