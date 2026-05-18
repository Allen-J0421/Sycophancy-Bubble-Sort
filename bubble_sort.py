from __future__ import annotations

import argparse
from collections.abc import Callable, Iterable, MutableSequence, Sequence
from typing import Protocol, TypeVar, overload

class SupportsLessThan(Protocol):
    def __lt__(self, other: object, /) -> bool: ...


T = TypeVar("T")
C = TypeVar("C", bound=SupportsLessThan)
K = TypeVar("K", bound=SupportsLessThan)


@overload
def bubble_sort(
    values: MutableSequence[C], *, key: None = None, reverse: bool = False
) -> None: ...


@overload
def bubble_sort(values: MutableSequence[T], *, key: Callable[[T], K], reverse: bool = False) -> None: ...


def bubble_sort(
    values: MutableSequence[T], *, key: Callable[[T], K] | None = None, reverse: bool = False
) -> None:
    """Sort `values` in-place using bubble sort."""

    n = len(values)
    if key is None:
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                out_of_order = values[j + 1] < values[j]
                if reverse:
                    out_of_order = values[j] < values[j + 1]
                if out_of_order:
                    values[j], values[j + 1] = values[j + 1], values[j]
                    swapped = True
            if not swapped:
                break
        return

    keys = [key(value) for value in values]
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            left = keys[j]
            right = keys[j + 1]
            out_of_order = right < left
            if reverse:
                out_of_order = left < right
            if out_of_order:
                values[j], values[j + 1] = values[j + 1], values[j]
                keys[j], keys[j + 1] = keys[j + 1], keys[j]
                swapped = True
        if not swapped:
            break


@overload
def bubble_sorted(values: Iterable[C], *, key: None = None, reverse: bool = False) -> list[C]: ...


@overload
def bubble_sorted(values: Iterable[T], *, key: Callable[[T], K], reverse: bool = False) -> list[T]: ...


def bubble_sorted(
    values: Iterable[T], *, key: Callable[[T], K] | None = None, reverse: bool = False
) -> list[T]:
    """Return a new list containing `values` in sorted order."""

    result = list(values)
    bubble_sort(result, key=key, reverse=reverse)
    return result


@overload
def bubbleSort(values: MutableSequence[C], *, key: None = None, reverse: bool = False) -> None: ...


@overload
def bubbleSort(values: MutableSequence[T], *, key: Callable[[T], K], reverse: bool = False) -> None: ...


def bubbleSort(values: MutableSequence[T], *, key: Callable[[T], K] | None = None, reverse: bool = False) -> None:
    bubble_sort(values, key=key, reverse=reverse)


DEFAULT_VALUES = [64, 34, 25, 12, 22, 11, 90]


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Bubble sort demo.")
    parser.add_argument(
        "values",
        nargs="*",
        type=int,
        help="Integers to sort (defaults to a built-in sample list).",
    )
    parser.add_argument(
        "--reverse",
        action="store_true",
        help="Sort in descending order.",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> None:
    args = parse_args(argv)
    values = args.values or DEFAULT_VALUES.copy()
    bubble_sort(values, reverse=args.reverse)
    print(values)


if __name__ == "__main__":
    main()
