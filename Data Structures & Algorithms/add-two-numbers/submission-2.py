# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def rec(self, l1, l2, carry):

        if l1 is None and l2 is None and carry == 0:
            return None
        
        val1, next1 = (0, None) if l1 is None else (l1.val, l1.next)
        val2, next2 = (0, None) if l2 is None else (l2.val, l2.next)

        res = val1 + val2 + carry
        carry, res = res // 10, res % 10

        child=self.rec(next1, next2, carry=carry)

        return ListNode(
            val=res,
            next=child
        )

    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        return self.rec(l1, l2, carry=0)
        