# LeetCode 3500. Minimum Cost to Divide Array Into Subarrays
# https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/
# Difficulty: Hard
# Status: Accepted (Python3), 759 / 759 testcases passed
# Solved: Dec 18, 2026 07:24 IST
# Pattern: prefix DP; the k*i term folds into a per-start penalty so the subarray index drops out.
# Complexity: O(n^2) time, O(n) space.

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        P = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]
        W = C[n]
        INF = float("inf")
        dp = [INF] * (n + 1)
        dp[0] = 0
        for j in range(1, n + 1):
            best = INF
            for i in range(j):
                v = dp[i] + P[j] * (C[j] - C[i]) + k * (W - C[i])
                if v < best:
                    best = v
            dp[j] = best
        return dp[n]
