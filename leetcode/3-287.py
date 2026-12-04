# LeetCode 287. Find the Duplicate Number
# https://leetcode.com/problems/find-the-duplicate-number/
# Accepted as Suryakant_16 on 2026-12-04 13:31:17 IST (59/59 testcases)

from typing import List

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = nums[0]
        fast = nums[0]
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        return slow
