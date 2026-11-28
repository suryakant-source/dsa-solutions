# LeetCode 138. Copy List with Random Pointer
# https://leetcode.com/problems/copy-list-with-random-pointer/
# Accepted as Suryakant_16 on 2026-11-28 16:32:36 IST (19/19 testcases)

from typing import Optional

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        copies = {}
        cur = head
        while cur:
            copies[cur] = Node(cur.val)
            cur = cur.next
        cur = head
        while cur:
            copies[cur].next = copies.get(cur.next)
            copies[cur].random = copies.get(cur.random)
            cur = cur.next
        return copies[head]
