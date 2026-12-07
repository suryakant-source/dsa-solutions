# LeetCode 316. Remove Duplicate Letters
# https://leetcode.com/problems/remove-duplicate-letters/
# Accepted as Suryakant_16 on 2026-12-07 10:28:57 IST (290/290 testcases)

class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        last = {c: i for i, c in enumerate(s)}
        stack = []
        seen = set()
        for i, c in enumerate(s):
            if c in seen:
                continue
            while stack and stack[-1] > c and last[stack[-1]] > i:
                seen.remove(stack.pop())
            stack.append(c)
            seen.add(c)
        return ''.join(stack)
