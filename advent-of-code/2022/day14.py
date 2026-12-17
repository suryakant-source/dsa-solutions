#!/usr/bin/env python3
"""AoC 2022 Day 14: Regolith Reservoir."""
import sys


def parse():
    rocks = set()
    maxy = 0
    for line in open("input.txt").read().splitlines():
        if not line.strip():
            continue
        pts = [tuple(int(v) for v in p.split(",")) for p in line.split("->")]
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            if x1 == x2:
                for y in range(min(y1, y2), max(y1, y2) + 1):
                    rocks.add((x1, y))
                    maxy = max(maxy, y)
            else:
                for x in range(min(x1, x2), max(x1, x2) + 1):
                    rocks.add((x, y1))
                maxy = max(maxy, y1)
    return rocks, maxy


def drop(occ, floor, abyss):
    x, y = 500, 0
    while True:
        if y + 1 >= floor:
            if abyss:
                return False
            occ.add((x, y))
            return True
        if (x, y + 1) not in occ:
            y += 1
        elif (x - 1, y + 1) not in occ:
            x -= 1
            y += 1
        elif (x + 1, y + 1) not in occ:
            x += 1
            y += 1
        else:
            occ.add((x, y))
            return True


def main():
    rocks, maxy = parse()
    occ = set(rocks)
    n = 0
    while drop(occ, maxy + 1, True):
        n += 1
    print("Part 1:", n)
    occ = set(rocks)
    floor = maxy + 2
    n = 0
    while (500, 0) not in occ:
        drop(occ, floor, False)
        n += 1
    print("Part 2:", n)


if __name__ == "__main__":
    main()
