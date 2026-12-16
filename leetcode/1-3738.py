# LeetCode 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element
# https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/
# Accepted as Suryakant_16 on 2026-12-16 07:24:33 IST (579/579 testcases)

from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0
        end_run = [1] * n
        for i in range(1, n):
            end_run[i] = end_run[i - 1] + 1 if nums[i] >= nums[i - 1] else 1
        start_run = [1] * n
        for i in range(n - 2, -1, -1):
            start_run[i] = start_run[i + 1] + 1 if nums[i] <= nums[i + 1] else 1
        ans = max(end_run)
        for i in range(n - 1):
            if end_run[i] + 1 > ans:
                ans = end_run[i] + 1
        for i in range(1, n):
            if 1 + start_run[i] > ans:
                ans = 1 + start_run[i]
        for k in range(n - 2):
            if nums[k] <= nums[k + 2]:
                cand = end_run[k] + 1 + start_run[k + 2]
                if cand > ans:
                    ans = cand
        return ans
