# LeetCode 3741. Minimum Distance Between Three Equal Elements II
# https://leetcode.com/problems/minimum-distance-between-three-equal-elements-ii/
# Difficulty: Medium
# Status: Accepted (Python3), 979 / 979 testcases passed
# Solved: Dec 19, 2026 07:23 IST
# Pattern: for sorted i < j < k the distance is 2 * (k - i), so only the closest three equal indices matter;
# keep each value's positions and check every consecutive triple.
# Complexity: O(n) time, O(n) space.

class Solution:
    def minimumDistance(self, nums: List[int]) -> int:
        pos = {}
        best = -1
        for i, v in enumerate(nums):
            p = pos.setdefault(v, [])
            p.append(i)
            if len(p) >= 3:
                d = 2 * (p[-1] - p[-3])
                if best == -1 or d < best:
                    best = d
        return best
