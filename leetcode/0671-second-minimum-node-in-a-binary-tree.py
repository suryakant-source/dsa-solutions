# LeetCode 671. Second Minimum Node In a Binary Tree
# Difficulty: Easy
# Status: Accepted (Python3)
# Solved: Dec 25, 2026
# Pattern: Root holds the minimum; walk the tree tracking the smallest value strictly greater than it.

class Solution:
    def findSecondMinimumValue(self, root: TreeNode | None) -> int:
        smallest = root.val
        second = float("inf")

        def walk(node):
            nonlocal second
            if node is None:
                return
            if smallest < node.val < second:
                second = node.val
            walk(node.left)
            walk(node.right)

        walk(root)
        return -1 if second == float("inf") else int(second)
