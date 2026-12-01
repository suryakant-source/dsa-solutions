# LeetCode 172. Factorial Trailing Zeroes
# https://leetcode.com/problems/factorial-trailing-zeroes/
# Accepted as Suryakant_16 on 2026-12-01 13:31:34 IST (500/500 testcases)

class Solution:
    def trailingZeroes(self, n: int) -> int:
        count = 0
        while n:
            n //= 5
            count += n
        return count
