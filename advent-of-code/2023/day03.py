"""Advent of Code 2023, day 3."""

import sys
from pathlib import Path


def parse(text):
    return [line for line in text.split("\n") if line.strip()]


def part_one(grid):
    rows, cols = len(grid), len(grid[0])
    total = 0
    for r in range(rows):
        c = 0
        while c < cols:
            if grid[r][c].isdigit():
                start = c
                while c < cols and grid[r][c].isdigit():
                    c += 1
                number = int(grid[r][start:c])
                touched = False
                for rr in range(max(0, r - 1), min(rows, r + 2)):
                    for cc in range(max(0, start - 1), min(cols, c + 1)):
                        ch = grid[rr][cc]
                        if not ch.isdigit() and ch != ".":
                            touched = True
                if touched:
                    total += number
            else:
                c += 1
    return total


def part_two(grid):
    rows, cols = len(grid), len(grid[0])
    total = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "*":
                continue
            numbers = set()
            for rr in range(max(0, r - 1), min(rows, r + 2)):
                cc = max(0, c - 1)
                while cc < min(cols, c + 2):
                    if grid[rr][cc].isdigit():
                        end = cc
                        while end < cols and grid[rr][end].isdigit():
                            end += 1
                        start = cc
                        while start > 0 and grid[rr][start - 1].isdigit():
                            start -= 1
                        numbers.add(int(grid[rr][start:end]))
                        cc = end
                    else:
                        cc += 1
            if len(numbers) == 2:
                a, b = sorted(numbers)
                total += a * b
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid = parse(text)
    print("part 1:", part_one(grid))
    print("part 2:", part_two(grid))


if __name__ == "__main__":
    main()
