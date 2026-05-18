from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

from .core import bubbleSort, bubble_sort, bubble_sorted

try:
    __version__ = version("bubble-sort")
except PackageNotFoundError:
    __version__ = "0.1.0"

__all__ = [
    "__version__",
    "bubbleSort",
    "bubble_sort",
    "bubble_sorted",
]
