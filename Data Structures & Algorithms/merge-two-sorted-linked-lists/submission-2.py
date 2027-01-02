# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None and list2 is None:
            return None
        n1 = list1
        n2 = list2
        res = ListNode()
        out = res


        while n1 is not None or n2 is not None:
            if n1 is not None and n2 is not None:
                if n1.val < n2.val:
                    res.val = n1.val
                    n1 = n1.next
                else:
                    res.val = n2.val
                    n2 = n2.next
            elif n1 is not None:
                res.val = n1.val
                n1 = n1.next
            else:
                res.val = n2.val
                n2 = n2.next
            if n1 is not None or n2 is not None:
                res.next = ListNode()
                res = res.next

        return out
            