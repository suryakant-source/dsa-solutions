"""Advent of Code 2025, day 4."""

import sys
from pathlib import Path


def parse(text):
    return [list(line.strip()) for line in text.strip().split("\n") if line.strip()]


def neighbours(grid, r, c):
    rows, cols = len(grid), len(grid[0])
    total = 0
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "@":
                total += 1
    return total


def part_one(grid):
    count = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == "@" and neighbours(grid, r, c) < 4:
                count += 1
    return count


def part_two(grid):
    grid = [row[:] for row in grid]
    total = 0
    while True:
        doomed = []
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "@" and neighbours(grid, r, c) < 4:
                    doomed.append((r, c))
        if not doomed:
            return total
        for r, c in doomed:
            grid[r][c] = "."
        total += len(doomed)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid = parse(text)
    print("part 1:", part_one(grid))
    print("part 2:", part_two(grid))


if __name__ == "__main__":
    main()
