# LeetCode 464. Can I Win
# https://leetcode.com/problems/can-i-win/
# Accepted as Suryakant_16 on 2026-12-11 13:32:57 IST (58/58 testcases)

class Solution:
    def canIWin(self, maxChoosableInteger: int, desiredTotal: int) -> bool:
        M = maxChoosableInteger
        if desiredTotal <= 0:
            return True
        if M * (M + 1) // 2 < desiredTotal:
            return False
        memo = {}
        def can(mask, rem):
            if mask in memo:
                return memo[mask]
            for i in range(1, M + 1):
                b = 1 << (i - 1)
                if mask & b:
                    continue
                if i >= rem or not can(mask | b, rem - i):
                    memo[mask] = True
                    return True
            memo[mask] = False
            return False
        return can(0, desiredTotal)
