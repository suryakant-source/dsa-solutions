# LeetCode 1844. Replace All Digits with Characters
# https://leetcode.com/problems/replace-all-digits-with-characters/
# Accepted as Suryakant_16 on 2026-12-13 07:23:27 IST (99/99 testcases)

class Solution:
    def replaceDigits(self, s: str) -> str:
        res = list(s)
        for i in range(1, len(s), 2):
            res[i] = chr(ord(s[i - 1]) + int(s[i]))
        return ''.join(res)
