# LeetCode 563. Binary Tree Tilt
# Difficulty: Easy
# Status: Accepted (Python3)
# Solved: Dec 25, 2026
# Pattern: Post-order traversal returning subtree sums while accumulating abs(left - right) at each node.

class Solution:
    def findTilt(self, root: Optional[TreeNode]) -> int:
        self.total = 0

        def walk(node):
            if node is None:
                return 0
            left = walk(node.left)
            right = walk(node.right)
            self.total += abs(left - right)
            return left + right + node.val

        walk(root)
        return self.total
