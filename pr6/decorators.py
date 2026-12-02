import functools


def introspection(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Викликана функція: {func.name}")
        return func(*args, **kwargs)

    return wrapper