# LeetCode 2124. Check if All A's Appears Before All B's
# https://leetcode.com/problems/check-if-all-as-appears-before-all-bs/
# Accepted as Suryakant_16 on 2026-11-22 07:24:35 IST (216/216 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

class Solution:
    def checkString(self, s: str) -> bool:
        seen_b = False
        for ch in s:
            if ch == "b":
                seen_b = True
            elif seen_b:
                return False
        return True
