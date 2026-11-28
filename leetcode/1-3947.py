# LeetCode 3947. Maximum Number of Items From Sale II
# https://leetcode.com/problems/maximum-number-of-items-from-sale-ii/
# Accepted as Suryakant_16 on 2026-11-28 07:26:08 IST (875/875 testcases)

from typing import List
from collections import defaultdict

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        cnt = defaultdict(int)
        maxf = 0
        for f, p in items:
            cnt[f] += 1
            if f > maxf:
                maxf = f
        mc = [0] * (maxf + 1)
        for f in cnt:
            for m in range(f, maxf + 1, f):
                mc[f] += cnt.get(m, 0)
        p_min = min(p for _, p in items)
        dbl = defaultdict(int)
        for f, p in items:
            out = mc[f] - 1
            if out > 0:
                dbl[p] += out
        remaining = budget
        total = 0
        limit = 2 * p_min
        for p in sorted(dbl):
            if p >= limit or remaining < p:
                break
            take = min(dbl[p], remaining // p)
            total += 2 * take
            remaining -= take * p
        total += remaining // p_min
        return total
