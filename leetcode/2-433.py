# LeetCode 433. Minimum Genetic Mutation
# https://leetcode.com/problems/minimum-genetic-mutation/
# Accepted as Suryakant_16 on 2026-12-08 10:32:27 IST (20/20 testcases)

from typing import List

class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: List[str]) -> int:
        bank_set = set(bank)
        if endGene not in bank_set:
            return -1
        seen = {startGene}
        frontier = [startGene]
        steps = 0
        while frontier:
            nxt = []
            for g in frontier:
                if g == endGene:
                    return steps
                for i in range(8):
                    for c in 'ACGT':
                        if c == g[i]:
                            continue
                        h = g[:i] + c + g[i + 1:]
                        if h in bank_set and h not in seen:
                            seen.add(h)
                            nxt.append(h)
            frontier = nxt
            steps += 1
        return -1
