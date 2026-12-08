# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def rec(self, l1, l2) -> Optional[ListNode]:
        if l1 is None and l2 is None:
            return None

        if l1 is None: return l2
        if l2 is None: return l1

        s, l = (l1, l2) if l1.val < l2.val else (l2, l1)
        s.next = self.rec(s.next, l)

        return s


    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
       return self.rec(list1, list2)
