# LeetCode 142. Linked List Cycle II
# https://leetcode.com/problems/linked-list-cycle-ii/
# Accepted as Suryakant_16 on 2026-11-29 10:26:32 IST (18/18 testcases)

from typing import Optional

class Solution:
    def detectCycle(self, head: Optional['ListNode']) -> Optional['ListNode']:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                cur = head
                while cur is not slow:
                    cur = cur.next
                    slow = slow.next
                return cur
        return None
