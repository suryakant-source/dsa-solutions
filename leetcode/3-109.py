# LeetCode 109. Convert Sorted List to Binary Search Tree
# https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree/
# Accepted as Suryakant_16 on 2026-11-26 13:36:20 IST (32/32 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

from typing import Optional

class Solution:
    def sortedListToBST(self, head: Optional[ListNode]) -> Optional[TreeNode]:
        vals = []
        while head:
            vals.append(head.val)
            head = head.next

        def build(l, r):
            if l > r:
                return None
            m = (l + r) // 2
            node = TreeNode(vals[m])
            node.left = build(l, m - 1)
            node.right = build(m + 1, r)
            return node

        return build(0, len(vals) - 1)
