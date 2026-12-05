# LeetCode 310. Minimum Height Trees
# https://leetcode.com/problems/minimum-height-trees/
# Accepted as Suryakant_16 on 2026-12-05 13:33:49 IST (71/71 testcases)

from typing import List
from collections import deque

class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n == 1:
            return [0]
        adj = [set() for _ in range(n)]
        for a, b in edges:
            adj[a].add(b)
            adj[b].add(a)
        leaves = deque(i for i in range(n) if len(adj[i]) == 1)
        remaining = n
        while remaining > 2:
            k = len(leaves)
            remaining -= k
            for _ in range(k):
                leaf = leaves.popleft()
                nb = adj[leaf].pop()
                adj[nb].discard(leaf)
                if len(adj[nb]) == 1:
                    leaves.append(nb)
        return list(leaves)
