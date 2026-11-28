# LeetCode 133. Clone Graph
# https://leetcode.com/problems/clone-graph/
# Accepted as Suryakant_16 on 2026-11-28 10:29:28 IST (22/22 testcases)

from typing import Optional

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        clones = {node.val: Node(node.val)}
        stack = [node]
        while stack:
            cur = stack.pop()
            clone = clones[cur.val]
            for nei in cur.neighbors:
                if nei.val not in clones:
                    clones[nei.val] = Node(nei.val)
                    stack.append(nei)
                clone.neighbors.append(clones[nei.val])
        return clones[node.val]
