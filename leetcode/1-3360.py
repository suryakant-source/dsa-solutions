# LeetCode 3360. Stone Removal Game
# https://leetcode.com/problems/stone-removal-game/
# Accepted as Suryakant_16 on 2026-11-26 07:23:52 IST (53/53 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

class Solution:
    def canAliceWin(self, n: int) -> bool:
        remove = 10
        alice_turn = True
        while n >= remove:
            n -= remove
            remove -= 1
            alice_turn = not alice_turn
        return not alice_turn
