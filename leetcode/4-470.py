# LeetCode 470. Implement Rand10 Using Rand7
# https://leetcode.com/problems/implement-rand10-using-rand7/
# Accepted as Suryakant_16 on 2026-12-12 16:27:54 IST (12/12 testcases)

class Solution:
    def rand10(self) -> int:
        while True:
            idx = (rand7() - 1) * 7 + rand7()
            if idx <= 40:
                return idx % 10 + 1
