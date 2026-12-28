# 877. Stone Game
# Difficulty: Medium
# Topic: Game Theory, Dynamic Programming
# Approach: Same interval DP as Predict the Winner: dp[i] = best score difference for
#           the player to move on the interval starting at i. First player wins when the
#           difference is positive.
# Complexity: O(n^2) time, O(n) space.
# Solved: 2026-12-28
class Solution:
    def stoneGame(self, piles: list[int]) -> bool:
        n = len(piles)
        dp = piles[:]
        for length in range(2, n + 1):
            for i in range(0, n - length + 1):
                j = i + length - 1
                dp[i] = max(piles[i] - dp[i + 1], piles[j] - dp[i])
        return dp[0] > 0
