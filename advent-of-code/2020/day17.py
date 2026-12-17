#!/usr/bin/env python3
"""AoC 2020 Day 17: Conway Cubes."""
import sys
from collections import Counter
from itertools import product


def solve(grid, dims):
    active = set()
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            if ch == "#":
                active.add((x, y) + (0,) * (dims - 2))
    deltas = [d for d in product((-1, 0, 1), repeat=dims) if any(d)]
    for _ in range(6):
        cnt = Counter()
        for cell in active:
            for d in deltas:
                cnt[tuple(c + dc for c, dc in zip(cell, d))] += 1
        new = set()
        for cell, n in cnt.items():
            if n == 3 or (n == 2 and cell in active):
                new.add(cell)
        active = new
    return len(active)


def main():
    grid = [l.strip() for l in open("input.txt").read().splitlines() if l.strip()]
    print("Part 1:", solve(grid, 3))
    print("Part 2:", solve(grid, 4))


if __name__ == "__main__":
    main()
