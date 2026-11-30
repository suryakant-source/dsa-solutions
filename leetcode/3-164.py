# LeetCode 164. Maximum Gap
# https://leetcode.com/problems/maximum-gap/
# Accepted as Suryakant_16 on 2026-11-30 13:26:24 IST (46/46 testcases)

from typing import List

class Solution:
    def maximumGap(self, nums: List[int]) -> int:
        n = len(nums)
        if n < 2:
            return 0
        lo, hi = min(nums), max(nums)
        if lo == hi:
            return 0
        size = max(1, (hi - lo) // (n - 1))
        buckets = {}
        for x in nums:
            i = (x - lo) // size
            if i in buckets:
                b = buckets[i]
                b[0] = min(b[0], x)
                b[1] = max(b[1], x)
            else:
                buckets[i] = [x, x]
        best = 0
        prev_max = None
        for i in sorted(buckets):
            mn, mx = buckets[i]
            if prev_max is not None:
                best = max(best, mn - prev_max)
            prev_max = mx
        return best
