#!/usr/bin/env python3
"""AoC 2021 Day 11: Dumbo Octopus."""
import sys


def step(grid):
    H, W = len(grid), len(grid[0])
    for r in range(H):
        for c in range(W):
            grid[r][c] += 1
    flashed = set()
    changed = True
    while changed:
        changed = False
        for r in range(H):
            for c in range(W):
                if grid[r][c] > 9 and (r, c) not in flashed:
                    flashed.add((r, c))
                    changed = True
                    for dr in (-1, 0, 1):
                        for dc in (-1, 0, 1):
                            nr, nc = r + dr, c + dc
                            if (dr or dc) and 0 <= nr < H and 0 <= nc < W:
                                grid[nr][nc] += 1
    for r, c in flashed:
        grid[r][c] = 0
    return len(flashed)


def main():
    base = [[int(ch) for ch in l.strip()] for l in open("input.txt").read().splitlines() if l.strip()]
    grid = [row[:] for row in base]
    total = 0
    for _ in range(100):
        total += step(grid)
    print("Part 1:", total)
    grid = [row[:] for row in base]
    n = len(grid) * len(grid[0])
    i = 0
    while True:
        i += 1
        if step(grid) == n:
            print("Part 2:", i)
            break


if __name__ == "__main__":
    main()
