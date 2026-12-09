# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        hold = head
        length = 0
        while hold != None:
            length += 1
            hold = hold.next

        twin = []
        i = 0
        hold = 0
        maxVal = 0
        hold = head
        while i < length:
            if i <= length / 2 - 1:
                twin.append(hold.val)
            elif hold.val + twin[length - 1 - i] > maxVal:
                maxVal = hold.val + twin[length-1-i]
            hold = hold.next
            i += 1
        
        return maxVal
                
            