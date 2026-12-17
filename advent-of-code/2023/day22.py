"""Advent of Code 2023, day 22."""

import sys
from pathlib import Path


def parse(text):
    bricks = []
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        left, right = line.split("~")
        x1, y1, z1 = (int(v) for v in left.split(","))
        x2, y2, z2 = (int(v) for v in right.split(","))
        bricks.append((min(x1, x2), min(y1, y2), min(z1, z2), max(x1, x2), max(y1, y2), max(z1, z2)))
    return bricks


def cells(brick):
    x1, y1, z1, x2, y2, z2 = brick
    return [(x, y, z) for x in range(x1, x2 + 1) for y in range(y1, y2 + 1) for z in range(z1, z2 + 1)]


def settle(bricks):
    order = sorted(range(len(bricks)), key=lambda i: bricks[i][2])
    occupied = {}
    placed = []
    for index in order:
        x1, y1, z1, x2, y2, z2 = bricks[index]
        drop = z1
        while drop > 1:
            blocked = False
            for x in range(x1, x2 + 1):
                for y in range(y1, y2 + 1):
                    if (x, y, drop - 1) in occupied:
                        blocked = True
            if blocked:
                break
            drop -= 1
        height = z2 - z1
        brick = (x1, y1, drop, x2, y2, drop + height)
        for x, y, z in cells(brick):
            occupied[(x, y, z)] = index
        placed.append((index, brick))
    return placed, occupied


def supports(placed, occupied):
    below = {index: set() for index, _ in placed}
    for index, brick in placed:
        x1, y1, z1, x2, y2, z2 = brick
        for x in range(x1, x2 + 1):
            for y in range(y1, y2 + 1):
                other = occupied.get((x, y, z1 - 1))
                if other is not None and other != index:
                    below[index].add(other)
    return below


def part_one(bricks):
    placed, occupied = settle(bricks)
    below = supports(placed, occupied)
    total = 0
    for index, _ in placed:
        above = [i for i, sup in below.items() if index in sup]
        if all(len(below[i]) > 1 for i in above):
            total += 1
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    bricks = parse(text)
    print("part 1:", part_one(bricks))


if __name__ == "__main__":
    main()
