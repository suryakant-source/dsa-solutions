# LeetCode 491. Non-decreasing Subsequences
# https://leetcode.com/problems/non-decreasing-subsequences/
# Accepted as Suryakant_16 on 2026-12-14 16:30:50 IST (58/58 testcases)

from typing import List

class Solution:
    def findSubsequences(self, nums: List[int]) -> List[List[int]]:
        res = []
        n = len(nums)

        def dfs(start: int, path: List[int]) -> None:
            if len(path) >= 2:
                res.append(path[:])
            used = set()
            for i in range(start, n):
                if path and nums[i] < path[-1]:
                    continue
                if nums[i] in used:
                    continue
                used.add(nums[i])
                path.append(nums[i])
                dfs(i + 1, path)
                path.pop()

        dfs(0, [])
        return res
