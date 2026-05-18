from collections.abc import MutableSequence
from typing import Any, Protocol, TypeVar


class SupportsGreaterThan(Protocol):
    def __gt__(self, other: Any) -> bool:
        ...


T = TypeVar("T", bound=SupportsGreaterThan)


DEMO_VALUES = (64, 34, 25, 12, 22, 11, 90)


def bubble_sort(values: MutableSequence[T]) -> None:
    """Sort values in place using bubble sort."""
    for pass_end in range(len(values) - 1, 0, -1):
        swapped = False
        for current in range(pass_end):
            next_index = current + 1
            if values[current] > values[next_index]:
                values[current], values[next_index] = (
                    values[next_index],
                    values[current],
                )
                swapped = True

        if not swapped:
            break


def bubbleSort(arr: MutableSequence[T]) -> None:
    """Compatibility wrapper for the original camelCase function name."""
    bubble_sort(arr)


def main() -> None:
    values = list(DEMO_VALUES)
    bubble_sort(values)
    print(values)


if __name__ == "__main__":
    main()
