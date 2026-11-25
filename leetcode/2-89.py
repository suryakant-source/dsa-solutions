# LeetCode 89. Gray Code
# https://leetcode.com/problems/gray-code/
# Accepted as Suryakant_16 on 2026-11-25 10:30:41 IST (16/16 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

from typing import List

class Solution:
    def grayCode(self, n: int) -> List[int]:
        return [i ^ (i >> 1) for i in range(1 << n)]
