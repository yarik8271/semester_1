# Безпечне введення числа


def read_int(text):
    while True:
        try:
            return int(input(text))
        except ValueError:
            print("Введіть ціле число!")
