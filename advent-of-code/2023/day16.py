"""Advent of Code 2023, day 16."""

import sys
from pathlib import Path

MIRROR = {
    ("/", (0, 1)): [(-1, 0)],
    ("/", (0, -1)): [(1, 0)],
    ("/", (-1, 0)): [(0, 1)],
    ("/", (1, 0)): [(0, -1)],
    ("\\", (0, 1)): [(1, 0)],
    ("\\", (0, -1)): [(-1, 0)],
    ("\\", (-1, 0)): [(0, -1)],
    ("\\", (1, 0)): [(0, 1)],
}


def parse(text):
    return [line for line in text.split("\n") if line.strip()]


def energised(grid, start=(0, 0, 0, 1)):
    rows, cols = len(grid), len(grid[0])
    seen = set()
    stack = [start]
    lit = set()
    while stack:
        r, c, dr, dc = stack.pop()
        if not (0 <= r < rows and 0 <= c < cols):
            continue
        if (r, c, dr, dc) in seen:
            continue
        seen.add((r, c, dr, dc))
        lit.add((r, c))
        ch = grid[r][c]
        if (ch, (dr, dc)) in MIRROR:
            for ndr, ndc in MIRROR[(ch, (dr, dc))]:
                stack.append((r + ndr, c + ndc, ndr, ndc))
        elif ch == "|" and dc != 0:
            stack.append((r - 1, c, -1, 0))
            stack.append((r + 1, c, 1, 0))
        elif ch == "-" and dr != 0:
            stack.append((r, c - 1, 0, -1))
            stack.append((r, c + 1, 0, 1))
        else:
            stack.append((r + dr, c + dc, dr, dc))
    return len(lit)


def part_two(grid):
    rows, cols = len(grid), len(grid[0])
    best = 0
    for c in range(cols):
        best = max(best, energised(grid, (0, c, 1, 0)))
        best = max(best, energised(grid, (rows - 1, c, -1, 0)))
    for r in range(rows):
        best = max(best, energised(grid, (r, 0, 0, 1)))
        best = max(best, energised(grid, (r, cols - 1, 0, -1)))
    return best


def part_one(grid):
    return energised(grid)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid = parse(text)
    print("part 1:", part_one(grid))
    print("part 2:", part_two(grid))


if __name__ == "__main__":
    main()
