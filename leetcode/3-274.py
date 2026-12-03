# LeetCode 274. H-Index
# https://leetcode.com/problems/h-index/
# Accepted as Suryakant_16 on 2026-12-03 13:29:11 IST (83/83 testcases)

from typing import List

class Solution:
    def hIndex(self, citations: List[int]) -> int:
        n = len(citations)
        cnt = [0] * (n + 1)
        for c in citations:
            cnt[min(c, n)] += 1
        tot = 0
        for h in range(n, -1, -1):
            tot += cnt[h]
            if tot >= h:
                return h
        return 0
