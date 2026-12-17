"""Advent of Code 2024, day 4."""

import sys
from pathlib import Path

WORD = "XMAS"


def parse(text):
    return [line.strip() for line in text.strip("\n").split("\n")]


def part_one(grid):
    rows, cols = len(grid), len(grid[0])
    total = 0
    for r in range(rows):
        for c in range(cols):
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if dr == 0 and dc == 0:
                        continue
                    ok = True
                    for k, ch in enumerate(WORD):
                        nr, nc = r + dr * k, c + dc * k
                        if not (0 <= nr < rows and 0 <= nc < cols) or grid[nr][nc] != ch:
                            ok = False
                            break
                    if ok:
                        total += 1
    return total


def part_two(grid):
    rows, cols = len(grid), len(grid[0])
    total = 0
    for r in range(1, rows - 1):
        for c in range(1, cols - 1):
            if grid[r][c] != "A":
                continue
            a = grid[r - 1][c - 1] + grid[r + 1][c + 1]
            b = grid[r - 1][c + 1] + grid[r + 1][c - 1]
            if a in ("MS", "SM") and b in ("MS", "SM"):
                total += 1
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid = parse(text)
    print("part 1:", part_one(grid))
    print("part 2:", part_two(grid))


if __name__ == "__main__":
    main()
