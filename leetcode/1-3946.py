# LeetCode 3946. Maximum Number of Items From Sale I
# https://leetcode.com/problems/maximum-number-of-items-from-sale-i/
# Accepted as Suryakant_16 on 2026-11-27 07:28:11 IST (764/764 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

from typing import List
from collections import defaultdict

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        factors = [it[0] for it in items]
        val = []
        for i in range(n):
            fi = factors[i]
            cnt = 0
            for j in range(n):
                if j != i and factors[j] % fi == 0:
                    cnt += 1
            val.append(1 + cnt)
        by_price = defaultdict(list)
        for i, it in enumerate(items):
            by_price[it[1]].append(val[i])
        NEG = -10**9
        dp0 = [NEG] * (budget + 1)
        dp0[0] = 0
        ans = 0
        for p in sorted(by_price.keys(), reverse=True):
            dp1 = [NEG] * (budget + 1)
            for v in by_price[p]:
                for c in range(budget, p - 1, -1):
                    best = dp0[c - p]
                    if dp1[c - p] > best:
                        best = dp1[c - p]
                    if best > NEG:
                        nv = best + v
                        if nv > dp1[c]:
                            dp1[c] = nv
            for c in range(budget + 1):
                v = dp1[c]
                if v > NEG:
                    tot = v + (budget - c) // p
                    if tot > ans:
                        ans = tot
                if dp1[c] > dp0[c]:
                    dp0[c] = dp1[c]
        return ans
