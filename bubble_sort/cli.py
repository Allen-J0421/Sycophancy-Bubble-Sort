from .core import bubble_sort
from .defaults import DEMO_VALUES


def main() -> None:
    values = list(DEMO_VALUES)
    bubble_sort(values)
    print(values)
