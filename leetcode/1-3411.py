# LeetCode 3411. Maximum Subarray With Equal Products
# https://leetcode.com/problems/maximum-subarray-with-equal-products/
# Accepted as Suryakant_16 on 2026-11-24 07:27:15 IST (865/865 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

from math import gcd
from typing import List

class Solution:
    def maxLength(self, nums: List[int]) -> int:
        n = len(nums)
        best = 0
        for i in range(n):
            p, g, l = 1, 0, 1
            for j in range(i, n):
                p *= nums[j]
                g = gcd(g, nums[j])
                l = l // gcd(l, nums[j]) * nums[j]
                if p == l * g:
                    if j - i + 1 > best:
                        best = j - i + 1
        return best
