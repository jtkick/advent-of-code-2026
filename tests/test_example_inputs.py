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

class TestDay02(unittest.TestCase):

    def test_day_02_part_01(self):
        self.assertEqual(advent_of_code.day_02_part_01(["roygbv"]), 11)
        self.assertEqual(advent_of_code.day_02_part_01(["vbgyor"]), 30)
        self.assertEqual(advent_of_code.day_02_part_01(["vvvvvv"]), 35)

    def test_day_02_part_02(self):
        self.assertEqual(advent_of_code.day_02_part_02(["rybryb"]), 32)
        self.assertEqual(advent_of_code.day_02_part_02(["vrvbvg"]), 33)
        self.assertEqual(advent_of_code.day_02_part_02(["groovyyoyo"]), 55)
        self.assertEqual(advent_of_code.day_02_part_02(["roygbvroygbvroygbv"]), 103)

class TestDay03(unittest.TestCase):

    def test_day_03_part_01(self):
        self.assertEqual(advent_of_code.day_03_part_01(
            [
                "#...#",
                ".....",
                ".....",
                ".....",
                "#...#"
            ]), 1
        )

        self.assertEqual(advent_of_code.day_03_part_01(
            [
                ".#..#",
                ".....",
                ".....",
                ".#..#",
                "....."
            ]), 1
        )

        self.assertEqual(advent_of_code.day_03_part_01(
            [
                ".....",
                ".....",
                ".##..",
                ".##..",
                "....."
            ]), 1
        )

        self.assertEqual(advent_of_code.day_03_part_01(
            [
                "#.###",
                ".##.#",
                "##.##",
                ".#.#.",
                ".##.#"
            ]), 1
        )

        self.assertEqual(advent_of_code.day_03_part_01(
            [
                "#####",
                "#####",
                "#####",
                "#####",
                "#####"
            ]), 30
        )

    def test_day_03_part_02(self):
        
        self.assertEqual(advent_of_code.day_03_part_02(
            [
                "#.###",
                ".##.#",
                "##.##",
                ".#.#.",
                ".##.#"
            ]), 5
        )
