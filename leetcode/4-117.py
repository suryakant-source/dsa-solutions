# LeetCode 117. Populating Next Right Pointers in Each Node II
# https://leetcode.com/problems/populating-next-right-pointers-in-each-node-ii/
# Accepted as Suryakant_16 on 2026-11-26 16:34:37 IST (55/55 testcases)
# Written with AI assistance (Instinct agent); submitted and verified by the account owner.

class Solution:
    def connect(self, root: 'Node') -> 'Node':
        head = root
        while head:
            dummy = Node(0)
            tail = dummy
            cur = head
            while cur:
                if cur.left:
                    tail.next = cur.left
                    tail = tail.next
                if cur.right:
                    tail.next = cur.right
                    tail = tail.next
                cur = cur.next
            head = dummy.next
        return root
