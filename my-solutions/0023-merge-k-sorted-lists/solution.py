# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        k = len(lists)
        if k == 0: return None
        elif k == 1: return lists[0]

        mid = k // 2
        left, right = self.mergeKLists(lists[:mid]), self.mergeKLists(lists[mid:])
        return self.merge(left, right)
    

    def merge(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        if not list2: return list1
        if not list1: return list2

        if list1.val <= list2.val:
            list1.next = self.merge(list1.next, list2)
            return list1
        else:
            list2.next = self.merge(list1, list2.next)
            return list2
