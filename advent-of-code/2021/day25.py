#!/usr/bin/env python3
"""AoC 2021 Day 25: Sea Cucumber (day 25 has a single part)."""
import sys


def step(grid):
    H, W = len(grid), len(grid[0])
    moved = False
    new = [row[:] for row in grid]
    for r in range(H):
        for c in range(W):
            if grid[r][c] == ">":
                nc = (c + 1) % W
                if grid[r][nc] == ".":
                    new[r][nc] = ">"
                    new[r][c] = "."
                    moved = True
    grid2 = new
    new = [row[:] for row in grid2]
    for r in range(H):
        for c in range(W):
            if grid2[r][c] == "v":
                nr = (r + 1) % H
                if grid2[nr][c] == ".":
                    new[nr][c] = "v"
                    new[r][c] = "."
                    moved = True
    return new, moved


def main():
    grid = [list(l.strip()) for l in open("input.txt").read().splitlines() if l.strip()]
    n = 0
    while True:
        grid, moved = step(grid)
        n += 1
        if not moved:
            break
    print("Part 1:", n)


if __name__ == "__main__":
    main()
