# LeetCode 481. Magical String
# https://leetcode.com/problems/magical-string/
# Accepted as Suryakant_16 on 2026-12-14 13:34:42 IST (64/64 testcases)

class Solution:
    def magicalString(self, n: int) -> int:
        s = [1, 2, 2]
        i = 2
        while len(s) < n:
            nxt = 1 if s[-1] == 2 else 2
            for _ in range(s[i]):
                s.append(nxt)
            i += 1
        return s[:n].count(1)
