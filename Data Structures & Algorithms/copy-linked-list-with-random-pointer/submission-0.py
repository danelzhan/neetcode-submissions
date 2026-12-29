"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        if head is None:
            return head

        oldToNew = {}
        oldToNew[None] = None
        n = head
        new = Node(-1)
        res = new
        while n is not None:
            new.val = n.val
            if n.next is not None:
                new.next = Node(-1)
            oldToNew[n] = new
            n = n.next
            new = new.next

        n = head
        new = res
        while n is not None:
            new.random = oldToNew[n.random]
            n = n.next
            new = new.next

        
        return res
        