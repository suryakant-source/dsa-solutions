# LeetCode 451. Sort Characters By Frequency
# https://leetcode.com/problems/sort-characters-by-frequency/
# Accepted as Suryakant_16 on 2026-12-10 10:27:32 IST (33/33 testcases)

from collections import Counter

class Solution:
    def frequencySort(self, s: str) -> str:
        return ''.join(ch * cnt for ch, cnt in sorted(Counter(s).items(), key=lambda kv: -kv[1]))
