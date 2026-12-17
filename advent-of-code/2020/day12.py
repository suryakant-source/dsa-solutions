#!/usr/bin/env python3
"""AoC 2020 Day 12: Rain Risk."""
import sys


def main():
    cmds = [(l[0], int(l[1:])) for l in open("input.txt").read().split() if l.strip()]
    x = y = 0
    facing = 0  # 0 east, 1 south, 2 west, 3 north
    dirs = [(1, 0), (0, -1), (-1, 0), (0, 1)]
    for op, n in cmds:
        if op in "NSEW":
            dx, dy = {"N": (0, 1), "S": (0, -1), "E": (1, 0), "W": (-1, 0)}[op]
            x += dx * n
            y += dy * n
        elif op == "F":
            dx, dy = dirs[facing]
            x += dx * n
            y += dy * n
        elif op == "L":
            facing = (facing - n // 90) % 4
        elif op == "R":
            facing = (facing + n // 90) % 4
    print("Part 1:", abs(x) + abs(y))

    x = y = 0
    wx, wy = 10, 1
    for op, n in cmds:
        if op in "NSEW":
            dx, dy = {"N": (0, 1), "S": (0, -1), "E": (1, 0), "W": (-1, 0)}[op]
            wx += dx * n
            wy += dy * n
        elif op == "F":
            x += wx * n
            y += wy * n
        elif op == "L":
            for _ in range(n // 90):
                wx, wy = -wy, wx
        elif op == "R":
            for _ in range(n // 90):
                wx, wy = wy, -wx
    print("Part 2:", abs(x) + abs(y))


if __name__ == "__main__":
    main()
