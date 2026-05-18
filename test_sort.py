import array
import unittest

from sort import bubble_sort


class BubbleSortTests(unittest.TestCase):
    def test_sorts_unsorted_list(self) -> None:
        values = [64, 34, 25, 12, 22, 11, 90]
        bubble_sort(values)
        self.assertEqual(values, [11, 12, 22, 25, 34, 64, 90])

    def test_handles_small_inputs(self) -> None:
        for original in ([], [7]):
            with self.subTest(original=original):
                values = original.copy()
                bubble_sort(values)
                self.assertEqual(values, original)

    def test_sorts_strings(self) -> None:
        values = ["pear", "apple", "orange", "banana"]
        bubble_sort(values)
        self.assertEqual(values, ["apple", "banana", "orange", "pear"])

    def test_sorts_with_key(self) -> None:
        values = ["pear", "fig", "banana", "kiwi"]
        bubble_sort(values, key=len)
        self.assertEqual(values, ["fig", "pear", "kiwi", "banana"])

    def test_sorts_with_key_in_reverse(self) -> None:
        values = ["pear", "fig", "banana", "kiwi"]
        bubble_sort(values, key=len, reverse=True)
        self.assertEqual(values, ["banana", "pear", "kiwi", "fig"])

    def test_sorts_unorderable_values_with_key(self) -> None:
        values = [
            {"group": 2, "name": "pear"},
            {"group": 1, "name": "apple"},
            {"group": 2, "name": "banana"},
            {"group": 1, "name": "kiwi"},
        ]
        bubble_sort(values, key=lambda item: item["group"])
        self.assertEqual(
            [item["name"] for item in values],
            ["apple", "kiwi", "pear", "banana"],
        )

    def test_sorts_in_reverse(self) -> None:
        values = [1, 4, 2, 8, 5]
        bubble_sort(values, reverse=True)
        self.assertEqual(values, [8, 5, 4, 2, 1])

    def test_sorts_array_values(self) -> None:
        values = array.array("i", [5, 1, 4, 2, 8])
        bubble_sort(values)
        self.assertEqual(list(values), [1, 2, 4, 5, 8])

    def test_leaves_sorted_list_unchanged(self) -> None:
        values = [1, 2, 3, 4, 5]
        bubble_sort(values)
        self.assertEqual(values, [1, 2, 3, 4, 5])


if __name__ == "__main__":
    unittest.main()
