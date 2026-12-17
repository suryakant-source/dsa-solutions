# LeetCode 523. Continuous Subarray Sum
# https://leetcode.com/problems/continuous-subarray-sum/
# Accepted as Suryakant_16 on 2026-12-17 16:30:57 IST (105/105 testcases)

class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        first = {0: -1}
        run = 0
        for i in range(len(nums)):
            run += nums[i]
            rem = run % k
            if rem in first:
                if i - first[rem] >= 2:
                    return True
            else:
                first[rem] = i
        return False
