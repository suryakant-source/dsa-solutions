# LeetCode 260. Single Number III
# https://leetcode.com/problems/single-number-iii/
# Accepted as Suryakant_16 on 2026-12-02 16:43:42 IST (35/35 testcases)

from typing import List

class Solution:
    def singleNumber(self, nums: List[int]) -> List[int]:
        xor = 0
        for x in nums:
            xor ^= x
        low = xor & -xor
        a = b = 0
        for x in nums:
            if x & low:
                a ^= x
            else:
                b ^= x
        return [a, b]
