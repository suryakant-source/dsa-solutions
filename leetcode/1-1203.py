# LeetCode 1203. Sort Items by Groups Respecting Dependencies
# https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/
# Accepted as Suryakant_16 on 2026-12-03 07:26:06 IST (18/18 testcases)

from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        from collections import defaultdict, deque
        gid = m
        for i in range(n):
            if group[i] == -1:
                group[i] = gid
                gid += 1
        G = gid
        item_adj = [[] for _ in range(n)]
        item_indeg = [0] * n
        grp_adj = [[] for _ in range(G)]
        grp_indeg = [0] * G
        for i in range(n):
            for j in beforeItems[i]:
                item_adj[j].append(i)
                item_indeg[i] += 1
                if group[j] != group[i]:
                    grp_adj[group[j]].append(group[i])
                    grp_indeg[group[i]] += 1

        def topo(adj, indeg):
            q = deque([i for i in range(len(indeg)) if indeg[i] == 0])
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return order

        item_order = topo(item_adj, item_indeg)
        if len(item_order) != n:
            return []
        grp_order = topo(grp_adj, grp_indeg)
        if len(grp_order) != G:
            return []
        items_in_group = defaultdict(list)
        for it in item_order:
            items_in_group[group[it]].append(it)
        res = []
        for g in grp_order:
            res.extend(items_in_group[g])
        return res
