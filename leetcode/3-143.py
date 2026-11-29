# LeetCode 143. Reorder List
# https://leetcode.com/problems/reorder-list/
# Accepted as Suryakant_16 on 2026-11-29 13:36:01 IST (12/12 testcases)

from typing import Optional

class Solution:
    def reorderList(self, head: Optional['ListNode']) -> None:
        if not head or not head.next:
            return
        slow, fast = head, head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        prev, cur = None, slow.next
        slow.next = None
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        first, second = head, prev
        while second:
            n1, n2 = first.next, second.next
            first.next = second
            second.next = n1
            first = n1
            second = n2
