# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        head = ListNode()
        node, prev = head, None
        p, q, carry = l1, l2, 0

        while p and q:
            total = p.val + q.val + carry
            value, carry = total % 10, total // 10

            node.val = value
            node.next = ListNode()

            prev = node
            node = node.next            
            p = p.next
            q = q.next
        
        while p:
            total = p.val + carry
            value, carry = total % 10, total // 10
            
            node.val = value
            node.next = ListNode()

            prev = node
            node = node.next
            p = p.next
        
        while q:
            total = q.val + carry
            value, carry = total % 10, total // 10
            
            node.val = value
            node.next = ListNode()
            
            prev = node
            node = node.next
            q = q.next
        
        if carry > 0:
            node.val = carry
        else:
            prev.next = None
        
        return head
