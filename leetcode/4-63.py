# LeetCode 63. Unique Paths II
# https://leetcode.com/problems/unique-paths-ii/
# Accepted as Suryakant_16 on 2026-11-22 16:34:09 IST (43/43 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

from typing import List

class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        m, n = len(obstacleGrid), len(obstacleGrid[0])
        if obstacleGrid[0][0] or obstacleGrid[m-1][n-1]:
            return 0
        dp = [0]*n
        dp[0] = 1
        for i in range(m):
            for j in range(n):
                if obstacleGrid[i][j]:
                    dp[j] = 0
                elif j > 0:
                    dp[j] += dp[j-1]
        return dp[n-1]
