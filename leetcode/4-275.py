# LeetCode 275. H-Index II
# https://leetcode.com/problems/h-index-ii/
# Accepted as Suryakant_16 on 2026-12-03 16:32:54 IST (83/83 testcases)

from typing import List

class Solution:
    def hIndex(self, citations: List[int]) -> int:
        n = len(citations)
        lo, hi = 0, n
        while lo < hi:
            mid = (lo + hi) // 2
            if citations[mid] >= n - mid:
                hi = mid
            else:
                lo = mid + 1
        return n - lo
