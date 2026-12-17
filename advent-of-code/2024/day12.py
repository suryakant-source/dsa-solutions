"""Advent of Code 2024, day 12."""

import sys
from pathlib import Path

DIRS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def parse(text):
    return [line.strip() for line in text.strip().split("\n") if line.strip()]


def regions(grid):
    rows, cols = len(grid), len(grid[0])
    seen = [[False] * cols for _ in range(rows)]
    out = []
    for r in range(rows):
        for c in range(cols):
            if seen[r][c]:
                continue
            plant = grid[r][c]
            stack = [(r, c)]
            seen[r][c] = True
            cells = []
            while stack:
                cr, cc = stack.pop()
                cells.append((cr, cc))
                for dr, dc in DIRS:
                    nr, nc = cr + dr, cc + dc
                    if 0 <= nr < rows and 0 <= nc < cols and not seen[nr][nc] and grid[nr][nc] == plant:
                        seen[nr][nc] = True
                        stack.append((nr, nc))
            out.append(cells)
    return out


def part_one(grid):
    total = 0
    for cells in regions(grid):
        area = len(cells)
        perimeter = 0
        cellset = set(cells)
        for r, c in cells:
            for dr, dc in DIRS:
                if (r + dr, c + dc) not in cellset:
                    perimeter += 1
        total += area * perimeter
    return total


def part_two(grid):
    total = 0
    for cells in regions(grid):
        area = len(cells)
        cellset = set(cells)
        edges = set()
        for r, c in cells:
            for dr, dc in DIRS:
                if (r + dr, c + dc) not in cellset:
                    edges.add((r, c, dr, dc))
        sides = 0
        for r, c, dr, dc in edges:
            if dr != 0:
                neighbour = (r, c + 1, dr, dc)
            else:
                neighbour = (r + 1, c, dr, dc)
            if neighbour not in edges:
                sides += 1
        total += area * sides
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid = parse(text)
    print("part 1:", part_one(grid))
    print("part 2:", part_two(grid))


if __name__ == "__main__":
    main()
