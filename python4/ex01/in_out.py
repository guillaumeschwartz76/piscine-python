def square(x: int | float) -> int | float:
    """return le carre"""
    return x * x


def pow(x: int | float) -> int | float:
    """return l'expodentiel du nombre par le nombre"""
    return x**x


def outer(x: int | float, function) -> object:
    """utilise la closure"""
    try:
        assert x is not None and function is not None, "parameters obligatoir"
        assert type(x) is int or type(x) is float, "x must be int or float"
    except AssertionError as e:
        raise AssertionError({e})
    count = x

    def inner() -> float:
        nonlocal count
        count = function(count)
        return count
    return inner


def main():
    return 0


if __name__ == '__main__':
    main()
