#!/usr/bin/env python3
"""AoC 2022 Day 18: Boiling Boulders."""
import sys
from collections import deque

DIRS = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]


def main():
    cubes = set()
    for line in open("input.txt").read().splitlines():
        if line.strip():
            cubes.add(tuple(int(v) for v in line.split(",")))
    p1 = 0
    for x, y, z in cubes:
        for dx, dy, dz in DIRS:
            if (x + dx, y + dy, z + dz) not in cubes:
                p1 += 1
    print("Part 1:", p1)

    lo = [min(c[i] for c in cubes) - 1 for i in range(3)]
    hi = [max(c[i] for c in cubes) + 1 for i in range(3)]
    outside = set()
    q = deque([tuple(lo)])
    outside.add(tuple(lo))
    while q:
        x, y, z = q.popleft()
        for dx, dy, dz in DIRS:
            n = (x + dx, y + dy, z + dz)
            if n in cubes or n in outside:
                continue
            if all(lo[i] <= n[i] <= hi[i] for i in range(3)):
                outside.add(n)
                q.append(n)
    p2 = 0
    for x, y, z in cubes:
        for dx, dy, dz in DIRS:
            if (x + dx, y + dy, z + dz) in outside:
                p2 += 1
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
