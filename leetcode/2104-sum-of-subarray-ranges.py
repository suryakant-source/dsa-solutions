# LeetCode 2104. Sum of Subarray Ranges
# https://leetcode.com/problems/sum-of-subarray-ranges/
# Difficulty: Medium
# Status: Accepted (Python3), 71 / 71 testcases passed
# Solved: Dec 20, 2026 07:23 IST
# Pattern: fix the left end and extend the right end, carrying the running min and max, so every
# subarray's range is added in O(1) per step.
# Complexity: O(n^2) time, O(1) space (n <= 1000).

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)
        total = 0
        for i in range(n):
            lo = hi = nums[i]
            for j in range(i + 1, n):
                v = nums[j]
                if v < lo:
                    lo = v
                elif v > hi:
                    hi = v
                total += hi - lo
        return total
