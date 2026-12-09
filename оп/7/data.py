# Створення пулу інгредієнтів (200) і зілль (50)

NOUNS = ["Корінь", "Пелюстка", "Листок", "Гриб", "Кристал", "Пір'я", "Луска",
         "Кістка", "Мох", "Насіння", "Кора", "Смола", "Пилок", "Ягода",
         "Кіготь", "Ікло", "Слиз", "Попіл", "Камінь", "Роса"]

PLACES = ["з болота", "з гір", "з лісу", "з печери", "з пустелі",
          "з озера", "з вулкана", "з тундри", "з джунглів", "з руїн"]

EFFECTS = ["лікування", "сили", "швидкості", "невидимості", "мани",
           "удачі", "захисту", "сну", "вогню", "холоду"]

LEVELS = ["Слабке", "Звичайне", "Сильне", "Велике", "Легендарне"]


def create_ingredients():
    # 20 назв * 10 місць = 200 різних інгредієнтів
    try:
        ingredients = []
        for noun in NOUNS:
            for place in PLACES:
                ingredients.append(noun + " " + place)
        return ingredients
    except Exception as error:
        print("Помилка створення інгредієнтів:", error)
        return []


def create_potions(ingredients):
    # 5 рівнів * 10 ефектів = 50 зілль
    # кожне зілля потребує 4 інгредієнти
    try:
        potions = []
        number = 0
        for level in range(len(LEVELS)):
            for effect in EFFECTS:
                potion = {
                    "name": LEVELS[level] + " зілля " + effect,
                    "recipe": ingredients[number * 4: number * 4 + 4],
                    "price": 20 + level * 5,
                }
                potions.append(potion)
                number += 1
        return potions
    except Exception as error:
        print("Помилка створення зілль:", error)
        return []
