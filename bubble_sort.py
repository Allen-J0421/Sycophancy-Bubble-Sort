from __future__ import annotations

import argparse
from typing import Iterable, MutableSequence, Sequence, TypeVar

T = TypeVar("T")


def bubble_sort(values: MutableSequence[T]) -> None:
    """Sort `values` in-place using bubble sort."""

    n = len(values)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if values[j + 1] < values[j]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        if not swapped:
            break


def bubble_sorted(values: Iterable[T]) -> list[T]:
    """Return a new list containing `values` in ascending order."""

    result = list(values)
    bubble_sort(result)
    return result


def bubbleSort(values: MutableSequence[T]) -> None:
    bubble_sort(values)


DEFAULT_VALUES = [64, 34, 25, 12, 22, 11, 90]


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Bubble sort demo.")
    parser.add_argument(
        "values",
        nargs="*",
        type=int,
        help="Integers to sort (defaults to a built-in sample list).",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> None:
    args = parse_args(argv)
    values = args.values or DEFAULT_VALUES.copy()
    bubble_sort(values)
    print(values)


if __name__ == "__main__":
    main()
