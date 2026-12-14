# LeetCode 478. Generate Random Point in a Circle
# https://leetcode.com/problems/generate-random-point-in-a-circle/
# Accepted as Suryakant_16 on 2026-12-14 10:29:17 IST (8/8 testcases)

import math
import random
from typing import List

class Solution:
    def __init__(self, radius: float, x_center: float, y_center: float):
        self.r = radius
        self.x = x_center
        self.y = y_center

    def randPoint(self) -> List[float]:
        theta = random.uniform(0.0, 2.0 * math.pi)
        dist = self.r * math.sqrt(random.random())
        return [self.x + dist * math.cos(theta), self.y + dist * math.sin(theta)]
