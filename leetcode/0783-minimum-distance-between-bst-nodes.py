# LeetCode 783. Minimum Distance Between BST Nodes
# Difficulty: Easy
# Status: Accepted (Python3)
# Solved: Dec 25, 2026
# Pattern: In-order traversal gives sorted values; answer is the smallest gap between neighbours.

class Solution:
    def minDiffInBST(self, root: TreeNode | None) -> int:
        values = []

        def walk(node):
            if node is None:
                return
            walk(node.left)
            values.append(node.val)
            walk(node.right)

        walk(root)
        return min(b - a for a, b in zip(values, values[1:]))
