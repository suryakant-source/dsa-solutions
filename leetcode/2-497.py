# LeetCode 497. Random Point in Non-overlapping Rectangles
# https://leetcode.com/problems/random-point-in-non-overlapping-rectangles/
# Accepted as Suryakant_16 on 2026-12-15 10:32:17 IST (35/35 testcases)

from typing import List
from bisect import bisect_left
import random

class Solution:
    def __init__(self, rects: List[List[int]]):
        self.rects = rects
        self.pref = []
        total = 0
        for x1, y1, x2, y2 in rects:
            total += (x2 - x1 + 1) * (y2 - y1 + 1)
            self.pref.append(total)

    def pick(self) -> List[int]:
        k = random.randint(1, self.pref[-1])
        i = bisect_left(self.pref, k)
        x1, y1, x2, y2 = self.rects[i]
        before = self.pref[i - 1] if i > 0 else 0
        idx = k - before - 1
        w = x2 - x1 + 1
        return [x1 + idx % w, y1 + idx // w]
