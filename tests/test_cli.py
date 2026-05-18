import io
import unittest

from bubble_sort.cli import main
from bubble_sort.defaults import DEMO_VALUES


class BubbleSortCliTest(unittest.TestCase):
    def test_demo_main_prints_sorted_values(self) -> None:
        output = io.StringIO()
        expected = str(sorted(DEMO_VALUES))

        main(stream=output)

        self.assertEqual(output.getvalue().strip(), expected)

    def test_main_sorts_supplied_values(self) -> None:
        output = io.StringIO()

        main(values=(3, 1, 2), stream=output)

        self.assertEqual(output.getvalue().strip(), "[1, 2, 3]")
