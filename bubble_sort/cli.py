from __future__ import annotations

import argparse
from collections.abc import Sequence

from . import __version__
from .core import bubble_sort

DEFAULT_VALUES = [64, 34, 25, 12, 22, 11, 90]


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Bubble sort demo.")
    parser.add_argument(
        "--version",
        action="version",
        version=f"bubble-sort {__version__}",
    )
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
