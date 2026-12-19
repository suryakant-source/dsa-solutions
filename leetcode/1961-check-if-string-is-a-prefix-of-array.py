# LeetCode 1961. Check If String Is a Prefix of Array
# https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
# Difficulty: Easy
# Status: Accepted (Python3), 349 / 349 testcases passed
# Solved: Dec 19, 2026 07:23 IST
# Pattern: build the concatenation of the first k words until it is at least as long as s, then compare.
# Complexity: O(total characters of words) time, O(len(s)) space.

class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        built = ""
        for w in words:
            built += w
            if len(built) >= len(s):
                return built == s
        return False
