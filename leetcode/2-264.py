# LeetCode 264. Ugly Number II
# https://leetcode.com/problems/ugly-number-ii/
# Accepted as Suryakant_16 on 2026-12-03 10:28:55 IST (596/596 testcases)

class Solution:
    def nthUglyNumber(self, n: int) -> int:
        ugly = [1] * n
        i2 = i3 = i5 = 0
        for k in range(1, n):
            nxt = min(ugly[i2] * 2, ugly[i3] * 3, ugly[i5] * 5)
            ugly[k] = nxt
            if nxt == ugly[i2] * 2:
                i2 += 1
            if nxt == ugly[i3] * 3:
                i3 += 1
            if nxt == ugly[i5] * 5:
                i5 += 1
        return ugly[-1]
