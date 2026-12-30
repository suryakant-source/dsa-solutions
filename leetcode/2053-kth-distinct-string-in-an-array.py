# 2053. Kth Distinct String in an Array
# Difficulty: Easy
# Topic: Hash Table, Counting
# Approach: Count occurrences, then walk the array in order and take the k-th string
#           whose count is 1.
# Complexity: O(n) time, O(n) space.
# Solved: 2026-12-30 (daily challenge). Python: bounds are tiny, no language tradeoff.
from collections import Counter


class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        counts = Counter(arr)
        for s in arr:
            if counts[s] == 1:
                k -= 1
                if k == 0:
                    return s
        return ""
