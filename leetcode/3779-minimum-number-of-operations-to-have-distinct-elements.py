# LeetCode 3779. Minimum Number of Operations to Have Distinct Elements
# https://leetcode.com/problems/minimum-number-of-operations-to-have-distinct-elements/
# Difficulty: Medium
# Status: Accepted (Python3), 728 / 728 testcases passed
# Solved: Dec 20, 2026 07:23 IST
# Pattern: after k operations the array left is nums[3k:], so find the shortest distinct suffix by scanning
# from the right until a repeat appears; its start index s needs k = ceil(s / 3) operations.
# Complexity: O(n) time, O(n) space.

class Solution:
    def minOperations(self, nums: List[int]) -> int:
        seen = set()
        start = 0
        for i in range(len(nums) - 1, -1, -1):
            v = nums[i]
            if v in seen:
                start = i + 1
                break
            seen.add(v)
        return (start + 2) // 3
