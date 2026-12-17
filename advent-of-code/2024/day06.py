"""Advent of Code 2024, day 6."""

import sys
from pathlib import Path

DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def parse(text):
    return [list(line.rstrip()) for line in text.strip("\n").split("\n")]


def find_guard(grid):
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "^":
                return r, c
    raise ValueError("no guard")


def walk(grid, start):
    rows, cols = len(grid), len(grid[0])
    r, c = start
    d = 0
    seen = set()
    visited = set()
    while True:
        if (r, c, d) in seen:
            return visited, True
        seen.add((r, c, d))
        visited.add((r, c))
        dr, dc = DIRS[d]
        nr, nc = r + dr, c + dc
        if not (0 <= nr < rows and 0 <= nc < cols):
            return visited, False
        if grid[nr][nc] == "#":
            d = (d + 1) % 4
        else:
            r, c = nr, nc


def part_one(grid):
    visited, _ = walk(grid, find_guard(grid))
    return len(visited)


def part_two(grid):
    start = find_guard(grid)
    visited, _ = walk(grid, start)
    count = 0
    for r, c in visited:
        if (r, c) == start:
            continue
        if grid[r][c] == "#":
            continue
        grid[r][c] = "#"
        _, loop = walk(grid, start)
        grid[r][c] = "."
        if loop:
            count += 1
    return count


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid = parse(text)
    print("part 1:", part_one(grid))
    print("part 2:", part_two(grid))


if __name__ == "__main__":
    main()
