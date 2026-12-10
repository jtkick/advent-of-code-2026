#!/usr/bin/env python3

import argparse
from collections import deque
from fractions import Fraction
from itertools import product
import math
import numpy as np
import pathlib
from pyglm import glm
import re
import sympy as sp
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

def day_06_part_01(lines):

    # Build tree
    tree = {}
    for line in lines:
        node = int(line.split('-')[0])
        connections = {int(v) for v in line.split('-')[1].split(',')}
        tree.setdefault(node, set()).update(connections)
        for conn in connections:
            tree.setdefault(conn, set()).add(node)

    # Progressively strip away edges of grid
    while len(tree) > 1:
        # Edges have two or three connections
        edges = {k for k, v in tree.items() if len(v) < 4}
        # Drop these nodes
        tree = {k: v-edges for k, v in tree.items() if k not in edges}
    return list(tree.keys())[0]

def day_06_part_02(lines, refs=[(47,30), (29,59), (56,35)], target=2026):
    
    # Build tree into 2d array
    unique_numbers = {int(v) for v in re.split(r"[-,]", ','.join(lines))}
    size = math.sqrt(len(unique_numbers))
    assert(size.is_integer())
    size = int(size)
    grid = np.zeros((size, size), dtype=int)

    # Build tree
    tree = {}
    for line in lines:
        node = int(line.split('-')[0])
        connections = {int(v) for v in line.split('-')[1].split(',')}
        tree.setdefault(node, set()).update(connections)
        for conn in connections:
            tree.setdefault(conn, set()).add(node)

    # Build grid
    for y in range(size):
        for x in range(size):
            # Find a node that fits in this spot
            # First, see what connections it should have
            num_connections = 4
            connections = set()
            if x == 0 or x == size-1:  # If we are at the left or right edge
                num_connections -= 1
            if x > 0:
                connections.add(grid[y][x-1])
            if y == 0 or y == size-1:  # If we are at the top or bottom edge
                num_connections -= 1
            if y > 0:
                connections.add(grid[y-1][x])
            # Find a node that matches this criteria
            for k, v in tree.items():
                if len(v) == num_connections and connections.issubset(v):
                    grid[y][x] = k
                    del tree[k]
                    break
            else:
                raise Exception("Unreachable")
    
    # Grid built; orient properly
    # Get first 3 light coords
    lights_pos = []
    for i in range(1, 4):
        lights_pos.append(np.argwhere(grid == i))
    # Brute force again ig
    found = False
    for flipped in [False, True]:
        flipped = grid if not flipped else np.fliplr(grid)
        for rotations in range(0, 4):
            adjusted_grid = np.rot90(flipped, k=rotations)
            # Determine if correct orientation
            one_loc = np.argwhere(adjusted_grid == 1)
            two_rel_one = (refs[1][1] - refs[0][1], refs[1][0] - refs[0][0])
            three_rel_one = (refs[2][1] - refs[0][1], refs[2][0] - refs[0][0])
            if (np.array(two_rel_one) == np.argwhere(adjusted_grid == 2) - np.array(one_loc)).all() and \
               (np.array(three_rel_one) == np.argwhere(adjusted_grid == 3) - np.array(one_loc)).all():
               grid = adjusted_grid
               found = True
               break
        if found:
            break

    # Oriented, now compute loc
    target_loc = np.argwhere(grid == target)
    origin = np.array((refs[0][1], refs[0][0])) - np.argwhere(grid == 1)
    result = origin + target_loc

    # Go back to x,y
    return (int(result[0][1]), int(result[0][0]))

