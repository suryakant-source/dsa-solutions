# LeetCode 2256. Minimum Average Difference
# https://leetcode.com/problems/minimum-average-difference/
# Accepted as Suryakant_16 on 2026-12-08 07:26:20 IST (78/78 testcases)

from typing import List

class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        best = None
        best_i = -1
        left = 0
        for i in range(n):
            left += nums[i]
            right = total - left
            a = left // (i + 1)
            b = right // (n - i - 1) if n - i - 1 > 0 else 0
            d = abs(a - b)
            if best is None or d < best:
                best = d
                best_i = i
        return best_i
