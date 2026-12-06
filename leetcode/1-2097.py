# LeetCode 2097. Valid Arrangement of Pairs
# https://leetcode.com/problems/valid-arrangement-of-pairs/
# Accepted as Suryakant_16 on 2026-12-06 07:25:31 IST (41/41 testcases)

from collections import defaultdict, deque
from typing import List

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        graph = defaultdict(deque)
        indeg = defaultdict(int)
        outdeg = defaultdict(int)
        for u, v in pairs:
            graph[u].append(v)
            outdeg[u] += 1
            indeg[v] += 1
        start = pairs[0][0]
        for node in graph:
            if outdeg[node] - indeg[node] == 1:
                start = node
                break
        stack = [start]
        path = []
        while stack:
            while graph[stack[-1]]:
                stack.append(graph[stack[-1]].popleft())
            path.append(stack.pop())
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
