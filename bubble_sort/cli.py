from .core import bubble_sort
from .defaults import DEMO_VALUES


def _sorted_demo_values() -> list[int]:
    values = list(DEMO_VALUES)
    bubble_sort(values)
    return values


def main() -> None:
    print(_sorted_demo_values())
