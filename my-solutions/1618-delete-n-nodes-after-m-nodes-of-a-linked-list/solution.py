# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteNodes(self, head: ListNode | None, m: int, n: int) -> ListNode | None:
        if head is None:
            return None
        
        slow = head
        while slow is not None:
            for _ in range(m - 1):
                if slow is not None:
                    slow = slow.next
                else:
                    break
            fast = slow

            for _ in range(n + 1):
                if fast is not None:
                    fast = fast.next
                else:
                    break
            
            if slow is not None:
                slow.next = fast
                slow = slow.next
        
        return head
