# 684. Redundant Connection
# Difficulty: Medium
# Topic: Union-Find
# Approach: Add edges one by one with DSU; the first edge whose endpoints already
#           share a root is the one that closes the cycle.
# Complexity: O(n * alpha(n)) time, O(n) space.
# Solved: 2026-12-27
class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        n = len(edges)
        parent = list(range(n + 1))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for u, v in edges:
            ru, rv = find(u), find(v)
            if ru == rv:
                return [u, v]
            parent[rv] = ru
        return []
