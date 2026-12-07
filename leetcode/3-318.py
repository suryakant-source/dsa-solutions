# LeetCode 318. Maximum Product of Word Lengths
# https://leetcode.com/problems/maximum-product-of-word-lengths/
# Accepted as Suryakant_16 on 2026-12-07 13:27:19 IST (168/168 testcases)

from typing import List

class Solution:
    def maxProduct(self, words: List[str]) -> int:
        masks = []
        for w in words:
            m = 0
            for ch in w:
                m |= 1 << (ord(ch) - 97)
            masks.append((m, len(w)))
        best = 0
        n = len(masks)
        for i in range(n):
            for j in range(i + 1, n):
                if masks[i][0] & masks[j][0] == 0:
                    p = masks[i][1] * masks[j][1]
                    if p > best:
                        best = p
        return best
