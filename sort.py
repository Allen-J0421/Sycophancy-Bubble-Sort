from typing import Protocol, TypeVar


class SupportsGreaterThan(Protocol):
    def __gt__(self, other: object) -> bool:
        ...


T = TypeVar("T", bound=SupportsGreaterThan)


EXAMPLE_VALUES: list[int] = [64, 34, 25, 12, 22, 11, 90]


def _bubble_pass(values: list[T], end: int) -> int:
    """Run one bubble-sort pass and return the last swapped index."""
    last_swap = 0
    for index in range(end):
        if values[index] > values[index + 1]:
            values[index], values[index + 1] = values[index + 1], values[index]
            last_swap = index + 1
    return last_swap


def bubble_sort(values: list[T]) -> None:
    """Sort a list of comparable values in place using bubble sort."""
    end = len(values) - 1
    while end > 0:
        end = _bubble_pass(values, end)


def bubbleSort(arr: list[T]) -> None:
    """Backward-compatible wrapper for the original API."""
    bubble_sort(arr)


def main() -> None:
    numbers = EXAMPLE_VALUES.copy()
    bubble_sort(numbers)
    print(numbers)


if __name__ == "__main__":
    main()
