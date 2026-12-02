import unittest

import advent_of_code

class TestDay01(unittest.TestCase):

    lines = [
        "57", "57", "55", "57", "76", "78", "57", "45", "43", "78", "43", "76",
        "43", "78", "57", "45", "57", "76", "43", "43", "76"
    ]

    def test_day_01_part_01(self):
        self.assertEqual(advent_of_code.day_01_part_01(self.lines), 186276)

    def test_day_01_part_02(self):
        self.assertEqual(advent_of_code.day_01_part_02(self.lines), 193050)