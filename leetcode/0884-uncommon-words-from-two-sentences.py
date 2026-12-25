# LeetCode 884. Uncommon Words from Two Sentences
# Difficulty: Easy
# Status: Accepted (Python3)
# Solved: Dec 25, 2026
# Pattern: Count words across both sentences and keep the ones appearing exactly once.

from collections import Counter


class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        counts = Counter(s1.split()) + Counter(s2.split())
        return [word for word, times in counts.items() if times == 1]
