# LeetCode 473. Matchsticks to Square
# https://leetcode.com/problems/matchsticks-to-square/
# Accepted as Suryakant_16 on 2026-12-12 13:34:06 IST (195/195 testcases)

from typing import List

class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        total = sum(matchsticks)
        if total % 4 != 0:
            return False
        target = total // 4
        sticks = sorted(matchsticks, reverse=True)
        if sticks[0] > target:
            return False
        sides = [0, 0, 0, 0]

        def dfs(i: int) -> bool:
            if i == len(sticks):
                return True
            seen = set()
            for k in range(4):
                if sides[k] in seen:
                    continue
                if sides[k] + sticks[i] <= target:
                    seen.add(sides[k])
                    sides[k] += sticks[i]
                    if dfs(i + 1):
                        return True
                    sides[k] -= sticks[i]
                if sides[k] == 0:
                    break
            return False

        return dfs(0)
