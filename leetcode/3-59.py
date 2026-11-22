# LeetCode 59. Spiral Matrix II
# https://leetcode.com/problems/spiral-matrix-ii/
# Accepted as Suryakant_16 on 2026-11-22 13:38:52 IST (20/20 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

from typing import List
class Solution:
    def generateMatrix(self, n: int) -> List[List[int]]:
        m = [[0]*n for _ in range(n)]
        dirs = ((0,1),(1,0),(0,-1),(-1,0))
        d = r = c = 0
        for v in range(1, n*n+1):
            m[r][c] = v
            nr, nc = r+dirs[d][0], c+dirs[d][1]
            if nr < 0 or nr >= n or nc < 0 or nc >= n or m[nr][nc]:
                d = (d+1) % 4
                nr, nc = r+dirs[d][0], c+dirs[d][1]
            r, c = nr, nc
        return m
