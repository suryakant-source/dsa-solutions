# 307. Range Sum Query - Mutable
# Difficulty: Medium
# Topic: Segment Tree (Fenwick tree)
# Approach: Binary indexed tree over the array: point updates add the delta at one index,
#           and a range sum is the difference of two prefix sums.
# Complexity: O(log n) per update and per query, O(n) space.
# Solved: 2026-12-28
class NumArray:

    def __init__(self, nums: list[int]):
        self.n = len(nums)
        self.nums = nums[:]
        self.tree = [0] * (self.n + 1)
        for i, v in enumerate(nums):
            self._add(i + 1, v)

    def _add(self, i, delta):
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i

    def _prefix(self, i):
        s = 0
        while i > 0:
            s += self.tree[i]
            i -= i & -i
        return s

    def update(self, index: int, val: int) -> None:
        self._add(index + 1, val - self.nums[index])
        self.nums[index] = val

    def sumRange(self, left: int, right: int) -> int:
        return self._prefix(right + 1) - self._prefix(left)
