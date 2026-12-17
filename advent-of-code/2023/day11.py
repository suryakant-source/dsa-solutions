"""Advent of Code 2023, day 11."""

import sys
from pathlib import Path


def parse(text):
    grid = [line for line in text.split("\n") if line.strip()]
    galaxies = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"]
    return grid, galaxies


def distances(galaxies, grid, factor):
    rows, cols = len(grid), len(grid[0])
    empty_rows = [r for r in range(rows) if "#" not in grid[r]]
    empty_cols = [c for c in range(cols) if all(grid[r][c] != "#" for r in range(rows))]
    row_extra = [0] * (rows + 1)
    for r in empty_rows:
        row_extra[r + 1] = factor - 1
    for r in range(rows):
        row_extra[r + 1] += row_extra[r]
    col_extra = [0] * (cols + 1)
    for c in empty_cols:
        col_extra[c + 1] = factor - 1
    for c in range(cols):
        col_extra[c + 1] += col_extra[c]

    total = 0
    for i in range(len(galaxies)):
        for j in range(i + 1, len(galaxies)):
            r1, c1 = galaxies[i]
            r2, c2 = galaxies[j]
            if r1 > r2:
                r1, r2 = r2, r1
            if c1 > c2:
                c1, c2 = c2, c1
            total += (r2 - r1) + row_extra[r2] - row_extra[r1]
            total += (c2 - c1) + col_extra[c2] - col_extra[c1]
    return total


def part_one(grid, galaxies):
    return distances(galaxies, grid, 2)


def part_two(grid, galaxies):
    return distances(galaxies, grid, 1000000)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid, galaxies = parse(text)
    print("part 1:", part_one(grid, galaxies))
    print("part 2:", part_two(grid, galaxies))


if __name__ == "__main__":
    main()
