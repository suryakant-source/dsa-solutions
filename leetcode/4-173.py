# LeetCode 173. Binary Search Tree Iterator
# https://leetcode.com/problems/binary-search-tree-iterator/
# Accepted as Suryakant_16 on 2026-12-01 16:32:17 IST (61/61 testcases)

from typing import Optional

class BSTIterator:
    def __init__(self, root: Optional['TreeNode']):
        self.stack = []
        self._push_left(root)

    def _push_left(self, node):
        while node:
            self.stack.append(node)
            node = node.left

    def next(self) -> int:
        node = self.stack.pop()
        self._push_left(node.right)
        return node.val

    def hasNext(self) -> bool:
        return len(self.stack) > 0
