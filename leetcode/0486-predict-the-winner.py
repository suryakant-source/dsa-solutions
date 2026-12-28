# 486. Predict the Winner
# Difficulty: Medium
# Topic: Game Theory, Dynamic Programming
# Approach: dp[i] holds the best score difference the player to move can force on the
#           interval starting at i of the current length. Extending the interval by one,
#           dp[i] = max(nums[i] - dp[i+1], nums[j] - dp[i]) where dp[i] still holds the
#           shorter interval that starts at i.
# Complexity: O(n^2) time, O(n) space.
# Solved: 2026-12-28
class Solution:
    def predictTheWinner(self, nums: list[int]) -> bool:
        n = len(nums)
        dp = nums[:]
        for length in range(2, n + 1):
            for i in range(0, n - length + 1):
                j = i + length - 1
                dp[i] = max(nums[i] - dp[i + 1], nums[j] - dp[i])
        return dp[0] >= 0
