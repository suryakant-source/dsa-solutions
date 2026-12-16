# LeetCode 516. Longest Palindromic Subsequence
# https://leetcode.com/problems/longest-palindromic-subsequence/
# Accepted as Suryakant_16 on 2026-12-16 16:29:55 IST (86/86 testcases)

class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        n = len(s)
        dp = [[0] * n for _ in s]
        for i in range(n - 1, -1, -1):
            dp[i][i] = 1
            for j in range(i + 1, n):
                dp[i][j] = 2 + dp[i+1][j-1] if s[i] == s[j] else max(dp[i+1][j], dp[i][j-1])
        return dp[0][-1]
