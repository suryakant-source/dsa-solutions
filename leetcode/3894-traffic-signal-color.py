# 3894. Traffic Signal Color
# Difficulty: Easy
# Approach: Direct rule check on the timer value.
# Complexity: O(1) time, O(1) space.
# Solved: 2026-12-27 (daily challenge)
class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"
