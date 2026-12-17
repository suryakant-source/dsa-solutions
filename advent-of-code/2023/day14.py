"""Advent of Code 2023, day 14."""

import sys
from pathlib import Path


def parse(text):
    return [list(line) for line in text.split("\n") if line.strip()]


def tilt_north(grid):
    rows, cols = len(grid), len(grid[0])
    for c in range(cols):
        target = 0
        for r in range(rows):
            if grid[r][c] == "#":
                target = r + 1
            elif grid[r][c] == "O":
                if r != target:
                    grid[target][c] = "O"
                    grid[r][c] = "."
                target += 1
    return grid


def tilt_west(grid):
    rows, cols = len(grid), len(grid[0])
    for r in range(rows):
        target = 0
        for c in range(cols):
            if grid[r][c] == "#":
                target = c + 1
            elif grid[r][c] == "O":
                if c != target:
                    grid[r][target] = "O"
                    grid[r][c] = "."
                target += 1
    return grid


def tilt_south(grid):
    rows, cols = len(grid), len(grid[0])
    for c in range(cols):
        target = rows - 1
        for r in range(rows - 1, -1, -1):
            if grid[r][c] == "#":
                target = r - 1
            elif grid[r][c] == "O":
                if r != target:
                    grid[target][c] = "O"
                    grid[r][c] = "."
                target -= 1
    return grid


def tilt_east(grid):
    rows, cols = len(grid), len(grid[0])
    for r in range(rows):
        target = cols - 1
        for c in range(cols - 1, -1, -1):
            if grid[r][c] == "#":
                target = c - 1
            elif grid[r][c] == "O":
                if c != target:
                    grid[r][target] = "O"
                    grid[r][c] = "."
                target -= 1
    return grid


def spin(grid):
    tilt_north(grid)
    tilt_west(grid)
    tilt_south(grid)
    tilt_east(grid)
    return grid


def part_two(grid, cycles=1000000000):
    seen = {}
    step = 0
    while step < cycles:
        key = tuple("".join(row) for row in grid)
        if key in seen:
            period = step - seen[key]
            remaining = (cycles - step) % period
            for _ in range(remaining):
                spin(grid)
            return load(grid)
        seen[key] = step
        spin(grid)
        step += 1
    return load(grid)


def load(grid):
    rows = len(grid)
    return sum(rows - r for r in range(rows) for ch in grid[r] if ch == "O")


def part_one(grid):
    return load(tilt_north(grid))


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid = parse(text)
    print("part 1:", part_one(grid))
    print("part 2:", part_two(parse(text)))


if __name__ == "__main__":
    main()
