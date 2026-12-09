# Робота з інвентарем.
# Інвентар - це список слотів, кожен слот - [назва, кількість]


def free_space(slots, name, max_slots, stack):
    # скільки ще предметів name можна покласти
    try:
        space = (max_slots - len(slots)) * stack
        for slot in slots:
            if slot[0] == name:
                space += stack - slot[1]
        return space
    except Exception as error:
        print("Помилка перевірки місця:", error)
        return 0


def add_item(slots, name, amount, max_slots, stack):
    try:
        if free_space(slots, name, max_slots, stack) < amount:
            return False
        # спочатку доповнюємо слоти з таким самим предметом
        for slot in slots:
            if slot[0] == name and slot[1] < stack:
                put = min(stack - slot[1], amount)
                slot[1] += put
                amount -= put
        # решту кладемо в нові слоти
        while amount > 0:
            put = min(stack, amount)
            slots.append([name, put])
            amount -= put
        return True
    except Exception as error:
        print("Помилка додавання предмета:", error)
        return False


def count_item(slots, name):
    try:
        total = 0
        for slot in slots:
            if slot[0] == name:
                total += slot[1]
        return total
    except Exception as error:
        print("Помилка підрахунку:", error)
        return 0


def remove_item(slots, name, amount):
    try:
        if count_item(slots, name) < amount:
            return False
        for slot in slots:
            if slot[0] == name and amount > 0:
                take = min(slot[1], amount)
                slot[1] -= take
                amount -= take
        # видаляємо порожні слоти
        slots[:] = [slot for slot in slots if slot[1] > 0]
        return True
    except Exception as error:
        print("Помилка видалення предмета:", error)
        return False


def show_inventory(title, slots, max_slots):
    try:
        print("\n" + title + " (" + str(len(slots)) + "/" + str(max_slots) + " слотів):")
        if len(slots) == 0:
            print("  порожньо")
        for slot in slots:
            print("  " + slot[0] + " x" + str(slot[1]))
    except Exception as error:
        print("Помилка показу інвентаря:", error)
