# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        node = head
        length = 0
        while node != None:
            length += 1
            node = node.next

        if length == n:
            return head.next

        print(length - n - 1)
        
        node = head
        count = 0
        while count < length - n - 1:
            node = node.next
            count += 1
        
        node.next = node.next.next if node.next is not None else None

        return head
        