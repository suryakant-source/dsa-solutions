# LeetCode 204. Count Primes
# https://leetcode.com/problems/count-primes/
# Accepted as Suryakant_16 on 2026-12-02 13:32:47 IST (182/182 testcases)

class Solution:
    def countPrimes(self, n: int) -> int:
        if n < 3:
            return 0
        sieve = bytearray([1]) * n
        sieve[0] = sieve[1] = 0
        i = 2
        while i * i < n:
            if sieve[i]:
                sieve[i * i:n:i] = bytearray(len(range(i * i, n, i)))
            i += 1
        return sum(sieve)
