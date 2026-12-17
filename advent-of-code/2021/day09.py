#!/usr/bin/env python3
"""AoC 2021 Day 9: Smoke Basin."""
import sys
from collections import deque


def main():
    grid = [[int(c) for c in l.strip()] for l in open("input.txt").read().splitlines() if l.strip()]
    H, W = len(grid), len(grid[0])
    lows = []
    for r in range(H):
        for c in range(W):
            h = grid[r][c]
            if all(not (0 <= r + dr < H and 0 <= c + dc < W) or grid[r + dr][c + dc] > h
                   for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                lows.append((r, c))
    print("Part 1:", sum(grid[r][c] + 1 for r, c in lows))

    seen = set()
    sizes = []
    for low in lows:
        if low in seen:
            continue
        q = deque([low])
        seen.add(low)
        n = 0
        while q:
            r, c = q.popleft()
            n += 1
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < H and 0 <= nc < W and (nr, nc) not in seen and grid[nr][nc] != 9:
                    seen.add((nr, nc))
                    q.append((nr, nc))
        sizes.append(n)
    sizes.sort(reverse=True)
    print("Part 2:", sizes[0] * sizes[1] * sizes[2])


if __name__ == "__main__":
    main()
