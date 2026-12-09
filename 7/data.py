NOUNS = ["Корінь", "Пелюстка", "Листок", "Гриб", "Кристал", "Пір'я", "Луска",
         "Кістка", "Мох", "Насіння", "Кора", "Смола", "Пилок", "Ягода",
         "Кіготь", "Ікло", "Слиз", "Попіл", "Камінь", "Роса"]
PLACES = ["з болота", "з гір", "з лісу", "з печери", "з пустелі",
          "з озера", "з вулкана", "з тундри", "з джунглів", "з руїн"]
LEVELS = ["Слабке", "Звичайне", "Сильне", "Велике", "Легендарне"]
EFFECTS = ["лікування", "сили", "швидкості", "невидимості", "мани",
           "удачі", "захисту", "сну", "вогню", "холоду"]


def create_ingredients():
    try:
        ingredients = []
        for noun in NOUNS:
            for place in PLACES:
                ingredients.append(noun + " " + place)
        return ingredients
    except Exception as error:
        print("Помилка:", error)
        return []


def create_potions():
    try:
        potions = []
        for level in range(5):
            for effect in EFFECTS:
                potions.append({"name": LEVELS[level] + " зілля " + effect,
                                "price": 10 + level * 5})
        return potions
    except Exception as error:
        print("Помилка:", error)
        return []
