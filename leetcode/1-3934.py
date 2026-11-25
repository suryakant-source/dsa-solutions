# LeetCode 3934. Smallest Unique Subarray
# https://leetcode.com/problems/smallest-unique-subarray/
# Accepted as Suryakant_16 on 2026-11-25 07:26:03 IST (719/719 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

from typing import List

class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        M1, M2 = 10**9 + 7, 10**9 + 9
        B1, B2 = 91138233, 97266353
        pw1 = [1]*(n+1)
        pw2 = [1]*(n+1)
        h1 = [0]*(n+1)
        h2 = [0]*(n+1)
        for i in range(n):
            pw1[i+1] = pw1[i]*B1 % M1
            pw2[i+1] = pw2[i]*B2 % M2
            h1[i+1] = (h1[i]*B1 + nums[i]) % M1
            h2[i+1] = (h2[i]*B2 + nums[i]) % M2

        def exists(L):
            seen = {}
            for i in range(n - L + 1):
                x1 = (h1[i+L] - h1[i]*pw1[L]) % M1
                x2 = (h2[i+L] - h2[i]*pw2[L]) % M2
                key = (x1, x2)
                seen[key] = seen.get(key, 0) + 1
            return any(v == 1 for v in seen.values())

        lo, hi = 1, n
        while lo < hi:
            mid = (lo + hi)//2
            if exists(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
