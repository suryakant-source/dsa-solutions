#!/usr/bin/env python3
"""AoC 2022 Day 8: Treetop Tree House."""
import sys


def main():
    grid = [[int(c) for c in line.strip()] for line in open("input.txt").read().splitlines() if line.strip()]
    H, W = len(grid), len(grid[0])
    p1 = 0
    best = 0
    for r in range(H):
        for c in range(W):
            h = grid[r][c]
            dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
            visible = False
            score = 1
            for dr, dc in dirs:
                rr, cc = r + dr, c + dc
                dist = 0
                blocked = False
                while 0 <= rr < H and 0 <= cc < W:
                    dist += 1
                    if grid[rr][cc] >= h:
                        blocked = True
                        break
                    rr += dr
                    cc += dc
                if not blocked:
                    visible = True
                score *= dist
            if visible:
                p1 += 1
            best = max(best, score)
    print("Part 1:", p1)
    print("Part 2:", best)


if __name__ == "__main__":
    main()
