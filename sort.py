from collections.abc import MutableSequence
from typing import Any, Protocol, TypeVar


class SupportsGreaterThan(Protocol):
    def __gt__(self, other: Any) -> bool:
        ...


T = TypeVar("T", bound=SupportsGreaterThan)


def bubble_sort(values: MutableSequence[T]) -> None:
    """Sort values in place using bubble sort."""
    length = len(values)

    for i in range(length):
        swapped = False
        for j in range(length - i - 1):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break


def bubbleSort(arr: MutableSequence[T]) -> None:
    """Compatibility wrapper for the original camelCase function name."""
    bubble_sort(arr)


def main() -> None:
    values = [64, 34, 25, 12, 22, 11, 90]
    bubble_sort(values)
    print(values)


if __name__ == "__main__":
    main()
