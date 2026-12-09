# LeetCode 447. Number of Boomerangs
# https://leetcode.com/problems/number-of-boomerangs/
# Accepted as Suryakant_16 on 2026-12-09 13:32:14 IST (32/32 testcases)

from typing import List

class Solution:
    def numberOfBoomerangs(self, points: List[List[int]]) -> int:
        total = 0
        for x1, y1 in points:
            d = {}
            for x2, y2 in points:
                dist = (x1 - x2) ** 2 + (y1 - y2) ** 2
                d[dist] = d.get(dist, 0) + 1
            for v in d.values():
                total += v * (v - 1)
        return total
