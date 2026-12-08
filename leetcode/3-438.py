# LeetCode 438. Find All Anagrams in a String
# https://leetcode.com/problems/find-all-anagrams-in-a-string/
# Accepted as Suryakant_16 on 2026-12-08 13:27:07 IST (66/66 testcases)

from typing import List
from collections import Counter

class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        np_ = len(p)
        res = []
        if len(s) < np_:
            return res
        need = Counter(p)
        have = Counter(s[:np_])
        if have == need:
            res.append(0)
        for i in range(np_, len(s)):
            have[s[i]] += 1
            left = s[i - np_]
            have[left] -= 1
            if have[left] == 0:
                del have[left]
            if have == need:
                res.append(i - np_ + 1)
        return res
