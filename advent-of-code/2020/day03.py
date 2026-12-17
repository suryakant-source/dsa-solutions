#!/usr/bin/env python3
"""AoC 2020 Day 3: Toboggan Trajectory."""
import sys


def main():
    grid = [l.strip() for l in open("input.txt").read().splitlines() if l.strip()]
    H, W = len(grid), len(grid[0])

    def trees(dx, dy):
        c = 0
        for i, r in enumerate(range(0, H, dy)):
            if grid[r][(i * dx) % W] == "#":
                c += 1
        return c

    print("Part 1:", trees(3, 1))
    p2 = 1
    for dx, dy in ((1, 1), (3, 1), (5, 1), (7, 1), (1, 2)):
        p2 *= trees(dx, dy)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
