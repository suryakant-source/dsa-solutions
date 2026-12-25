# LeetCode 859. Buddy Strings
# Difficulty: Easy
# Status: Accepted (Python3)
# Solved: Dec 25, 2026
# Pattern: Equal strings need a repeated character; otherwise exactly two mismatched positions that swap.

class Solution:
    def buddyStrings(self, s: str, goal: str) -> bool:
        if len(s) != len(goal):
            return False
        if s == goal:
            return len(set(s)) < len(s)
        diff = [(a, b) for a, b in zip(s, goal) if a != b]
        return len(diff) == 2 and diff[0] == diff[1][::-1]