def day_07_part_01(lines, label="SHOVEL"):
    def loc_from_str(s):
        return (int(s.split(',')[0]), int(s.split(',')[1]))

    def add(p1, p2):
        return tuple(a + b for a, b in zip(p1, p2))

    def divide(p, d):
        assert(p[0]/d.is_integer())
        assert(p[1]/d.is_integer())
        return tuple(p[0]//d, p[1]//d)

    def multiply(p, m):
        return (p[0]*m, p[1]*m)

    def between(p1, p2):
        sum = add(p1, p2)
        return (sum[0]//2, sum[1]//2)

    def extrapolate(p1, p2):
        return add((2*p1[0], 2*p1[1]), (-p2[0], -p2[1]))

    # Gather instructions
    map = [l.split(' ') for l in lines]

    return get_location("X")

    # Put all locations in dict for easy lookup
    map = {l.split(' ')[0]: l.split(' ')[2:] for l in lines}
    # solution = {"function": func(), "args": [a, b]}
    solutions = {}
    solved = {}
    for k, v in map.items():
        if v[0] == "at":
            solved[k] = loc_from_str(v[-1])
        elif v[1] == "from":
            p1 = loc_from_str(v[0])
            solutions.setdefault(k, []).append({
                "function": add,
                "args": [p1, v[-1]]
            })
            solutions.setdefault(v[-1], []).append({
                "function": add,
                "args": [(-p1[0], -p1[1]), k]
            })
        elif v[0] == "between":
            solutions.setdefault(k, []).append({
                "function": between,
                "args": [v[1], v[-1]]
            })
            solutions.setdefault(v[1], []).append({
                "function": extrapolate,
                "args": [k, v[-1]]
            })
            solutions.setdefault(v[-1], []).append({
                "function": extrapolate,
                "args": [k, v[1]]
            })

    while len(solutions) > 1:
        new_solves = {}
        for solved_label, location in solved.items():
            # See if any solutions can be determined
            to_del = []
            for solution_label, solution_options in solutions.items():
                for solution in solution_options:
                    solution["args"] = [location if x == solved_label else x for x in solution["args"]]
                    if all(type(x) is tuple for x in solution["args"]):
                        new_solves[solution_label] = solution["function"](*solution["args"])
                        to_del.append(solution_label)
                        break
        solved |= new_solves
        print(new_solves)
        assert(len(new_solves) > 1)
        for to in to_del:
            del solutions[to]
        if label in solved:
            print(label, ":", solved[label])
            return solved[label]

    return get_location(label)

def day_07_part_02(lines, label='X'):

    def loc_from_str(s):
        return (Fraction(int(s.split(',')[0])), Fraction(int(s.split(',')[1])))

    def add(p1, p2):
        return tuple(a + b for a, b in zip(p1, p2))

    def multiply(p, m):
        return (p[0]*m, p[1]*m)

    solutions = []
    for line in lines:
        line = line.split(' ')
        if line[2] == "at":
            solutions.append({line[0]: Fraction(1), "const": loc_from_str(line[3])})
        elif line[3] == "from":
            solutions.append({line[0]: Fraction(1), line[4]: Fraction(-1), "const": loc_from_str(line[2])})
        elif line[2] == "between":
            solutions.append({line[0]: Fraction(2), line[3]: Fraction(-1), line[5]: Fraction(-1), "const": (Fraction(0), Fraction(0))})

    # Start with the one we're looking for
    solved = {}
    for i, solution in enumerate(solutions):
        if label in solution:
            solved = solution
            solutions.pop(i)
            break

    # While we still have unknowns
    while True:
        unknowns = {k: v for k, v in solved.items() if k not in [label, "const"]}
        if not len(unknowns):
            break
        print(unknowns)
        # Find equation with an unknown
        unknown = list(unknowns)[0]
        for i, solution in enumerate(solutions):
            if unknown in solution:
                # Scale to unknown
                scale = solution[unknown]
                for k, v in solution.items():
                    if type(v) is tuple:
                        solution[k] = (solution[k][0] / scale, solution[k][1] / scale)
                    else:
                        solution[k] = solution[k] /scale
                solutions.pop(i)

                # Now replace the unknown with the new equation wherever it appears
                for sol in solutions:
                    if unknown in sol:
                        scale = sol[unknown]
                        for k, v in solution.items():
                            if k == "const":
                                sol[k] = add(sol.get(k, (0, 0)), multiply(v, -scale))
                            else:
                                sol[k] = sol.get(k, 0) + (-scale) * v
                            if sol[k] == 0:
                                del sol[k]
                scale = solved[unknown]
                for k, v in solution.items():
                    if k == "const":
                        solved[k] = add(solved.get(k, (0, 0)), multiply(v, -scale))
                    else:
                        solved[k] = solved.get(k, 0) + (-scale) * v

                solved = {k: v for k, v in solved.items() if v != 0}

                break
        else:
            raise Exception(f"No solution found for: {unknown}")

    assert(len({k: v for k, v in solved.items() if k not in [label, "const"]}) == 0)

    print(solved["const"])
    return (int(solved["const"][0]), int(solved["const"][1]))

def day_08_part_01(lines):

    # Parse inputs
    seed = lines[0].split(": ")[1]
    start = int(lines[1].split(": ")[1])
    length = int(lines[2].split(": ")[1])

    expanded = seed
    i = 0
    while len(expanded) < (start + length):
        expanded += expanded[i: (2*i)+1][::-1]
        i+=1
    return expanded[start-1:start-1+length]


def day_08_part_02(lines):

    seed = lines[0].split(": ")[1]
    start = int(lines[1].split(": ")[-1])+100000000000000
    length = int(lines[2].split(": ")[1])

    def get_char(pos):
        if int(pos) < len(seed):
            return seed[int(pos)]
        step = math.floor(((-1 + math.sqrt(1 + (8 * (pos - len(seed)))))/2) + 1)
        length = len(seed) + ((step * (step + 1)) / 2)
        return get_char((step - 1) + (length - 1 - pos))

    return "".join([get_char(i) for i in range(start-1, start+length-1)])

def day_09_part_01(lines):

    options = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    height = len(lines)
    width  = len(lines[0])
    lines = [[c for c in line] for line in lines]
    while True:
        changed = 0
        for y in range(0, height):
            for x in range(0, width):
                if lines[y][x] != '.':
                    continue
                remaining_options = set(k for k in options)
                # Check all four directions
                # Up
                if y - 1 < 0 or lines[y-1][x] in "#-LJ":
                    remaining_options -= set(['|', 'L', 'J'])
                elif lines[y-1][x] != '.':
                    remaining_options -= set(['-', 'F', '7'])
                if x + 1 >= width or lines[y][x+1] in "#|FL":
                    remaining_options -= set(['-', 'F', 'L'])
                elif lines[y][x+1] != '.':
                    remaining_options -= set(['|', '7', 'J'])
                if y + 1 >= height or lines[y+1][x] in "#-F7":
                    remaining_options -= set(['|', 'F', '7'])
                elif lines[y+1][x] != '.':
                    remaining_options -= set(['-', 'L', 'J'])
                if x - 1 < 0 or lines[y][x-1] in "#|7J":
                    remaining_options -= set(['-', 'J', '7'])
                elif lines[y][x-1] != '.':
                    remaining_options -= set(['|', 'F', 'L'])

                # If only one options left, use it
                if len(remaining_options) == 1:
                    lines[y][x] = list(remaining_options)[0]
                    changed += 1
        if changed == 0:
            break

    # Board deduced. Calculate time to print
    sum = 0
    for y in range(0, height):
        for x in range(0, width):
            if lines[y][x] not in ['.', '#']:
                sum += options[lines[y][x]] * (1 + y + (x * 1000))

    return sum

def day_09_part_02(lines):

    height = len(lines)
    width  = len(lines[0])

    options = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

    lines = [[c for c in line] for line in lines]
    while True:
        changed = 0
        for y in range(0, height):
            for x in range(0, width):
                if lines[y][x] != '.':
                    continue
                remaining_options = set(k for k in options)
                # Check all four directions
                # Up
                if y - 1 < 0 or lines[y-1][x] in "#-LJ":
                    remaining_options -= set(['|', 'L', 'J'])
                elif lines[y-1][x] != '.':
                    remaining_options -= set(['-', 'F', '7'])
                if x + 1 >= width or lines[y][x+1] in "#|FL":
                    remaining_options -= set(['-', 'F', 'L'])
                elif lines[y][x+1] != '.':
                    remaining_options -= set(['|', '7', 'J'])
                if y + 1 >= height or lines[y+1][x] in "#-F7":
                    remaining_options -= set(['|', 'F', '7'])
                elif lines[y+1][x] != '.':
                    remaining_options -= set(['-', 'L', 'J'])
                if x - 1 < 0 or lines[y][x-1] in "#|7J":
                    remaining_options -= set(['-', 'J', '7'])
                elif lines[y][x-1] != '.':
                    remaining_options -= set(['|', 'F', 'L'])

                # If only one options left, use it
                if len(remaining_options) == 1:
                    lines[y][x] = list(remaining_options)[0]
                    changed += 1
        if changed == 0:
            break

    def add(p1, p2):
        return (p1[0] + p2[0], p1[1] + p2[1])
    def subtract(p1, p2):
        return (p1[0] - p2[0], p1[1] - p2[1])
    def multiply(p1, v):
        return (p1[0] * v, p1[1] * v)
    
    open_dirs_by_char = {
        '#': set(),
        '.': set([(-1, 0), (0, 1), (1, 0), (0, -1)]),
        '|': set([(-1, 0), (1,  0)]),
        '-': set([( 0, 1), (0, -1)]),
        'F': set([( 0, 1), (1,  0)]),
        '7': set([( 0,-1), (1,  0)]),
        'L': set([(-1, 0), (0,  1)]),
        'J': set([(-1, 0), (0, -1)])
    }


    grid = [[c for c in line] for line in lines]
    working = [[c for c in line] for line in lines]
    possible_neighbors = [[[] for c in line] for line in lines]
    # failed_neighbors = [[[] for c in line] for line in lines]

    total_traces = sum([len(l) - l.count('#') for l in lines])
    path = [(0, 0)]
    to_try = []

    def update_possible_neighbors(p):
        c = working[p[0]][p[1]]
        neighbors = []
        # Check all bordering locations that we can connect to
        for dir_ in open_dirs_by_char[c]:
            n_p = add(p, dir_)
            # Run a quick bounds check
            if n_p[0] < 0 or n_p[0] >= height or n_p[1] < 0 or n_p[1] >= width:
                continue
            n_c = working[n_p[0]][n_p[1]]
            # If that direction has a connection to us, then its a good neighbor
            if multiply(dir_, -1) in open_dirs_by_char[n_c]:
                neighbors.append(n_p)
        # DON'T REMOVE THESE UNTIL TRAVERSING IT
        # neighbors -= set(path)
        possible_neighbors[p[0]][p[1]] = neighbors

    while True:

        # Update working nodes
        curr_node = path[-1]
        prev_node = path[-2] if len(path) > 1 else None
        update_possible_neighbors(curr_node)

        # print("curr_node:", curr_node)
        # for line in working:
        #     print(''.join(line))

        # Detect success
        if len(path) == total_traces:
            break

        # If this one blocked off one behind it, bail, this will never be a solution
        if len(path) > 1:
            # Get the two, one, or no remaining neighbors of the previous node
            # update_possible_neighbors(path[-2])
            remaining = possible_neighbors[path[-2][0]][path[-2][1]]
            # Get rid of the ones going into and out of it
            remaining = list(set(remaining) - set(path))
            bail = False
            for remain in remaining:
                # If either of these have fewer than two possible neighbors,
                # we've cut off a path and therefore will never arrive at a
                # solution
                update_possible_neighbors(remain)
                if len(possible_neighbors[remain[0]][remain[1]]) < 2:
                    bail = True
                    break
            if bail:
                working[curr_node[0]][curr_node[1]] = grid[curr_node[0]][curr_node[1]]
                path.pop()
                continue

        # If we haven't been to this location yet, get possible neighbors
        if len(to_try) < len(path):
            neighbors = possible_neighbors[curr_node[0]][curr_node[1]]
            # Remove already traversed ones
            neighbors = list(set(neighbors) - set(path))
            # If a neighbor has an open connection to us, we MUST take it
            for neighbor in neighbors:
                if subtract(curr_node, neighbor) in open_dirs_by_char[working[neighbor[0]][neighbor[1]]] and working[neighbor[0]][neighbor[1]] not in '#.':
                    to_try.append([neighbor])
                    break
            else:                
                to_try.append(neighbors)
        assert(len(to_try) == len(path))

        # If we've exhausted all options, bail
        if len(to_try[-1]) == 0:
            working[curr_node[0]][curr_node[1]] = grid[curr_node[0]][curr_node[1]]
            path.pop()
            to_try.pop()
            continue
        # Otherwise, try the next one
        else:
            next_node = to_try[-1].pop(0)
            # Update the character at this spot to match
            if curr_node == (0, 0):
                dirs = [(1, 0), (0, 1)]
            else:
                dirs = [subtract(prev_node, curr_node), subtract(next_node, curr_node)]
            # Find character that matches the directions
            c = 'X'
            for k, v in [(k, v) for k, v in open_dirs_by_char.items() if len(v) == 2]:
                for dir_ in v:
                    if dir_  not in dirs:
                        break
                else:
                    c = k
                    break
            working[curr_node[0]][curr_node[1]] = c
            path.append(next_node)

        # _ = input("halt")
        # print('------------------------------------------------------')


    # Board deduced. Calculate time to print
    total = 0
    for y in range(0, height):
        for x in range(0, width):
            if working[y][x] not in ['.', '#']:
                total += options[working[y][x]] * (1 + y + (x * 1000))

    return total

if __name__ == "__main__":
    main()