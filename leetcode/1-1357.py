# LeetCode 1357. Apply Discount Every n Orders
# https://leetcode.com/problems/apply-discount-every-n-orders/
# Accepted as Suryakant_16 on 2026-11-30 07:24:07 IST (25/25 testcases)

from typing import List

class Cashier:
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.price = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.count += 1
        total = sum(self.price[p] * a for p, a in zip(product, amount))
        if self.count % self.n == 0:
            total -= total * self.discount / 100
        return total
