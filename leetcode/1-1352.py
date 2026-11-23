# LeetCode 1352. Product of the Last K Numbers
# https://leetcode.com/problems/product-of-the-last-k-numbers/
# Accepted as Suryakant_16 on 2026-11-23 07:25:55 IST (35/35 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

class ProductOfNumbers:

    def __init__(self):
        self.p = [1]

    def add(self, num: int) -> None:
        if num == 0:
            self.p = [1]
        else:
            self.p.append(self.p[-1] * num)

    def getProduct(self, k: int) -> int:
        if k >= len(self.p):
            return 0
        return self.p[-1] // self.p[len(self.p)-1-k]
