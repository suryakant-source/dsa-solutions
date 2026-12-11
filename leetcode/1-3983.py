# LeetCode 3983. Subsequence After One Replacement
# https://leetcode.com/problems/subsequence-after-one-replacement/
# Accepted as Suryakant_16 on 2026-12-11 07:24:51 IST (1000/1000 testcases)

from bisect import bisect_left

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        pos = {c: [] for c in 'abcdefghijklmnopqrstuvwxyz'}
        for j, ch in enumerate(t):
            pos[ch].append(j)
        INF = m + 1
        pre = [INF] * (n + 1)
        pre[0] = 0
        cur = 0
        for i in range(n):
            lst = pos[s[i]]
            k = bisect_left(lst, cur)
            if k == len(lst):
                break
            cur = lst[k] + 1
            pre[i + 1] = cur
        if pre[n] <= m:
            return True
        R = [-1] * (n + 1)
        R[n] = m
        cur = m
        for i in range(n - 1, -1, -1):
            lst = pos[s[i]]
            k = bisect_left(lst, cur) - 1
            if k < 0:
                break
            R[i] = lst[k]
            cur = lst[k]
        for k in range(n):
            if pre[k] == INF or R[k + 1] < 0:
                continue
            if pre[k] < R[k + 1]:
                return True
        return False
