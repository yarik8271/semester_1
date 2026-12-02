from decorators import introspection


@introspection
def add(a, b):
    return a + b


@introspection
def greet(name):
    return f"Привіт, {name}!"


if name == "main":
    print("Результат:", add(3, 5))
    print("Результат:", greet("Ярослав"))