from .core import bubble_sort


_DEMO_VALUES = (64, 34, 25, 12, 22, 11, 90)


def main() -> None:
    values = list(_DEMO_VALUES)
    bubble_sort(values)
    print(values)
