#!/usr/bin/env python3
"""AoC 2022 Day 12: Hill Climbing Algorithm."""
import sys
from collections import deque


def main():
    grid = [list(l.strip()) for l in open("input.txt").read().splitlines() if l.strip()]
    H, W = len(grid), len(grid[0])
    start = end = None
    for r in range(H):
        for c in range(W):
            if grid[r][c] == "S":
                start = (r, c)
            elif grid[r][c] == "E":
                end = (r, c)

    def height(ch):
        if ch == "S":
            return 0
        if ch == "E":
            return 25
        return ord(ch) - ord("a")

    def bfs(starts):
        dist = {s: 0 for s in starts}
        q = deque(starts)
        while q:
            r, c = q.popleft()
            if (r, c) == end:
                return dist[(r, c)]
            for dr, dc in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < H and 0 <= nc < W and (nr, nc) not in dist:
                    if height(grid[nr][nc]) <= height(grid[r][c]) + 1:
                        dist[(nr, nc)] = dist[(r, c)] + 1
                        q.append((nr, nc))
        return None

    print("Part 1:", bfs([start]))
    starts = [(r, c) for r in range(H) for c in range(W) if height(grid[r][c]) == 0]
    print("Part 2:", bfs(starts))


if __name__ == "__main__":
    main()
