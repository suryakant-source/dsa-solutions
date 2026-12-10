# LeetCode 456. 132 Pattern
# https://leetcode.com/problems/132-pattern/
# Accepted as Suryakant_16 on 2026-12-10 16:34:12 IST (111/111 testcases)

from typing import List

class Solution:
    def find132pattern(self, nums: List[int]) -> bool:
        stack = []
        second = float('-inf')
        for x in reversed(nums):
            if x < second:
                return True
            while stack and stack[-1] < x:
                second = stack.pop()
            stack.append(x)
        return False
