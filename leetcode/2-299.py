# LeetCode 299. Bulls and Cows
# https://leetcode.com/problems/bulls-and-cows/
# Accepted as Suryakant_16 on 2026-12-05 10:27:56 IST (152/152 testcases)

from collections import Counter

class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls = sum(a == b for a, b in zip(secret, guess))
        cs = Counter(secret)
        cg = Counter(guess)
        total = sum(min(cs[k], cg[k]) for k in cs)
        return "%dA%dB" % (bulls, total - bulls)
