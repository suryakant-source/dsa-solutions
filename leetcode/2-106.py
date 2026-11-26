# LeetCode 106. Construct Binary Tree from Inorder and Postorder Traversal
# https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/
# Accepted as Suryakant_16 on 2026-11-26 10:35:11 IST (202/202 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

from typing import List, Optional

class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        pos = {v: i for i, v in enumerate(inorder)}

        def build(il, ir, pl, pr):
            if il > ir:
                return None
            root = TreeNode(postorder[pr])
            k = pos[postorder[pr]]
            left_size = k - il
            root.left = build(il, k-1, pl, pl+left_size-1)
            root.right = build(k+1, ir, pl+left_size, pr-1)
            return root

        return build(0, len(inorder)-1, 0, len(postorder)-1)
