#!/usr/bin/env python3

import argparse
from collections import deque
import math
import pathlib
import sys

def main():
    
    # Parse arguments
    parser = argparse.ArgumentParser(
        description="Solve problems for each day of Advent of Code 2026"
    )
    parser.add_argument(
        "-d", "--day", type=int, default=1,
        help="The advent day to solve.")
    parser.add_argument(
        "-a", "--data-dir", type=str, default=str(pathlib.Path.cwd() / "inputs"),
        help="Path of the input files for each day, formatted 'day_XX.txt'."
    )
    parser.add_argument(
        "-p", "--part", type=int, default=1,
        help="The part of the day to run."
    )
    args = parser.parse_args()

    # Get the day's input file and parse it
    day_str = f"day_{args.day:02d}"
    with open(f"{args.data_dir}/{day_str}.txt") as file:
        lines = [line.rstrip() for line in file]

    # Run
    thismodule = sys.modules[__name__]
    func = getattr(thismodule, f"{day_str}_part_{args.part:02d}")
    print(func(lines))

# Day 1's solution
def day_01_part_01(lines):
    lines = [int(l) for l in lines]
    return math.prod(
        sorted(set(lines), key=lambda x: lines.count(x), reverse=True)[0:3]
    )

def day_01_part_02(lines):
    lines = [int(l) for l in lines]
    return math.prod(sorted(set(lines), key=lambda x: lines.count(x))[0:3])

def day_02_part_01(lines):
    inp = lines[0]
    window = deque(list("oygbvr"))

    total_dist = 0
    for char in inp:
        ind = window.index(char) + 1
        total_dist += ind
        window.rotate(-1 * ind)

    return total_dist

def day_02_part_02(lines):
    inp = lines[0]

    def key(v):
        l = ['r', 'v', 'b', 'g', 'y', 'o']
        return l.index(v)

    return day_02_part_01([''.join(sorted(inp, key=key))])

if __name__ == "__main__":
    main()