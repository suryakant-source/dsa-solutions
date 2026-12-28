# 3964. Minimum Lights to Illuminate a Road
# Difficulty: Medium
# Topic: Array, Prefix Sum, Greedy
# Approach: Difference array marks every position the existing bulbs already light.
#           Then scan left to right: at the first dark position place a new bulb as far
#           right as it can go (i + 1) and jump past everything that bulb covers.
# Complexity: O(n) time, O(n) space.
# Solved: 2026-12-28 (daily challenge)
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                lo = max(0, i - v)
                hi = min(n - 1, i + v)
                diff[lo] += 1
                diff[hi + 1] -= 1
        covered = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            covered[i] = cur > 0
        count = 0
        i = 0
        while i < n:
            if covered[i]:
                i += 1
                continue
            pos = i + 1 if i + 1 < n else i
            count += 1
            i = min(n - 1, pos + 1) + 1
        return count
