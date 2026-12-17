#!/usr/bin/env python3
"""AoC 2021 Day 15: Chiton."""
import heapq
import sys


def lowest(grid):
    H, W = len(grid), len(grid[0])
    INF = float("inf")
    dist = [[INF] * W for _ in range(H)]
    dist[0][0] = 0
    pq = [(0, 0, 0)]
    while pq:
        d, r, c = heapq.heappop(pq)
        if d > dist[r][c]:
            continue
        if (r, c) == (H - 1, W - 1):
            return d
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < H and 0 <= nc < W:
                nd = d + grid[nr][nc]
                if nd < dist[nr][nc]:
                    dist[nr][nc] = nd
                    heapq.heappush(pq, (nd, nr, nc))
    return dist[H - 1][W - 1]


def main():
    grid = [[int(ch) for ch in l.strip()] for l in open("input.txt").read().splitlines() if l.strip()]
    print("Part 1:", lowest(grid))
    H, W = len(grid), len(grid[0])
    big = [[0] * (W * 5) for _ in range(H * 5)]
    for r in range(H * 5):
        for c in range(W * 5):
            v = grid[r % H][c % W] + r // H + c // W
            big[r][c] = (v - 1) % 9 + 1
    print("Part 2:", lowest(big))


if __name__ == "__main__":
    main()
