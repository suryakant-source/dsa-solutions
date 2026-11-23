# LeetCode 71. Simplify Path
# https://leetcode.com/problems/simplify-path/
# Accepted as Suryakant_16 on 2026-11-23 10:31:05 IST (265/265 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        for part in path.split('/'):
            if part in ('', '.'):
                continue
            if part == '..':
                if stack:
                    stack.pop()
            else:
                stack.append(part)
        return '/' + '/'.join(stack)
