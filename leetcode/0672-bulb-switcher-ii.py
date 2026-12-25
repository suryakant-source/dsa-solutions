# LeetCode 672. Bulb Switcher II
# Difficulty: Medium
# Status: Accepted (Python3)
# Solved: Dec 25, 2026
# Pattern: Case analysis on n and presses; only the first three bulbs matter and m >= 3 saturates at 8 states (POTD Dec 25).

class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        # n == 1: buttons 2 and 3 do nothing, buttons 1 and 4 both flip the bulb.
        if n == 1:
            return 2 if presses > 0 else 1
        # n == 2: buttons 2 and 3 are complements, so one press gives 3 states
        # and two or more presses give all 4.
        if n == 2:
            if presses == 0:
                return 1
            if presses == 1:
                return 3
            return 4
        # n >= 3: the four buttons act independently on the first three bulbs,
        # giving 1, 4, 7 and 8 reachable states.
        if presses == 0:
            return 1
        if presses == 1:
            return 4
        if presses == 2:
            return 7
        return 8
