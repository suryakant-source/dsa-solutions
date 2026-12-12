# LeetCode 3732. Maximum Product of Three Elements After One Replacement
# https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/
# Accepted as Suryakant_16 on 2026-12-12 07:23:44 IST (821/821 testcases)

from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        vals = sorted(nums)
        best = max(vals[-1] * vals[-2] * vals[-3], vals[-1] * vals[0] * vals[1])
        abss = sorted((abs(x) for x in nums), reverse=True)
        return max(best, 100000 * abss[0] * abss[1])
