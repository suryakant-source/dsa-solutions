# LeetCode 187. Repeated DNA Sequences
# https://leetcode.com/problems/repeated-dna-sequences/
# Accepted as Suryakant_16 on 2026-12-02 10:27:20 IST (505/505 testcases)

from typing import List

class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        seen = set()
        repeated = set()
        for i in range(len(s) - 9):
            sub = s[i:i + 10]
            if sub in seen:
                repeated.add(sub)
            else:
                seen.add(sub)
        return list(repeated)
