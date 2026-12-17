# LeetCode 519. Random Flip Matrix
# https://leetcode.com/problems/random-flip-matrix/
# Accepted as Suryakant_16 on 2026-12-17 10:28:41 IST (20/20 testcases)

import random

class Solution:

    def __init__(self, m: int, n: int):
        self.m = m
        self.n = n
        self.total = m * n
        self.mp = {}

    def flip(self) -> list[int]:
        r = random.randrange(self.total)
        idx = self.mp.get(r, r)
        self.total -= 1
        self.mp[r] = self.mp.get(self.total, self.total)
        return [idx // self.n, idx % self.n]

    def reset(self) -> None:
        self.total = self.m * self.n
        self.mp = {}
