import unittest

import advent_of_code

class TestExampleInputs(unittest.TestCase):
    def test_day_01(self):
        lines = [
            "57", "57", "55", "57", "76", "78", "57", "45", "43", "78", "43",
            "76", "43", "78", "57", "45", "57", "76", "43", "43", "76"]
        self.assertEqual(advent_of_code.day_01(lines), 186276)