"""Advent of Code 2025, day 7."""

import sys
from pathlib import Path


def parse(text):
    return [line.rstrip("\n") for line in text.strip("\n").split("\n")]


def start_col(grid):
    for r, row in enumerate(grid):
        if "S" in row:
            return r, row.index("S")
    raise ValueError("no start")


def part_one(grid):
    row, col = start_col(grid)
    active = {col}
    splits = 0
    for r in range(row + 1, len(grid)):
        nxt = set()
        for c in active:
            if c < len(grid[r]) and grid[r][c] == "^":
                splits += 1
                nxt.add(c - 1)
                nxt.add(c + 1)
            else:
                nxt.add(c)
        active = nxt
    return splits


def part_two(grid):
    row, col = start_col(grid)
    ways = {col: 1}
    for r in range(row + 1, len(grid)):
        nxt = {}
        for c, count in ways.items():
            if c < len(grid[r]) and grid[r][c] == "^":
                nxt[c - 1] = nxt.get(c - 1, 0) + count
                nxt[c + 1] = nxt.get(c + 1, 0) + count
            else:
                nxt[c] = nxt.get(c, 0) + count
        ways = nxt
    return sum(ways.values())


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid = parse(text)
    print("part 1:", part_one(grid))
    print("part 2:", part_two(grid))


if __name__ == "__main__":
    main()
