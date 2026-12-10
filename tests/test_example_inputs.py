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

class TestDay04(unittest.TestCase):

    def test_day_04_part_01_example_01(self):
        self.assertEqual(advent_of_code.day_04_part_01(['rgbrgbrgbr']), 3)
    def test_day_04_part_01_example_02(self):
        self.assertEqual(advent_of_code.day_04_part_01(['o??v???y']), 5)
    def test_day_04_part_01_example_03(self):
        self.assertEqual(advent_of_code.day_04_part_01(['??bg?v??']), 4)
    def test_day_04_part_01_example_04(self):
        self.assertEqual(advent_of_code.day_04_part_01(['??b?????']), 1)
    def test_day_04_part_01_example_05(self):
        self.assertEqual(advent_of_code.day_04_part_01(['????????']), 1)

    def test_day_04_part_02_example_01(self):
        self.assertEqual(advent_of_code.day_04_part_02(
                [
                    "rro??",
                    "?g",
                    "?g???",
                    "??r?????",
                    "??g?",
                    "??",
                    "yy?v?o",
                    "???v",
                    "b?g??",
                    "?y??v?or",
                    "????r?o",
                    "??",
                    "?????",
                    "?r??v?r"
                ]
            ),
            16
        )

class TestDay05(unittest.TestCase):

    def test_day_05_part_01(self):
        self.assertEqual(
            advent_of_code.day_05_part_01(
                ["[9] [*9] [/2] [1->9] [oct] [bksp]"]
            ),
            4268
        )

    def test_day_05_part_02(self):
        self.assertEqual(
            advent_of_code.day_05_part_02(
                ["[9] [*9] [/2] [1->9] [oct] [bksp]"]
            ),
            35332647
        )

class TestDay06(unittest.TestCase):

    def test_day_06_part_01(self):
        self.assertEqual(
            advent_of_code.day_06_part_01(
                ["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"]
            ),
            6
        )

    def test_day_06_part_02(self):
        self.assertEqual(
            advent_of_code.day_06_part_02(
                ["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"],
                [(11, 20), (10, 22), (12, 20)],
                7
            ),
            (12, 22)
        )

class TestDay07(unittest.TestCase):

    def test_day_07_part_01(self):
        self.assertEqual(
            advent_of_code.day_07_part_01(
                [
                    "A is at 10606,13707",
                    "B is +17,-161 from A",
                    "C is -91,+60 from D",
                    "E is at 10379,13888",
                    "G is +0,-0 from H",
                    "SHOVEL is between F and C",
                    "F is at 9960,13817",
                    "D is between E and B"
                ]
            ),
            (10185, 13797)
        )

class TestDay08(unittest.TestCase):

    def test_day_08_part_01(self):
        self.assertEqual(
            advent_of_code.day_08_part_01([
                "Seed: abcde",
                "Password start: 60",
                "Password length: 8"
            ]),
            "dceacbed"
        )

    
    def test_day_08_part_02(self):
        self.assertEqual(
            advent_of_code.day_08_part_02([
                "Seed: abcde",
                "Password start: 60",
                "Password length: 8"
            ]),
            "edebcaac"
        )

class TestDay09(unittest.TestCase):

    def test_day_09_part_01_example_01(self):
        self.assertEqual(
            advent_of_code.day_09_part_01([
                "F-7",
                "|#|",
                "L-J"
            ]),
            50104
        )

    def test_day_09_part_01_example_02(self):
        self.assertEqual(
            advent_of_code.day_09_part_01([
                "...#..",
                "......",
                "F...F.",
                "L..7..",
                "......",
                "...#.."
            ]),
            290521
        )

    def test_day_09_part_01_example_03(self):
        self.assertEqual(
            advent_of_code.day_09_part_01([
                "..........",
                ".|.F..|...",
                "..|....-..",
                "...L.F-..J",
                "L...#...-.",
                ".....-...|",
                "..7#L..|..",
                "|.........",
                "..||..-.-.",
                ".........."
            ]),
            1853455
        )

    def test_day_09_part_02_example_01(self):
        self.assertEqual(
            advent_of_code.day_09_part_02([
                "F-7#F7",
                "......",
                "F..JF.",
                "L..7..",
                "F.....",
                "L-J#LJ"
            ]),
            662985
        )

    # def test_day_09_part_02_example_02(self):
    #     self.assertEqual(
    #         advent_of_code.day_09_part_02([
    #             "..........",
    #             ".|.F..|...",
    #             "..|....-..",
    #             "...L.F-..J",
    #             "L...#...-.",
    #             ".....-...|",
    #             "..7#L..|..",
    #             "|.........",
    #             "..||..-.-.",
    #             ".........."
    #         ]),
    #         2663193
    #     )