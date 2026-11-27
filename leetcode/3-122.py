# LeetCode 122. Best Time to Buy and Sell Stock II
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/
# Accepted as Suryakant_16 on 2026-11-27 13:35:03 IST (203/203 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(1, len(prices)):
            if prices[i] > prices[i - 1]:
                profit += prices[i] - prices[i - 1]
        return profit
