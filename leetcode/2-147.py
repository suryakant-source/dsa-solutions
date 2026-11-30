# LeetCode 147. Insertion Sort List
# https://leetcode.com/problems/insertion-sort-list/
# Accepted as Suryakant_16 on 2026-11-30 10:28:34 IST (19/19 testcases)

from typing import Optional

class Solution:
    def insertionSortList(self, head: Optional['ListNode']) -> Optional['ListNode']:
        dummy = ListNode(0)
        cur = head
        while cur:
            nxt = cur.next
            prev = dummy
            while prev.next and prev.next.val < cur.val:
                prev = prev.next
            cur.next = prev.next
            prev.next = cur
            cur = nxt
        return dummy.next
