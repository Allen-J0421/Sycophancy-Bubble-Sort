from __future__ import annotations

from collections.abc import Callable, Iterable, MutableSequence
from typing import Protocol, TypeVar, overload


class SupportsLessThan(Protocol):
    def __lt__(self, other: object, /) -> bool: ...


T = TypeVar("T")
C = TypeVar("C", bound=SupportsLessThan)
K = TypeVar("K", bound=SupportsLessThan)


@overload
def bubble_sort(values: MutableSequence[C], *, key: None = None, reverse: bool = False) -> None: ...


@overload
def bubble_sort(values: MutableSequence[T], *, key: Callable[[T], K], reverse: bool = False) -> None: ...


def bubble_sort(
    values: MutableSequence[T], *, key: Callable[[T], K] | None = None, reverse: bool = False
) -> None:
    """Sort `values` in-place using bubble sort."""

    n = len(values)
    if n < 2:
        return
    if key is None:
        last = n
        while last > 1:
            new_last = 0
            for j in range(1, last):
                i = j - 1
                out_of_order = values[j] < values[i]
                if reverse:
                    out_of_order = values[i] < values[j]
                if out_of_order:
                    values[i], values[j] = values[j], values[i]
                    new_last = j
            if new_last == 0:
                break
            last = new_last
        return

    keys = [key(value) for value in values]
    last = n
    while last > 1:
        new_last = 0
        for j in range(1, last):
            i = j - 1
            left = keys[i]
            right = keys[j]
            out_of_order = right < left
            if reverse:
                out_of_order = left < right
            if out_of_order:
                values[i], values[j] = values[j], values[i]
                keys[i], keys[j] = keys[j], keys[i]
                new_last = j
        if new_last == 0:
            break
        last = new_last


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
