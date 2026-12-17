#!/usr/bin/env python3
"""AoC 2020 Day 24: Lobby Layout."""
import sys
from collections import Counter

DIRS = {"e": (1, 0), "se": (0, 1), "sw": (-1, 1), "w": (-1, 0), "nw": (0, -1), "ne": (1, -1)}


def main():
    black = set()
    for line in open("input.txt").read().splitlines():
        line = line.strip()
        if not line:
            continue
        i = 0
        x = y = 0
        while i < len(line):
            if line[i] in "ew":
                d = line[i]
                i += 1
            else:
                d = line[i:i + 2]
                i += 2
            dx, dy = DIRS[d]
            x += dx
            y += dy
        if (x, y) in black:
            black.remove((x, y))
        else:
            black.add((x, y))
    print("Part 1:", len(black))
    for _ in range(100):
        cnt = Counter()
        for (x, y) in black:
            for dx, dy in DIRS.values():
                cnt[(x + dx, y + dy)] += 1
        new = set()
        for cell, n in cnt.items():
            if n == 2 or (n == 1 and cell in black):
                new.add(cell)
        black = new
    print("Part 2:", len(black))


if __name__ == "__main__":
    main()
