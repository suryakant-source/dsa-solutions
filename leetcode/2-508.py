# LeetCode 508. Most Frequent Subtree Sum
# https://leetcode.com/problems/most-frequent-subtree-sum/
# Accepted as Suryakant_16 on 2026-12-16 10:31:26 IST (58/58 testcases)

from typing import List, Optional
from collections import Counter

class Solution:
    def findFrequentTreeSum(self, root: Optional[TreeNode]) -> List[int]:
        counts = Counter()

        def dfs(node) -> int:
            if node is None:
                return 0
            total = node.val + dfs(node.left) + dfs(node.right)
            counts[total] += 1
            return total

        dfs(root)
        if not counts:
            return []
        best = max(counts.values())
        return [s for s, c in counts.items() if c == best]
