# LeetCode 513. Find Bottom Left Tree Value
# https://leetcode.com/problems/find-bottom-left-tree-value/
# Accepted as Suryakant_16 on 2026-12-16 13:34:03 IST (79/79 testcases)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findBottomLeftValue(self, root: TreeNode | None) -> int:
        q = [root]
        for v in q: q.extend(x for x in (v.right, v.left) if x)
        return q[-1].val
