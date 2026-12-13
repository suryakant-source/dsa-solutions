# LeetCode 475. Heaters
# https://leetcode.com/problems/heaters/
# Accepted as Suryakant_16 on 2026-12-13 13:34:12 IST (30/30 testcases)

from typing import List
from bisect import bisect_left

class Solution:
    def findRadius(self, houses: List[int], heaters: List[int]) -> int:
        heaters.sort()
        k = len(heaters)
        best = 0
        for h in houses:
            i = bisect_left(heaters, h)
            d = float('inf')
            if i < k:
                d = heaters[i] - h
            if i > 0:
                d = min(d, h - heaters[i - 1])
            if d > best:
                best = d
        return best
