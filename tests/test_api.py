import unittest

import bubble_sort as bubble_sort_package
import sort
from bubble_sort import bubbleSort


class BubbleSortApiTest(unittest.TestCase):
    def test_exports_public_sort_functions(self) -> None:
        self.assertEqual(bubble_sort_package.__all__, ("bubble_sort", "bubbleSort"))
        self.assertEqual(sort.__all__, ("bubble_sort", "bubbleSort"))

    def test_sort_module_reexports_package_functions(self) -> None:
        self.assertIs(sort.bubble_sort, bubble_sort_package.bubble_sort)
        self.assertIs(sort.bubbleSort, bubble_sort_package.bubbleSort)

    def test_legacy_function_name_still_sorts(self) -> None:
        values = [2, 1]

        bubbleSort(values)

        self.assertEqual(values, [1, 2])
