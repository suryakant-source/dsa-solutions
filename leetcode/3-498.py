# LeetCode 498. Diagonal Traverse
# https://leetcode.com/problems/diagonal-traverse/
# Accepted as Suryakant_16 on 2026-12-15 13:29:36 IST (33/33 testcases)

from typing import List

class Solution:
    def findDiagonalOrder(self, mat: List[List[int]]) -> List[int]:
        m, n = len(mat), len(mat[0])
        res = []
        for d in range(m + n - 1):
            if d % 2 == 0:
                r = d if d < m else m - 1
                c = d - r
                while r >= 0 and c < n:
                    res.append(mat[r][c])
                    r -= 1
                    c += 1
            else:
                c = d if d < n else n - 1
                r = d - c
                while c >= 0 and r < m:
                    res.append(mat[r][c])
                    r += 1
                    c -= 1
        return res
