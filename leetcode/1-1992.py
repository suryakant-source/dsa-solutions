# LeetCode 1992. Find All Groups of Farmland
# https://leetcode.com/problems/find-all-groups-of-farmland/
# Accepted as Suryakant_16 on 2026-12-15 07:24:02 IST (220/220 testcases)

from typing import List

class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        res = []
        for i in range(m):
            row = land[i]
            for j in range(n):
                if row[j] != 1:
                    continue
                j2 = j
                while j2 + 1 < n and row[j2 + 1] == 1:
                    j2 += 1
                i2 = i
                while i2 + 1 < m and land[i2 + 1][j] == 1:
                    i2 += 1
                res.append([i, j, i2, j2])
                for a in range(i, i2 + 1):
                    ra = land[a]
                    for b in range(j, j2 + 1):
                        ra[b] = 0
        return res
