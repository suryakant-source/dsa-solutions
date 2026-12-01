# LeetCode 1201. Ugly Number III
# https://leetcode.com/problems/ugly-number-iii/
# Accepted as Suryakant_16 on 2026-12-01 07:23:29 IST (53/53 testcases)

from math import gcd

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x, y):
            return x // gcd(x, y) * y
        ab = lcm(a, b)
        bc = lcm(b, c)
        ca = lcm(c, a)
        abc = lcm(ab, c)
        def count(x):
            return x // a + x // b + x // c - x // ab - x // bc - x // ca + x // abc
        lo, hi = 1, 2 * 10**9
        while lo < hi:
            mid = (lo + hi) // 2
            if count(mid) >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo
