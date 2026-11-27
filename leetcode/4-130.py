# LeetCode 130. Surrounded Regions
# https://leetcode.com/problems/surrounded-regions/
# Accepted as Suryakant_16 on 2026-11-27 16:30:56 IST (59/59 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

from typing import List
from collections import deque

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return
        m, n = len(board), len(board[0])
        q = deque()
        for i in range(m):
            for j in (0, n - 1):
                if board[i][j] == 'O':
                    q.append((i, j))
        for j in range(n):
            for i in (0, m - 1):
                if board[i][j] == 'O':
                    q.append((i, j))
        seen = set(q)
        while q:
            i, j = q.popleft()
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ni, nj = i + di, j + dj
                if 0 <= ni < m and 0 <= nj < n and board[ni][nj] == 'O' and (ni, nj) not in seen:
                    seen.add((ni, nj))
                    q.append((ni, nj))
        for i in range(m):
            for j in range(n):
                if board[i][j] == 'O' and (i, j) not in seen:
                    board[i][j] = 'X'
