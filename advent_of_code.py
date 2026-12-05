#!/usr/bin/env python3

import argparse
from collections import deque
from itertools import product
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
    return day_02_part_01(
        [''.join(sorted(lines[0], key=lambda x: "rvbgyo".index(x)))]
    )

def day_03_part_01(lines, rotate=False):

    # Assume first line length is same as input height
    size = len(lines[0])

    num_squares = 0
    for window_size in range(2, size+1):
        for y in range(0, size - window_size + 1):
            for x in range(0, size - window_size + 1):
                for r in range(0, window_size - 1 if rotate else 1):
                    square_present = \
                        lines[y][x+r] == '#' and \
                        lines[y+r][x+window_size-1] == '#' and \
                        lines[y+window_size-1-r][x] == '#' and \
                        lines[y+window_size-1][x+window_size-1-r] == '#'
                    if square_present:
                        num_squares += 1

    return num_squares

def day_03_part_02(lines):
    return day_03_part_01(lines, rotate=True)

def day_04_part_01(lines):

    def find_min_length(line):
        for slice_size in range(1, len(line)+1):
            for slice_pos in range(0, slice_size):
                vertical_slice = line[slice(0+slice_pos, len(line), slice_size)]
                if len(set(vertical_slice) - set('?')) > 1:
                    break
            else:
                return slice_size
        raise Exception("Not reachable")

    return sum([find_min_length(line) for line in lines])

def day_04_part_02(lines):
    return day_04_part_01([''.join(lines)])

def day_05_part_01(lines, max_buttons=3):

    ops = lines[0].split(' ')

    def apply_op(num, op, max_length=4):
        if "bksp" in op:
            ret = int(str(num)[:-1] or 0)
        elif "oct" in op:
            ret = int(f"{num:o}")
        elif "->" in op:
            ret = int(str(num).replace(op[1], op[4]))
        elif op[1] == '/':
            ret = num // int(op[2])
        elif op[1] == '*':
            ret = num * int(op[2])
        else:
            ret = int(f"{num}{op[1]}")
        
        if max_length and len(str(ret)) > max_length:
            return num
        return ret

    # Get all possible numbers
    found_numbers = set([0])
    for num_buttons in range(1, max_buttons+1 if max_buttons else len(ops)**2):
        # Apply every possible operation to each found number
        new_numbers = set()
        for found_number in found_numbers:
            new_numbers |= set([apply_op(found_number, op) for op in ops])
        # If we found no new numbers this run, we never will, so end loop
        if len(new_numbers) < 1:
            break
        # Remember new found numbers for next run
        found_numbers |= new_numbers
    return sum(found_numbers)

def day_05_part_02(lines):
    return day_05_part_01(lines, max_buttons=None)

if __name__ == "__main__":
    main()