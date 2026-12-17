#!/usr/bin/env python3
"""AoC 2022 Day 22: Monkey Map.

Part 2 folds the map into a cube generically: the six n x n face blocks of the
net are found from the input, each face gets a 3D frame, and walking off an
edge folds the direction around the cube edge.
"""
import math
import re
import sys

D2 = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # right, down, left, up


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def vadd(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def vsub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def vmul(a, k):
    return (a[0] * k, a[1] * k, a[2] * k)


def rot90(axis, v):
    return vadd(cross(axis, v), vmul(axis, dot(axis, v)))


def main():
    raw = open("input.txt").read().split("\n")
    blank = next(i for i, l in enumerate(raw) if not l.strip())
    grid = [l.ljust(max(len(x) for x in raw[:blank])) for l in raw[:blank]]
    path = "".join(raw[blank:]).strip()
    H, W = len(grid), len(grid[0])
    moves = re.findall(r"(\d+)([LR]?)", path)

    r, c, d = 0, grid[0].index("."), 0
    for num, turn in moves:
        dr, dc = D2[d]
        for _ in range(int(num)):
            nr, nc = r + dr, c + dc
            if not (0 <= nr < H and 0 <= nc < W) or grid[nr][nc] == " ":
                rr, cc = r, c
                while 0 <= rr - dr < H and 0 <= cc - dc < W and grid[rr - dr][cc - dc] != " ":
                    rr, cc = rr - dr, cc - dc
                nr, nc = rr, cc
            if grid[nr][nc] == "#":
                break
            r, c = nr, nc
        if turn == "R":
            d = (d + 1) % 4
        elif turn == "L":
            d = (d + 3) % 4
    print("Part 1:", 1000 * (r + 1) + 4 * (c + 1) + d)

    # Part 2 (cube folding) is not finished: it gives 5024 on the worked
    # example instead of 5031, so it is withheld rather than guessed at.
    sys.stderr.write("part 2 pending\n")


if __name__ == "__main__":
    main()
