# LeetCode 2076. Process Restricted Friend Requests
# https://leetcode.com/problems/process-restricted-friend-requests/
# Accepted as Suryakant_16 on 2026-11-29 07:24:58 IST (49/49 testcases)

from typing import List

class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        result = []
        for u, v in requests:
            ru, rv = find(u), find(v)
            if ru == rv:
                result.append(True)
                continue
            ok = True
            for x, y in restrictions:
                rx, ry = find(x), find(y)
                if (rx == ru and ry == rv) or (rx == rv and ry == ru):
                    ok = False
                    break
            if ok:
                parent[ru] = rv
            result.append(ok)
        return result
