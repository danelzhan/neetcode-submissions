# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        res = ListNode()
        resHead = res
        carry = 0
        while l1 or l2 or carry == 1:
            if l1 and l2:
                res.val = (l1.val + l2.val + carry) % 10
                if l1.val + l2.val + carry >= 10:
                    carry = 1
                else:
                    carry = 0
                l1 = l1.next
                l2 = l2.next
            elif l1:
                res.val = (l1.val + carry) % 10
                if l1.val + carry >= 10:
                    carry = 1
                else:
                    carry = 0
                l1 = l1.next
            elif l2:
                res.val = (l2.val + carry) % 10
                if l2.val + carry >= 10:
                    carry = 1
                else:
                    carry = 0
                l2 = l2.next
            else:
                res.val = carry
                carry = 0
            
            if l1 or l2 or carry == 1:
                res.next = ListNode()
            res = res.next


        return resHead
