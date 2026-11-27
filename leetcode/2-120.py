# LeetCode 120. Triangle
# https://leetcode.com/problems/triangle/
# Accepted as Suryakant_16 on 2026-11-27 10:35:01 IST (46/46 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

from typing import List

class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        dp = triangle[-1][:]
        for row in range(len(triangle) - 2, -1, -1):
            for j in range(len(triangle[row])):
                dp[j] = triangle[row][j] + min(dp[j], dp[j + 1])
        return dp[0]
