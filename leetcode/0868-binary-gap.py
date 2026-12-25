# LeetCode 868. Binary Gap
# Difficulty: Easy
# Status: Accepted (Python3)
# Solved: Dec 25, 2026
# Pattern: Scan set bits of n and take the widest gap between consecutive ones.

class Solution:
    def binaryGap(self, n: int) -> int:
        last = -1
        best = 0
        index = 0
        while n:
            if n & 1:
                if last >= 0:
                    best = max(best, index - last)
                last = index
            n >>= 1
            index += 1
        return best
