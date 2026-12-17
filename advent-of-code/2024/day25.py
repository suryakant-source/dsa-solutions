"""Advent of Code 2024, day 25."""

import sys
from pathlib import Path


def parse(text):
    blocks = [b for b in text.strip().split("\n\n") if b.strip()]
    locks, keys = [], []
    for block in blocks:
        rows = [line for line in block.strip().split("\n") if line.strip()]
        heights = [sum(1 for row in rows if row[c] == "#") - 1 for c in range(len(rows[0]))]
        if rows[0][0] == "#":
            locks.append(heights)
        else:
            keys.append(heights)
    return locks, keys


def part_one(locks, keys):
    space = 5
    total = 0
    for lock in locks:
        for key in keys:
            if all(lock[c] + key[c] <= space for c in range(len(lock))):
                total += 1
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    locks, keys = parse(text)
    print("locks:", len(locks), "keys:", len(keys))
    print("part 1:", part_one(locks, keys))


if __name__ == "__main__":
    main()
