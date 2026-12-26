# 3842. Toggle Light Bulbs
# Difficulty: Easy
# Approach: Parity set. Toggle each bulb in a set: a value that appears an odd
#           number of times stays on, an even number of times ends off.
# Complexity: O(n log n) time for the final sort, O(n) space.
# Solved: 2026-12-26 (daily challenge)
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on = set()
        for b in bulbs:
            if b in on:
                on.remove(b)
            else:
                on.add(b)
        return sorted(on)
