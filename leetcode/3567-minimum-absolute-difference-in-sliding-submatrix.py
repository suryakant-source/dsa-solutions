# LeetCode 3567. Minimum Absolute Difference in Sliding Submatrix
# https://leetcode.com/problems/minimum-absolute-difference-in-sliding-submatrix/
# Difficulty: Medium
# Status: Accepted (Python3), 723 / 723 testcases passed
# Solved: Dec 19, 2026 07:23 IST
# Pattern: for each k x k window dedupe the values, sort them, and take the smallest gap between neighbours;
# a window with a single distinct value answers 0.
# Complexity: O((m-k+1)(n-k+1) k^2 log k) time, O(k^2) space.

class Solution:
    def minAbsDiff(self, grid: List[List[int]], k: int) -> List[List[int]]:
        m = len(grid)
        n = len(grid[0])
        ans = []
        for i in range(m - k + 1):
            row = []
            for j in range(n - k + 1):
                vals = set()
                for r in range(i, i + k):
                    gr = grid[r]
                    for c in range(j, j + k):
                        vals.add(gr[c])
                if len(vals) < 2:
                    row.append(0)
                else:
                    s = sorted(vals)
                    row.append(min(s[t + 1] - s[t] for t in range(len(s) - 1)))
            ans.append(row)
        return ans
