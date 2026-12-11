# LeetCode 467. Unique Substrings in Wraparound String
# https://leetcode.com/problems/unique-substrings-in-wraparound-string/
# Accepted as Suryakant_16 on 2026-12-11 16:32:15 IST (82/82 testcases)

class Solution:
    def findSubstringInWraproundString(self, p: str) -> int:
        best = {}
        total = 0
        cur = 0
        for i, ch in enumerate(p):
            if i > 0 and (ord(ch) - ord(p[i - 1])) % 26 == 1:
                cur += 1
            else:
                cur = 1
            if cur > best.get(ch, 0):
                total += cur - best.get(ch, 0)
                best[ch] = cur
        return total
