# LeetCode 457. Circular Array Loop
# https://leetcode.com/problems/circular-array-loop/
# Accepted as Suryakant_16 on 2026-12-11 10:28:42 IST (46/46 testcases)

from typing import List

class Solution:
    def circularArrayLoop(self, nums: List[int]) -> bool:
        n = len(nums)
        dead = [False] * n
        for i in range(n):
            if dead[i]:
                continue
            pos = {}
            j = i
            sign = nums[i] > 0
            while True:
                if dead[j] or nums[j] == 0 or (nums[j] > 0) != sign:
                    break
                if j in pos:
                    if len(pos) - pos[j] >= 2:
                        return True
                    break
                pos[j] = len(pos)
                j = (j + nums[j]) % n
            for k in pos:
                dead[k] = True
        return False
