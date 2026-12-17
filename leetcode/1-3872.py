# LeetCode 3872. Longest Arithmetic Sequence After Changing At Most One Element
# https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
# Accepted as Suryakant_16 on 2026-12-17 07:28:50 IST (911/911 testcases)

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        left = [1] * n
        right = [1] * n
        for i in range(1, n):
            if i >= 2 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2
        for i in range(n - 2, -1, -1):
            if i + 2 <= n - 1 and nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2
        ans = max(left)
        for i in range(1, n):
            ans = max(ans, left[i - 1] + 1)
        for i in range(n - 1):
            ans = max(ans, right[i + 1] + 1)
        for i in range(1, n - 1):
            gap = nums[i + 1] - nums[i - 1]
            if gap % 2 == 0:
                d = gap // 2
                l = left[i - 1] if (i >= 2 and nums[i - 1] - nums[i - 2] == d) else 1
                r = right[i + 1] if (i + 2 <= n - 1 and nums[i + 2] - nums[i + 1] == d) else 1
                ans = max(ans, l + 1 + r)
        return ans
