from __future__ import annotations

import argparse
from typing import Sequence

from bubble_sort import bubble_sort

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
