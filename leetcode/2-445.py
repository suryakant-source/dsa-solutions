# LeetCode 445. Add Two Numbers II
# https://leetcode.com/problems/add-two-numbers-ii/
# Accepted as Suryakant_16 on 2026-12-09 10:30:05 IST (1563/1563 testcases)

class Solution:
    def addTwoNumbers(self, l1, l2):
        def rev(head):
            prev = None
            while head:
                head.next, prev, head = prev, head, head.next
            return prev
        l1 = rev(l1)
        l2 = rev(l2)
        carry = 0
        head = None
        while l1 or l2 or carry:
            s = carry
            if l1:
                s += l1.val
                l1 = l1.next
            if l2:
                s += l2.val
                l2 = l2.next
            carry, v = divmod(s, 10)
            node = ListNode(v)
            node.next = head
            head = node
        return head
