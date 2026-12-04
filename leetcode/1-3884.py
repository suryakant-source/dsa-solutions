# LeetCode 3884. First Matching Character From Both Ends
# https://leetcode.com/problems/first-matching-character-from-both-ends/
# Accepted as Suryakant_16 on 2026-12-04 07:23:15 IST (673/673 testcases)

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i
        return -1
