# LeetCode 522. Longest Uncommon Subsequence II
# https://leetcode.com/problems/longest-uncommon-subsequence-ii/
# Accepted as Suryakant_16 on 2026-12-17 13:30:21 IST (102/102 testcases)

class Solution:
    def findLUSlength(self, strs: list[str]) -> int:
        best = -1
        n = len(strs)
        for i in range(n):
            s = strs[i]
            if len(s) <= best:
                continue
            ok = True
            for j in range(n):
                if i == j:
                    continue
                it = iter(strs[j])
                if all(c in it for c in s):
                    ok = False
                    break
            if ok:
                best = len(s)
        return best
