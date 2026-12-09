def add_item(slots, name, max_slots, stack):
    try:
        for slot in slots:
            if slot[0] == name and slot[1] < stack:
                slot[1] += 1
                return True
        if len(slots) < max_slots:
            slots.append([name, 1])
            return True
        return False
    except Exception as error:
        print("Помилка:", error)
        return False


def remove_item(slots, index):
    try:
        slots[index][1] -= 1
        if slots[index][1] == 0:
            slots.pop(index)
    except Exception as error:
        print("Помилка:", error)


def show_inventory(slots):
    try:
        for i in range(len(slots)):
            print(i + 1, slots[i][0], "x", slots[i][1])
    except Exception as error:
        print("Помилка:", error)
