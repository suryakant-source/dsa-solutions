# LeetCode 92. Reverse Linked List II
# https://leetcode.com/problems/reverse-linked-list-ii/
# Accepted as Suryakant_16 on 2026-11-25 13:32:11 IST (44/44 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

from typing import Optional

class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev = dummy
        for _ in range(left - 1):
            prev = prev.next
        cur = prev.next
        for _ in range(right - left):
            nxt = cur.next
            cur.next = nxt.next
            nxt.next = prev.next
            prev.next = nxt
        return dummy.next
