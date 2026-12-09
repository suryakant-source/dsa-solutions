# LeetCode 2301. Match Substring After Replacement
# https://leetcode.com/problems/match-substring-after-replacement/
# Accepted as Suryakant_16 on 2026-12-09 07:25:33 IST (117/117 testcases)

from typing import List

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        rep = {}
        for o, nch in mappings:
            rep.setdefault(o, set()).add(nch)
        n, m = len(s), len(sub)
        for i in range(n - m + 1):
            ok = True
            for j in range(m):
                c = s[i + j]
                d = sub[j]
                if c == d:
                    continue
                if c not in rep.get(d, ()):
                    ok = False
                    break
            if ok:
                return True
        return False
