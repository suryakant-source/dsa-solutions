# LeetCode 303. Range Sum Query - Immutable
# Difficulty: Easy
# Status: Accepted (Python3)
# Solved: Dec 25, 2026
# Pattern: Prefix sums built once in __init__, each query answered in O(1).

class NumArray:
    def __init__(self, nums: list[int]):
        self.prefix = [0]
        for value in nums:
            self.prefix.append(self.prefix[-1] + value)

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right + 1] - self.prefix[left]
