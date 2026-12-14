# LeetCode 2088. Count Fertile Pyramids in a Land
# https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
# Accepted as Suryakant_16 on 2026-12-14 07:24:23 IST (49/49 testcases)

from typing import List

class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        total = 0
        f = [[0] * n for _ in range(m)]
        for i in range(m - 1, -1, -1):
            for j in range(n):
                if grid[i][j]:
                    if i + 1 < m:
                        lo = f[i + 1][j - 1] if j > 0 else 0
                        hi = f[i + 1][j + 1] if j + 1 < n else 0
                        f[i][j] = 1 + min(lo, f[i + 1][j], hi)
                    else:
                        f[i][j] = 1
                    total += f[i][j] - 1
        g = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if grid[i][j]:
                    if i > 0:
                        lo = g[i - 1][j - 1] if j > 0 else 0
                        hi = g[i - 1][j + 1] if j + 1 < n else 0
                        g[i][j] = 1 + min(lo, g[i - 1][j], hi)
                    else:
                        g[i][j] = 1
                    total += g[i][j] - 1
        return total
