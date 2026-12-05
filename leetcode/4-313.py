# LeetCode 313. Super Ugly Number
# https://leetcode.com/problems/super-ugly-number/
# Accepted as Suryakant_16 on 2026-12-05 16:30:39 IST (87/87 testcases)

from typing import List

class Solution:
    def nthSuperUglyNumber(self, n: int, primes: List[int]) -> int:
        k = len(primes)
        ugly = [1] * n
        idx = [0] * k
        vals = list(primes)
        for i in range(1, n):
            nxt = min(vals)
            ugly[i] = nxt
            for j in range(k):
                if vals[j] == nxt:
                    idx[j] += 1
                    vals[j] = ugly[idx[j]] * primes[j]
        return ugly[-1]
