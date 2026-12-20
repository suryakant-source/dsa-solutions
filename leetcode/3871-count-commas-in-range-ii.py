# LeetCode 3871. Count Commas in Range II
# https://leetcode.com/problems/count-commas-in-range-ii/
# Difficulty: Medium
# Status: Accepted (Python3), 1100 / 1100 testcases passed
# Solved: Dec 20, 2026 07:23 IST
# Pattern: a number with d digits carries (d - 1) // 3 commas, so walk the digit blocks 10^(d-1)..10^d-1
# that intersect [1, n] and multiply each block's size by its comma count.
# Complexity: O(log n) time, O(1) space.

class Solution:
    def countCommas(self, n: int) -> int:
        total = 0
        digits = 1
        lo = 1
        while lo <= n:
            hi = lo * 10 - 1
            if hi > n:
                hi = n
            total += (hi - lo + 1) * ((digits - 1) // 3)
            digits += 1
            lo *= 10
        return total
