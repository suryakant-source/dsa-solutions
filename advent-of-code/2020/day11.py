#!/usr/bin/env python3
"""AoC 2020 Day 11: Seating System."""
import sys

DIRS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def step(grid, part):
    H, W = len(grid), len(grid[0])
    out = []
    changed = False
    for r in range(H):
        row = ""
        for c in range(W):
            if grid[r][c] == ".":
                row += "."
                continue
            occupied = 0
            for dr, dc in DIRS:
                rr, cc = r + dr, c + dc
                if part == 1:
                    if 0 <= rr < H and 0 <= cc < W and grid[rr][cc] == "#":
                        occupied += 1
                else:
                    while 0 <= rr < H and 0 <= cc < W:
                        if grid[rr][cc] == "#":
                            occupied += 1
                            break
                        if grid[rr][cc] == "L":
                            break
                        rr += dr
                        cc += dc
            limit = 4 if part == 1 else 5
            if grid[r][c] == "L" and occupied == 0:
                row += "#"
                changed = True
            elif grid[r][c] == "#" and occupied >= limit:
                row += "L"
                changed = True
            else:
                row += grid[r][c]
        out.append(row)
    return out, changed


def main():
    base = [l.strip() for l in open("input.txt").read().splitlines() if l.strip()]
    for part in (1, 2):
        grid = list(base)
        while True:
            grid, changed = step(grid, part)
            if not changed:
                break
        print(f"Part {part}:", sum(row.count("#") for row in grid))


if __name__ == "__main__":
    main()
