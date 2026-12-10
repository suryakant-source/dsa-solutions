# LeetCode 2295. Replace Elements in an Array
# https://leetcode.com/problems/replace-elements-in-an-array/
# Accepted as Suryakant_16 on 2026-12-10 07:26:12 IST (80/80 testcases)

from typing import List

class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        pos = {}
        for i, v in enumerate(nums):
            pos[v] = i
        for old, new in operations:
            i = pos.pop(old)
            nums[i] = new
            pos[new] = i
        return nums
