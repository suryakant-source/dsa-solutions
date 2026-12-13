# LeetCode 477. Total Hamming Distance
# https://leetcode.com/problems/total-hamming-distance/
# Accepted as Suryakant_16 on 2026-12-13 16:37:33 IST (46/46 testcases)

from typing import List

class Solution:
    def totalHammingDistance(self, nums: List[int]) -> int:
        n = len(nums)
        total = 0
        for b in range(32):
            ones = 0
            for x in nums:
                ones += (x >> b) & 1
            total += ones * (n - ones)
        return total
