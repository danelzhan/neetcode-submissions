# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        if head is None or head.next is None:
            return False

        slow = head
        fast = head.next.next

        return self.findCycle(slow, fast)
    
    def findCycle(self, slow, fast):
        if slow is None or fast is None:
            return False

        if fast == slow:
            return True

        if fast.next is None:
            return False
        
        return self.findCycle(slow.next, fast.next.next)