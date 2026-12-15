# LeetCode 503. Next Greater Element II
# https://leetcode.com/problems/next-greater-element-ii/
# Accepted as Suryakant_16 on 2026-12-15 16:26:54 IST (223/223 testcases)

from typing import List

class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [-1] * n
        stack = []
        for i in range(2 * n):
            v = nums[i % n]
            while stack and nums[stack[-1]] < v:
                res[stack.pop()] = v
            if i < n:
                stack.append(i)
        return res
