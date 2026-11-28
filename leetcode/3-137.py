# LeetCode 137. Single Number II
# https://leetcode.com/problems/single-number-ii/
# Accepted as Suryakant_16 on 2026-11-28 13:27:43 IST (16/16 testcases)

from typing import List

class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        ones = 0
        twos = 0
        for x in nums:
            ones = (ones ^ x) & ~twos
            twos = (twos ^ x) & ~ones
        return ones
