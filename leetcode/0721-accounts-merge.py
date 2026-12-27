# 721. Accounts Merge
# Difficulty: Medium
# Topic: Union-Find
# Approach: Union every email in an account with the account's first email, then
#           group emails by their DSU root and attach the name recorded for the root.
# Complexity: O(total emails * alpha) time near-linear, O(total emails) space.
# Solved: 2026-12-27
class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        parent = {}
        owner = {}

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra

        for acc in accounts:
            name = acc[0]
            for e in acc[1:]:
                if e not in parent:
                    parent[e] = e
                    owner[e] = name
            first = acc[1]
            for e in acc[2:]:
                union(first, e)

        groups = {}
        for e in parent:
            groups.setdefault(find(e), []).append(e)

        res = []
        for root, emails in groups.items():
            res.append([owner[root]] + sorted(emails))
        return res
