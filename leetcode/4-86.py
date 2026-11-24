# LeetCode 86. Partition List
# https://leetcode.com/problems/partition-list/
# Accepted as Suryakant_16 on 2026-11-24 16:28:35 IST (169/169 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

from typing import Optional

class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        before = b = ListNode(0)
        after = a = ListNode(0)
        cur = head
        while cur:
            if cur.val < x:
                b.next = cur
                b = b.next
            else:
                a.next = cur
                a = a.next
            cur = cur.next
        a.next = None
        b.next = after.next
        return before.next
